// Small reference rasterizer for checking the packed meshes in linear RGB.
#include <algorithm>
#include <cmath>
#include <vector>
#include <cstdint>
using std::min;
using std::max;
using std::clamp;
struct V {
    float x,y,z;
    V operator+(V b) const{return {x+b.x,y+b.y,z+b.z};}
    V operator-(V b) const{return {x-b.x,y-b.y,z-b.z};}
    V operator*(float t) const{return {x*t,y*t,z*t};}
    V operator*(V b) const{return {x*b.x,y*b.y,z*b.z};}
    float dot(V b) const{return x*b.x+y*b.y+z*b.z;}
};
struct RGBA {
    V rgb;
    float a;
    RGBA operator+(RGBA b)const{return {rgb+b.rgb,a+b.a};}
    RGBA operator*(float f)const{return {rgb*f,a*f};}
};
struct Texture {
    int n;
    RGBA* pixels;
    RGBA read(int x,int y,bool repeat)const{
        if(repeat) return pixels[(y&(n-1))*n+(x&(n-1))];
        return pixels[clamp(y,0,n-1)*n+clamp(x,0,n-1)];
    }
    RGBA sample(float u,float v,bool repeat=false)const{
        float s = u*n-.5f, t = v*n-.5f;
        int x = (int)floorf(s), y = (int)floorf(t);
        float a=s-x,b=t-y;
        return (read(x,y,repeat)*(1-a)+read(x+1,y,repeat)*a)*(1-b)
              +(read(x,y+1,repeat)*(1-a)+read(x+1,y+1,repeat)*a)*b;
    }
};
float smooth(float a,float b,float val){
    float t=clamp((val-a)/(b-a),0.f,1.f);
    return t*t*(3-2*t);
}
V lerp(V a,V b,float t){return a*(1-t)+b*t;}
struct Vertex {
    V p,c;
    float u,v;
    Vertex operator*(float f) const{return {p*f,c*f,u*f,v*f};}
    Vertex operator+(Vertex b) const{return {p+b.p,c+b.c,u+b.u,v+b.v};}
};
struct Screen { float x,y,z; };
struct Frame {
    int w,h;
    float focal;
    V eye,right,up,forward,sun,direct,sky,grassBase,horizon,low,mid,top;
    V* image;
    float* depth;
    Texture things,leaf,ground,tile;
    Screen project(V p){
        V d=p-eye;
        float z=1.f/d.dot(forward);
        return {w*.5f+focal*z*d.dot(right),h*.5f-focal*z*d.dot(up),z};
    }
    bool shadow(V p){
        // Live table shadow. Static shade is already in the map.
        if(p.z<-7 || p.z>4.1 || p.x<-2.1 || p.x>5.4) return false;
        float t=(2.2f-p.y)/sun.y;
        V q=p+sun*t;
        if(fabsf(q.x)<2.25 && fabsf(q.z)<4.15) return true;
        for(float z:{-3.75f,3.75f})for(float x:{-1.8f,1.8f}){
            float u=clamp((x-p.x)/sun.x,0.f,t);
            V a=p+sun*u;
            if(fabsf(a.x-x)<.2f && fabsf(a.z-z)<.28f) return true;
        }
        return false;
    }
    V lawn(V p){
        V g=ground.sample((p.x+17.5f)/35,(p.z+17.5f)/41).rgb;
        V a=tile.sample(p.x/6,p.z/6,true).rgb;
        V b=tile.sample(p.z/17+.3f,p.x/17+.3f,true).rgb;
        float gr=(a.x-.5f)+(b.x-.5f)*.8f, di=(a.y-.5f)+(b.y-.5f)*.6f;
        float k=smooth(.34f,.66f,g.z+gr*.55f);
        V grass=grassBase*(1+gr*.95f)+V{.05f,.03f,0}*max(0.f,gr);
        V dirt=V{.434f,.270f,.147f}*(1+di*.8f);
        V albedo=lerp(grass,dirt,k)*(1-.2f*smooth(0,.5f,k)*(1-smooth(.5f,1,k)));
        return albedo*(direct*(shadow(p)?0.f:g.x)+sky*g.y);
    }
    void background(){
        for(int y=0;y<h;y++)for(int x=0;x<w;x++){
            int j=y*w+x;
            V ray=forward+right*((x+.5f-w*.5f)/focal)+up*((h*.5f-y-.5f)/focal);
            depth[j]=0;
            if(ray.y<0){
                float iz=-ray.y/eye.y;
                V p=eye+ray*(1/iz);
                if(fabsf(p.x)<=17.5 && p.z>=-17.5 && p.z<=23.5){
                    image[j]=lawn(p);
                    depth[j]=iz;
                    continue;
                }
                // The game's plane lies below the lawn. It must occlude any
                // geometry that drops below it before reaching the skyline.
                float plane=-ray.y/(eye.y+.12f);
                V q=eye+ray*(1/plane);
                if(q.x*q.x+q.z*q.z<390.f*390.f) depth[j]=plane;
            }
            float altitude=max(0.f,ray.y/sqrtf(ray.dot(ray)));
            image[j]=altitude<.13f ? lerp(horizon,low,altitude/.13f) :
                altitude<.32f ? lerp(low,mid,(altitude-.13f)/.19f) :
                lerp(mid,top,min(1.f,(altitude-.32f)/.58f));
        }
    }
    void triangle(Vertex a,Vertex b,Vertex c,int kind){
        Screen A=project(a.p),B=project(b.p),C=project(c.p);
        // A road edge crossing the near plane can project tens of thousands
        // of pixels offscreen. Avoid cancellation along its narrow curb.
        double dx1=double(B.x)-A.x,dx2=C.x-A.x,dy1=B.y-A.y,dy2=C.y-A.y;
        double det=dx1*dy2-dx2*dy1;
        if(std::abs(det)<1.e-8f || (kind!=3 && det>0)) return;
        int l=max(0,(int)floorf(min({A.x,B.x,C.x}))), r=min(w-1,(int)ceilf(max({A.x,B.x,C.x})));
        int t=max(0,(int)floorf(min({A.y,B.y,C.y}))), d=min(h-1,(int)ceilf(max({A.y,B.y,C.y})));
        if(l>r || t>d) return;
        for(int y=t;y<=d;y++)for(int x=l;x<=r;x++){
            double dx=x+.5-A.x, dy=y+.5-A.y;
            double wb=(dx*dy2-dy*dx2)/det, wc=(dy*dx1-dx*dy1)/det,wa=1-wb-wc;
            if(min({wa,wb,wc})<-.000001f) continue;
            int j=y*w+x;
            wa*=A.z; wb*=B.z; wc*=C.z;
            float z=wa+wb+wc;
            if(z<=depth[j]) continue;
            Vertex v=(a*wa+b*wb+c*wc)*(1.f/z);
            V out=v.c;
            if(kind==0 || kind==3){
                RGBA tex=(kind==3 ? leaf : things).sample(v.u,v.v);
                if(kind==3 && tex.a<=.5f) continue;
                out=out*tex.rgb;
            }else if(kind==2){
                // Normal is up everywhere, so live irradiance is constant except under the table.
                out=out*(sky+direct*(shadow(v.p)?0.f:1.f));
            }
            depth[j]=z;
            image[j]=out;
        }
    }
    void draw(Vertex* vertices,uint32_t* idx,int count,int kind){
        for(int i=0;i<count;i+=3){
            Vertex tri[]={vertices[idx[i]],vertices[idx[i+1]],vertices[idx[i+2]]};
            Vertex poly[4];
            int n=0;
            for(int k=0;k<3;k++){
                Vertex a=tri[k],b=tri[(k+1)%3];
                float p=(a.p-eye).dot(forward)-.05f,q=(b.p-eye).dot(forward)-.05f;
                if(p>=0) poly[n++]=a;
                if((p>=0)!=(q>=0)){
                    float t=p/(p-q);
                    poly[n++]=a*(1-t)+b*t;
                }
            }
            for(int k=2;k<n;k++) triangle(poly[0],poly[k-1],poly[k],kind);
        }
    }
};
extern "C" void render(int w,int h,float focal,V* params,V* pixels,RGBA** textures,
                       int* dims,Vertex** meshes,uint32_t** indices,int* counts){
    std::vector<float> depth(w*h);
    Frame f={w,h,focal,params[0],params[1],params[2],params[3],params[4],params[5],params[6],params[7],params[8],params[9],params[10],params[11],
             pixels,depth.data(),{dims[0],textures[0]},{dims[1],textures[1]},
             {dims[2],textures[2]},{dims[3],textures[3]}};
    f.background();
    for(int k:{4,0,1,2,3}) f.draw(meshes[k],indices[k],counts[k],k);
}
