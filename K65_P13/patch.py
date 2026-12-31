s=open('../K65_P12/ui.py').read().replace('P12','P13').replace('双缸并列手托','双档摇臂手托').replace('render.html','P13.html')
s=s.replace('uniform float turn,stretch;', 'uniform float turn,stretch; uniform vec4 lever; uniform vec2 travel;')
s=s.replace("gl_Position=''')","""if(lever.w!=0.){
 float h=radians(8.6);
 mat2 B=mat2(cos(h),sin(h),-sin(h),cos(h));
 vec2 c=vec2(-142.5,25.15);
 vec2 uv=transpose(B)*(p.yz-c),nm=transpose(B)*n.yz;
 mat2 D=mat2(cos(lever.z),sin(lever.z),-sin(lever.z),cos(lever.z));
 vec2 pos2=lever.xy+D*(vec2(p.x*lever.w,uv.y)-lever.xy)+travel;
 p.x=pos2.x*lever.w;p.yz=c+B*vec2(uv.x,pos2.y);
 vec2 nn=D*vec2(n.x*lever.w,nm.y);n.x=nn.x*lever.w;n.yz=B*vec2(nm.x,nn.y);
}
gl_Position=''')""")
s=s.replace('<article>','<article><nav style="margin-bottom:8px"><strong>中央安装孔位</strong><button id="ga" class="on">A　短行程</button><button id="gb">B　长行程</button></nav>').replace('左右各两根','外侧两根、中央两根 · 实物换档需同时移动两端销轴')
s=s.replace('function draw(){',"""let gear=0;
for(let [i,id] of ['ga','gb'].entries())$(id).onclick=()=>{gear=i;$('ga').classList.toggle('on',!i);$('gb').classList.toggle('on',!!i);draw()};
function draw(){""")
s=s.replace('let center=mode',"""let tilt=m[0].a,hh=-3.5-4/Math.cos(tilt)+47.5*Math.tan(tilt);
let theta=Math.asin((hh+13.6)/Math.hypot(10.65,6.1))-Math.atan2(6.1,10.65);
let xx=-4+6*gear,zz=-4.4-2*gear,ex=31.5+xx*(Math.cos(theta)-1)-zz*Math.sin(theta),ez=xx*Math.sin(theta)+zz*(Math.cos(theta)-1),phi=Math.atan2(ez,ex),dl=Math.hypot(ex,ez)-31.5;
$('d0').textContent='中央每根压缩 '+Math.abs(dl).toFixed(2)+' mm　 ·　外侧每根压缩 '+Math.abs(m[0].delta).toFixed(2)+' mm　 ·　摇臂转角 '+Math.abs(theta*180/Math.PI).toFixed(1)+'°';
let center=mode""")
s=s.replace(' for(let [name,val]',""" let tx=0,tz=0,px=0,pz=0,spin=0,sign=0;
 if(n.startsWith('C')&&!['CBracket','CPivot'].includes(n)&&!n.startsWith('CTab')){
 sign=j?1:-1;
 if(n==='CRocker'){px=40;pz=-13.6;spin=theta}
 else{px=4.5;pz=-18;spin=n==='CFoot'?0:phi;tx=gear*6;tz=-gear*2;
 if(['CEnd','CRam','CRearEye'].includes(n)){tx+=dl*Math.cos(phi);tz+=dl*Math.sin(phi)}}
 }
 gl.uniform4f(un('lever'),px,pz,spin,sign);gl.uniform2f(un('travel'),tx,tz);
 for(let [name,val]""")
s=s.replace("i!==7","true").replace("i===7?'none'","false?'none'").replace("[-.13,-1.08],[.65,.85]","[3.29,-1.03],[3.22,-.38]").replace("i===8?5.15:i===7?2.14","i===8?3.58:i===7?2.46").replace("双缸'].forEach","摇臂'].forEach").replace("中央嵌接","底部特写").replace('let b=document.createElement','if(i===5||i===6)return;let b=document.createElement').replace("b.textContent=n;b.onclick","b.dataset.index=i;b.textContent=n;b.onclick").replace("i===j));draw()","i===+el.dataset.index));draw()")
open('ui.py','w').write(s)
