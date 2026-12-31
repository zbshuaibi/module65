#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <thread>
#include <atomic>
using namespace std;
struct V {
 float x,y,z;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(float a)const{return {x*a,y*a,z*a};}
 V operator*(V b)const{return {x*b.x,y*b.y,z*b.z};}
 float& operator[](int i){return (&x)[i];}
};
float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
V unit(V a){return a*(1/sqrtf(dot(a,a)));}
V white{1,1,1},Z{0,0,1};
struct T{V a,b,c,n,m,l,d;float glass,id;V mid(){return (a+b+c)*.3333333;}};
vector<T> tris;
struct Node{
 V a=white*1e6,b=white*-1e6;
 int first,last,left=-1,right=-1;
 void add(V v){for(int i=0;i<3;i++) a[i]=min(a[i],v[i]),b[i]=max(b[i],v[i]);}
};
vector<Node> tree;
int build(int i,int j){
 Node n;n.first=i;n.last=j;int id=tree.size();tree.push_back(n);
 for(int f=i;f<j;f++){auto &t=tris[f];n.add(t.a);n.add(t.b);n.add(t.c);}
 if(j-i>6){
 V size=n.b-n.a;int k=size.y>size.x;if(size.z>size[k])k=2;
 int h=(i+j)/2;
 nth_element(tris.begin()+i,tris.begin()+h,tris.begin()+j,[=](T &a,T &b){return a.mid()[k]<b.mid()[k];});
 n.left=build(i,h);n.right=build(h,j);
 }
 tree[id]=n;return id;
}
struct Ray{V p,d,inv;float t,u,v;int hit=-1;
 Ray(V p,V d,float limit=1e6):p(p),d(d),inv({1/d.x,1/d.y,1/d.z}),t(limit){}
 void cast(int i=0){
 const Node&n=tree[i];
 V l=(n.a-p)*inv,h=(n.b-p)*inv;
 float d1=max(max(min(l.x,h.x),min(l.y,h.y)),min(l.z,h.z));
 float d2=min(min(max(l.x,h.x),max(l.y,h.y)),max(l.z,h.z));
 if(d1>t||d2<max(d1,0.f))return;
 if(n.left!=-1){cast(n.left);cast(n.right);return;}
 for(int k=n.first;k<n.last;k++){
 const T&q=tris[k];V e=q.b-q.a,f=q.c-q.a,s=cross(d,f);
 float det=dot(e,s);if(fabsf(det)<1e-9)continue;
 float inv=1/det;V g=p-q.a;
 float a=dot(g,s)*inv;if(a<0||a>1)continue;
 V b=cross(g,e);float c=dot(d,b)*inv;
 if(c<0||a+c>1)continue;
 float r=dot(f,b)*inv;
 if(r>.0005&&r<t)t=r,hit=k,u=a,v=c;
 }
 }
};
thread_local unsigned seed=17;
float randf(){seed^=seed<<13;seed^=seed>>17;seed^=seed<<5;return (seed>>8)*5.9604645e-8f;}
V randv(){float z=randf()*2-1,r=sqrtf(1-z*z),a=randf()*6.2831853;return {r*cosf(a),r*sinf(a),z};}
int W,H,spp,mode;float floorZ;V up,cam,R,U;
V sky(V d){
 float x=dot(d,R),y=dot(d,up),s=dot(d,cam);
 float k=.23+.36*y+.45*x*x+.21*cosf(10*x+2*y)+.10*cosf(17*y+3*x);
 k=max(k,.04f);
 if(y>.72)k+=.38;
 if(fabsf(x+.43*y-.07)<.17&&s<0)k+=2.5;
 if(fabsf(x+.43*y-.35)<.035&&s<0)k+=3;
 if(x<-.84&&y>.04)k+=1.65;
 if(y<-.12)k=.19+.36*-y;
 return V{.98,.99,1.03}*k;
}
V ambient(V p,V n,float reach){
 V v=unit(n+randv());
 Ray r(p+n*.008,v,reach);r.cast();
 if(r.hit<0)return white;
 float a=(1-r.t/reach);
 return white-(tris[r.hit].glass?V{.24,.84,.8}:white*.9f)*(a*a);
}
V ground(V p){
 V col{.855,.83,.802};
 if(mode==2)return col;
 if(fabs(p.x)>251||fabs(p.y)>275)return col;
 V light=unit(up+R*(-.34)+cam*.27+randv()*.71);
 Ray r(p,light,125);r.cast();
 V sh=white;
 if(r.hit>=0)sh=white-(tris[r.hit].glass?V{.13,.62,.57}:white*.72)*(1-r.t/125);
 return col*sh*ambient(p,up,100);
}
V trace(V p,V d,int depth=0,bool inside=false){
 Ray r(p,d);r.cast();
 V bg=V{.855,.83,.802};
 if(r.hit<0){
 if(dot(up,d)<-.01&&mode!=2){
 V hit=p+d*((floorZ-dot(p,up))/dot(d,up));
 return ground(hit);
 }
 return depth?sky(d):bg;
 }
 T &t=tris[r.hit];V N=unit(t.n*(1-r.u-r.v)+t.m*r.u+t.l*r.v);
 V point=p+d*r.t;
 if(dot(N,d)>0)N=N*-1;
 float cost=-dot(N,d);V ref=d+N*(2*cost);
 V env=sky(ref);
 if(!t.glass){
 V ao=ambient(point,N,40);
 V light=unit(up*.95+R*(-.52)+cam*.34);
 float diff=.19+.36*max(0.f,dot(N,light))+.14*dot(N,up);
 V spec=sky(unit(ref+randv()*.085));
 V color=white*diff+spec*.19;
 if(fabs(dot(N,Z))<.1)color=color*.74;
 Ray rr(point+N*.01,ref,49);rr.cast();
 if(rr.hit>=0&&tris[rr.hit].glass)color=color*(white-V{.05,.65,.60}*(1-rr.t/49));
 return color*ao*(t.id==26?V{.29,.34,.40}:t.id>=27?V{.56,.60,.65}:V{.96,.97,1});
 }
 if(depth>=7)return V{.13,.001,.006};
 float eta=inside?1.49:1/1.49,disc=1-eta*eta*(1-cost*cost);
 float fres=.04+.96*powf(1-cost,5);
 V col;
 if(disc<0)col=trace(point+ref*.003,ref,depth+1,inside)*.91;
 else{
 V trans=d*eta+N*(eta*cost-sqrtf(disc));
 col=trace(point+trans*.003,trans,depth+1,!inside)*(1-fres)+env*(fres*(inside?.09:.54));
 }
 if(inside)col=col*V{expf(-.021*r.t),expf(-.24*r.t),expf(-.176*r.t)}+V{.057,.0004,.004}*(1-expf(-.43*r.t));
 else col=col+V{.022,.0005,.002};
 return col;
}
int main(int argc,char**argv){
 mode=atoi(argv[1]);W=atoi(argv[2]);H=atoi(argv[3]);spp=atoi(argv[4]);
 T t;FILE*in=fopen("tripStudy","rb");
 while(fread(&t,sizeof(T),1,in)){
 if(mode>=2&&t.id<18)continue;
 if(mode>=3&&(t.id==22||t.id==23))continue;
 if(mode==4&&t.id!=19&&t.id!=26)continue;
 if(mode!=2&&(t.id==18||t.id==24)){t.a.z+=.02;t.b.z+=.02;t.c.z+=.02;}
 if(mode!=2&&t.id==0){ t.a.z-=.012;t.b.z-=.012;t.c.z-=.012; }
 if(mode==2){t.a=t.a+t.d;t.b=t.b+t.d;t.c=t.c+t.d;}
 tris.push_back(t);
 }
 build(0,tris.size());
 cam=unit(mode==0?V{-.46,-1,1.20}:mode==1?V{.58,-1,-1.65}:mode==2?V{-.37,-1,.54}:mode==7?V{-.32,-.78,1.26}:mode==6?V{.24,-.69,1.64}:mode==4?V{.001,-.07,1}:mode==5?V{.001,-.075,1}:V{.25,-1,1.72});
 up=mode==1?Z*-1:Z;
 R=unit(cross(Z,cam));U=cross(cam,R);
 floorZ=mode==1?-54.f:-.005f;
 float l=1e5,r=-1e5,b=1e5,h=-1e5;
 for(auto&t:tris)for(V p:{t.a,t.b,t.c}){
 float x=dot(R,p),y=dot(U,p);l=min(l,x);r=max(r,x);b=min(b,y);h=max(h,y);}
 V center=R*((l+r)/2)+U*((b+h)/2)+cam*500;
 float size=max((r-l)/W,(h-b)/H)*1.085;
 if(mode==7){center=V{158,-109.87,29.8}+cam*500;size=31.f/H;}if(mode==6){center=V{0,-142.5,17}+cam*500;size=106.f/H;}
 vector<int>labels(W*H); vector<unsigned char>pixels(W*H*3);
 atomic<int> next{0};
 auto worker=[&]{
 while(true){
 int y=next++;if(y>=H)break;seed=y*13377+46689;
 for(int x=0;x<W;x++){
 V color{};
 Ray tag(center+R*((x+.5-W*.5)*size)+U*((H*.5-y-.5)*size),cam*-1);tag.cast();
 if(tag.hit!=-1){T &tr=tris[tag.hit];labels[y*W+x]=1+tr.id*10+(fabsf(tr.n.z)>.98?2:0)+(fabsf(tr.n.x)>.98?3:0);}
 for(int k=0;k<spp;k++){
 V p=center+R*((x+randf()-W*.5)*size)+U*((H*.5-y-randf())*size);
 color=color+trace(p,cam*-1);
 }
 for(int i=0;i<3;i++){float v=color[i]/spp;if(v>.82)v=.82+.18*(1-expf(-5.55*(v-.82)));pixels[(y*W+x)*3+i]=roundf(255*powf(max(0.f,v),.454545f));}
 }
 }};
 vector<thread>pool;for(int i=0;i<8;i++)pool.emplace_back(worker);for(auto&t:pool)t.join();
 auto copy=pixels;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
 int id=y*W+x;
 int radius=labels[id]==0?5:2;
 V sum{};float w=0;
 for(int j=max(0,y-radius);j<=min(y+radius,H-1);j++)for(int i=max(0,x-radius);i<=min(x+radius,W-1);i++){
 int k=j*W+i;if(labels[k]!=labels[id])continue;
 float ww=expf(-2.f*((x-i)*(x-i)+(y-j)*(y-j))/(radius*radius));
 if(labels[id]){float dist=0;for(int q=0;q<3;q++){float d=copy[3*k+q]-copy[3*id+q];dist+=d*d;} ww*=expf(-dist/780);}
 w+=ww;
 for(int q=0;q<3;q++)sum[q]+=ww*copy[k*3+q];}
 for(int q=0;q<3;q++)pixels[id*3+q]=roundf(sum[q]/w);
 }
 printf("P6\n%d %d\n255\n",W,H);fwrite(pixels.data(),1,pixels.size(),stdout);
}
