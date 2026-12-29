// Plays a cup explosion and draws it. Put one on an empty object, fill in the slots, then call Play when a die sinks.
// The motion is in BoomCore.cs. See NOTES.md.
using System;
using System.Collections.Generic;
using System.IO;
using UnityEngine;

namespace CupBooms
{
    public class CupBoom : MonoBehaviour
    {
        public TextAsset Meshes;             // meshes.bytes
        public Shader Shader;                // CupBoom.shader
        public Texture2D Melon, Dice, Flow, Swirl, Pool, Glow; // textures/
        public AudioClip[] Sounds;           // sounds/, each named after its explosion
        public AudioSource Speaker;
        /// From the browser game's space (feet, right-handed) to the world. This one only mirrors z. Set it to whatever the die and the cups already use.
        public Matrix4x4 ToWorld = Matrix4x4.Scale(new Vector3(1, 1, -1));

        Boom now;
        /// 0 to 1 while Lights Out has the yard dark. Draw the cup that was hit, and the die in it, after the dark sheet while this is above 0.
        public float Dark => now == null || now.Done ? 0 : (float)now.Dark;
        public bool Playing => now != null && !now.Done;

        /// cup: middle of the cup in the browser game's space. near: the cup is on the player's own end. seed: from the match, the same on both phones.
        /// hop: called with (jump, water level) each time the cup should jump, like plunk() in the browser game.
        /// mouth, rim: how wide the opening is (radius) and how high it is. Leave them out for a cup. For a Big pot pass the pot's own middle as cup, .43 and 3.275.
        public float Play(string id, Vector2 cup, bool near, long seed, string color1 = "#c8102e", string color2 = "#ffffff", Action<double, double> hop = null, double mouth = Boom.Mouth, double rim = 3.12)
        {
            Load();
            now = new Boom(id, new V3(cup.x, 0, cup.y), near, seed, color1, color2, hop, mouth, rim);
            var s = Sounds == null ? null : Array.Find(Sounds, k => k != null && k.name == id);
            if (s != null && Speaker != null) { Speaker.Stop(); Speaker.clip = s; Speaker.volume = .9f; Speaker.Play(); }
            return (float)now.Kind.Length;
        }
        public void Stop() { now = null; if (Speaker != null) Speaker.Stop(); }

        void LateUpdate()
        {
            if (now == null) return;
            now.Advance(Time.deltaTime); if (now.Done) { now = null; return; }
            for (int i = 0; i < now.Draws.Count; i++) Show(now.Draws[i], i);
        }

        const int Most = 1023; // the most Unity draws in one instanced call
        readonly Matrix4x4[] places = new Matrix4x4[Most]; readonly Vector4[] tints = new Vector4[Most];
        readonly List<MaterialPropertyBlock> blocks = new List<MaterialPropertyBlock>();
        static readonly int Tint = Shader.PropertyToID("_Tint"), Fade = Shader.PropertyToID("_Fade"), Amount = Shader.PropertyToID("_Amount"), Clock = Shader.PropertyToID("_Clock"), Map = Shader.PropertyToID("_MainTex_ST");
        static readonly Bounds Anywhere = new Bounds(Vector3.zero, Vector3.one * 500);

        void Show(Draw d, int slot)
        {
            if (!d.Visible || d.Pieces.Count == 0) return;
            while (blocks.Count <= slot) blocks.Add(new MaterialPropertyBlock());
            var mesh = d.Verts != null ? Bent(d, slot) : meshes[d.Mesh]; var look = looks[d.Look]; var block = blocks[slot];
            int n = Math.Min(d.Pieces.Count, Most);
            for (int i = 0; i < n; i++)
            {
                var p = d.Pieces[i];
                places[i] = ToWorld * Matrix4x4.TRS(new Vector3((float)p.P.X, (float)p.P.Y, (float)p.P.Z), new Quaternion((float)p.Q.X, (float)p.Q.Y, (float)p.Q.Z, (float)p.Q.W), new Vector3((float)p.S.X, (float)p.S.Y, (float)p.S.Z));
                tints[i] = new Vector4((float)p.C.R, (float)p.C.G, (float)p.C.B, 1);
            }
            block.SetVectorArray(Tint, tints); block.SetFloat(Fade, (float)d.Opacity); block.SetFloat(Amount, (float)d.Glow); block.SetFloat(Clock, (float)d.Time); block.SetVector(Map, new Vector4((float)d.TileX, (float)d.TileY, (float)d.MapX, (float)d.MapY));
            var mat = Queued(look, d.Queue);
            Graphics.DrawMeshInstanced(mesh, 0, mat, places, n, block, d.Shadow ? UnityEngine.Rendering.ShadowCastingMode.On : UnityEngine.Rendering.ShadowCastingMode.Off, false, gameObject.layer);
        }

