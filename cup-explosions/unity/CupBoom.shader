// Every surface the cup explosions use. The light is the browser game's fixed light, so it does not need lights in the scene.
// Written for a project in Linear color space. No LightMode tag, so it draws in both the Built-in pipeline and URP.
Shader "CupBoom/Piece"
{
    Properties
    {
        _MainTex ("Picture", 2D) = "white" {}
        _Kind ("0 lit, 1 bright, 2 dark sheet, 3 light on the table, 4 beam, 5 glowing dot, 6 vinyl", Int) = 0
        _Paint ("Color", Vector) = (1,1,1,1)
        _Shine ("Shine", Float) = 0
        _Gloss ("Gloss color", Vector) = (0,0,0,0)
        _Own ("Own light", Vector) = (0,0,0,0)
        _Fade ("Opacity", Float) = 1
        _Amount ("Amount", Float) = 0
        _Clock ("Clock", Float) = 0
        _Source ("Blend source", Int) = 1
        _Target ("Blend target", Int) = 0
        _Depth ("Writes depth", Int) = 1
        _Test ("Depth test", Int) = 4
        _Sun ("Sun color", Vector) = (1.3,1.04,.73,0)
        _SunFrom ("Toward the sun, in world space", Vector) = (-.6855,.5603,-.4649,0)
        _Sky ("Light from above", Vector) = (.50,.50,.47,0)
        _Ground ("Light from below", Vector) = (.29,.29,.17,0)
    }
    SubShader
    {
        Tags { "Queue"="Geometry" "IgnoreProjector"="True" }
        Pass
        {
            Cull Off
            Blend [_Source] [_Target]
            ZWrite [_Depth]
            ZTest [_Test]
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile_instancing
            #include "UnityCG.cginc"

            sampler2D _MainTex;
            float4 _MainTex_ST, _Paint, _Gloss, _Own, _Sun, _SunFrom, _Sky, _Ground;
            float _Shine, _Fade, _Amount, _Clock;
            int _Kind;
            UNITY_INSTANCING_BUFFER_START(Props)
                UNITY_DEFINE_INSTANCED_PROP(float4, _Tint)
            UNITY_INSTANCING_BUFFER_END(Props)

            struct Corner { float4 vertex : POSITION; float3 normal : NORMAL; float2 uv : TEXCOORD0; float4 color : COLOR; UNITY_VERTEX_INPUT_INSTANCE_ID };
            struct Point { float4 pos : SV_POSITION; float2 uv : TEXCOORD0; float3 normal : TEXCOORD1; float3 world : TEXCOORD2; float3 color : TEXCOORD3; };

            Point vert (Corner v)
            {
                Point o;
                UNITY_SETUP_INSTANCE_ID(v);
                o.world = mul(unity_ObjectToWorld, float4(v.vertex.xyz, 1)).xyz;
                o.pos = UnityWorldToClipPos(o.world);
                // squashed pieces: the light direction goes through the inverse scale
                float3x3 m = (float3x3)unity_ObjectToWorld;
                float3 x = mul(m, float3(1, 0, 0)), y = mul(m, float3(0, 1, 0)), z = mul(m, float3(0, 0, 1)), s = float3(dot(x, x), dot(y, y), dot(z, z));
                o.normal = mul(m, v.normal / max(s, 1e-8));
                o.uv = v.uv * _MainTex_ST.xy + _MainTex_ST.zw;
                o.color = v.color.rgb * UNITY_ACCESS_INSTANCED_PROP(Props, _Tint).rgb;
                if (_Kind == 2) o.pos = float4(v.vertex.xy, .5, 1); // covers the picture
                if (_Kind == 5) // faces the camera; sized like the browser's points
                {
                    float3 mid = mul(unity_ObjectToWorld, float4(0, 0, 0, 1)).xyz;
                    o.pos = UnityWorldToClipPos(mid);
                    o.pos.xy += v.vertex.xy * sqrt(s.x) * float2(_ScreenParams.y / _ScreenParams.x, 1);
                }
                return o;
            }

            float4 frag (Point i) : SV_Target
            {
                float3 V = normalize(_WorldSpaceCameraPos - i.world), N = normalize(i.normal);
                if (dot(N, V) < 0) N = -N;
                if (_Kind == 1) return float4(i.color, 1);
                // These three were tuned in a browser, which mixes light in sRGB. pow() brings them close; judge by eye against pictures/lights-out.jpg.
                if (_Kind == 2) return float4(pow(lerp(float3(1, 1, 1), float3(.13, .19, .42), _Amount), 2.2), 1);
                if (_Kind == 4)
                {
                    float3 n = normalize(i.normal);
                    float e = abs(dot(n, V)), s = .82 + .18 * sin(i.uv.x * 44 + i.uv.y * 9 + _Clock * 1.5) * sin(i.uv.x * 17 - _Clock);
                    float a = pow(e, 2.2) * (.13 + .55 * i.uv.y * i.uv.y) * s * _Amount;
                    return float4(pow(float3(1, .86, .6) * a, 1.6), 1);
                }
                float4 map = tex2D(_MainTex, i.uv);
                if (_Kind == 3) return float4(map.rgb * i.color, 1);
                if (_Kind == 5) return float4(map.rgb * i.color * map.a, 1);
                float3 base = map.rgb * i.color * _Paint.rgb, L = normalize(_SunFrom.xyz), H = normalize(L + V);
                float nl = saturate(dot(N, L)), lh = saturate(dot(L, H));
                float3 lit = base * (lerp(_Ground.rgb, _Sky.rgb, N.y * .5 + .5) + _Sun.rgb * nl) + _Own.rgb;
                if (_Shine > 0)
                {
                    float3 F = (1 - _Gloss.rgb) * exp2((-5.55473 * lh - 6.98316) * lh) + _Gloss.rgb;
                    lit += _Sun.rgb * nl * F * .25 * (_Shine * .5 + 1) * pow(saturate(dot(N, H)), _Shine);
                }
                if (_Kind == 6) // vinyl: sky along the edges, and a crisp window of sun
                {
                    float3 r = mul((float3x3)UNITY_MATRIX_V, reflect(-V, N));
                    float rim = pow(1 - abs(dot(N, V)), 3), win = smoothstep(.52, .6, r.y) * (1 - smoothstep(.74, .82, r.y)) * smoothstep(-.5, -.3, r.x) * (1 - smoothstep(-.02, .12, r.x));
                    // the browser adds this after its sRGB step
                    float3 seen = pow(saturate(lit), 1 / 2.2) + float3(1, .86, .88) * (rim * .3 + win * .34);
                    lit = pow(seen, 2.2);
                }
                return float4(lit, map.a * _Paint.a * _Fade);
            }
            ENDCG
        }
        Pass // shadows
        {
            Tags { "LightMode"="ShadowCaster" }
            Cull Off
            ZWrite On
            ColorMask 0
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile_instancing
            #include "UnityCG.cginc"
            struct Corner { float4 vertex : POSITION; UNITY_VERTEX_INPUT_INSTANCE_ID };
            float4 vert (Corner v) : SV_POSITION { UNITY_SETUP_INSTANCE_ID(v); return UnityWorldToClipPos(mul(unity_ObjectToWorld, float4(v.vertex.xyz, 1)).xyz); }
            float4 frag () : SV_Target { return 0; }
            ENDCG
        }
    }
}