        // The splash, the funnel and the shark change shape every step.
        readonly Dictionary<int, Mesh> bent = new Dictionary<int, Mesh>();
        readonly Dictionary<int, (Vector3[] a, Vector3[] b)> corners = new Dictionary<int, (Vector3[], Vector3[])>(); // kept per slot, so nothing is thrown away each frame
        Mesh Bent(Draw d, int slot)
        {
            var from = meshes[d.Mesh]; int n = d.Verts.Length / 3;
            if (!bent.TryGetValue(slot, out var m)) { m = new Mesh(); m.MarkDynamic(); bent[slot] = m; }
            if (!corners.TryGetValue(slot, out var own) || own.a.Length != n) corners[slot] = own = (new Vector3[n], new Vector3[n]);
            var (a, b) = own;
            for (int i = 0; i < n; i++) { a[i] = new Vector3(d.Verts[i * 3], d.Verts[i * 3 + 1], d.Verts[i * 3 + 2]); b[i] = new Vector3(d.Normals[i * 3], d.Normals[i * 3 + 1], d.Normals[i * 3 + 2]); }
            if (m.vertexCount != n) { m.Clear(); m.vertices = a; m.normals = b; m.uv = from.uv; m.colors = from.colors; m.triangles = from.triangles; } else { m.vertices = a; m.normals = b; }
            m.bounds = Anywhere; return m;
        }

        Dictionary<string, Mesh> meshes; Dictionary<string, Material> looks; readonly Dictionary<(Material, int), Material> queued = new Dictionary<(Material, int), Material>();
        Material Queued(Material m, int q)
        {
            if (q == 0) return m;
            if (!queued.TryGetValue((m, q), out var k)) { k = new Material(m) { renderQueue = 3000 + q, enableInstancing = true }; queued[(m, q)] = k; }
            return k;
        }
        /// Call this while the match loads, so the first sink does not stutter.
        public void Load()
        {
            if (meshes != null) return;
            meshes = Read(Meshes.bytes);
            var shark = meshes["shark"]; Boom.SharkCorners = Flat(shark.vertices); Boom.SharkNormals = Flat(shark.normals); Boom.SharkJaw = Array.ConvertAll(shark.uv, k => k.x);
            looks = new Dictionary<string, Material>();
            //    name       kind  map     color      shine  gloss      glow       blend (source, target)  writes depth
            Look("puff",     0, null,    "#ffffff",   0, "#000000", "#4a4640", 5, 10, true, .62f);
            Look("drop",     0, null,    "#ffffff",  90, "#99a6aa", "#255a70", gloss2: true);
            Look("wet",      0, null,    "#a9d3dd",   0, "#000000", "#000000", 5, 10, false, .6f);
            Look("juice",    0, null,    "#d8483c",   0, "#000000", "#000000", 5, 10, false, .6f);
            Look("jet",      0, Flow,    "#ffffff",  80, "#6d7b80", "#24586c", 5, 10, true, .9f, gloss2: true);
            Look("paper",    0, null,    "#ffffff",  50, "#333333", "#000000", gloss2: true);
            Look("cloth",    0, null,    "#ffffff",   0, "#000000", "#000000");
            Look("painted",  0, null,    "#ffffff",   0, "#000000", "#000000");
            Look("leaf",     0, null,    "#ffffff",   0, "#000000", "#000000");
            Look("melon",    0, Melon,   "#ffffff",  46, "#3d463a", "#000000", gloss2: true);
            Look("bit",      0, null,    "#ffffff",  60, "#7a5a5a", "#5e1a16", gloss2: true);
            Look("seed",     0, null,    "#1f130e",  70, "#777066", "#000000", gloss2: true);
            Look("dice",     0, Dice,    "#ffffff",  70, "#1e1d1a", "#45413a", gloss2: true);
            Look("vinyl",    6, null,    "#ffffff",  95, "#8a7a7c", "#40121f", gloss2: true);
            Look("shark",    6, null,    "#ffffff",  95, "#8a7a7c", "#0c2233", gloss2: true);
            Look("beach",    6, null,    "#ffffff",  95, "#8a7a7c", "#1c1a18", gloss2: true);
            Look("gore",     0, null,    "#ffffff",  90, "#777777", "#000000", gloss2: true);
            Look("wind",     0, Swirl,   "#ffffff",   0, "#000000", "#4a4132", 5, 10, false);
            Look("bright",   1, null,    "#ffffff",   0, "#000000", "#000000");
            Look("dark",     2, null,    "#ffffff",   0, "#000000", "#000000", 0, 3, false, depthTest: false);
            Look("pool",     3, Pool,    "#ffffff",   0, "#000000", "#000000", 2, 1, false);
            Look("beam",     4, null,    "#ffffff",   0, "#000000", "#000000", 1, 1, false);
            Look("glow",     5, Glow,    "#ffffff",   0, "#000000", "#000000", 1, 1, false);
        }
        static float[] Flat(Vector3[] v) { var a = new float[v.Length * 3]; for (int i = 0; i < v.Length; i++) { a[i * 3] = v[i].x; a[i * 3 + 1] = v[i].y; a[i * 3 + 2] = v[i].z; } return a; }
        // Numbers for the blend are UnityEngine.Rendering.BlendMode: 0 Zero, 1 One, 2 DstColor, 3 SrcColor, 5 SrcAlpha, 10 OneMinusSrcAlpha.
        // gloss2: three.js reads a gloss given as a plain number (0x99a6aa) as linear light, and a painted color as sRGB.
        void Look(string name, int kind, Texture2D map, string color, float shine, string gloss, string glow, int source = 1, int target = 0, bool depth = true, float alpha = 1, bool depthTest = true, bool gloss2 = false)
        {
            var m = new Material(Shader) { name = name, enableInstancing = true };
            m.SetInt("_Kind", kind); if (map != null) { map.wrapMode = name == "jet" || name == "wind" ? TextureWrapMode.Repeat : TextureWrapMode.Clamp; m.SetTexture("_MainTex", map); }
            m.SetVector("_Paint", Vec(color, false, alpha)); m.SetFloat("_Shine", shine); m.SetVector("_Gloss", Vec(gloss, gloss2, 1)); m.SetVector("_Own", Vec(glow, false, 1));
            m.SetVector("_SunFrom", ToWorld.MultiplyVector(new Vector3(-.6855f, .5603f, .4649f)).normalized); m.SetInt("_Source", source); m.SetInt("_Target", target); m.SetInt("_Depth", depth ? 1 : 0); m.SetInt("_Test", depthTest ? 4 : 8);
            looks[name] = m;
        }
        static Vector4 Vec(string h, bool plain, float w)
        {
            if (plain) { int v = Convert.ToInt32(h.Substring(1), 16); return new Vector4((v >> 16) / 255f, (v >> 8 & 255) / 255f, (v & 255) / 255f, w); }
            var c = Rgb.Hex(h); return new Vector4((float)c.R, (float)c.G, (float)c.B, w);
        }

        /// meshes.bytes: how many, then for each: name, corners, has uv, has color, then positions, normals, uvs, colors (linear), then how many indices and the indices (16 bit).
        static Dictionary<string, Mesh> Read(byte[] file)
        {
            var all = new Dictionary<string, Mesh>();
            using (var r = new BinaryReader(new MemoryStream(file)))
                for (int k = r.ReadInt32(); k > 0; k--)
                {
                    string name = r.ReadString(); int n = r.ReadInt32(); bool u = r.ReadBoolean(), c = r.ReadBoolean();
                    Vector3[] p = new Vector3[n], q = new Vector3[n]; var uv = new Vector2[n]; var col = new Color[n];
                    for (int i = 0; i < n; i++) p[i] = new Vector3(r.ReadSingle(), r.ReadSingle(), r.ReadSingle());
                    for (int i = 0; i < n; i++) q[i] = new Vector3(r.ReadSingle(), r.ReadSingle(), r.ReadSingle());
                    for (int i = 0; i < n; i++) uv[i] = u ? new Vector2(r.ReadSingle(), r.ReadSingle()) : default;
                    for (int i = 0; i < n; i++) col[i] = c ? new Color(r.ReadSingle(), r.ReadSingle(), r.ReadSingle(), 1) : Color.white;
                    var t = new int[r.ReadInt32()]; for (int i = 0; i < t.Length; i++) t[i] = r.ReadUInt16();
                    all[name] = new Mesh { name = name, vertices = p, normals = q, uv = uv, colors = col, triangles = t, bounds = Anywhere };
                }
            return all;
        }
    }
}
