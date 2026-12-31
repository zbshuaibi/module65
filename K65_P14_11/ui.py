from pathlib import Path
import base64
r=Path(__file__).resolve().parent
s=(r.parent/'K65_Palm_P4/viewer.template').read_text()
js=s[s.index('<script>'):s.index('let link=')]
js=js.replace('__BINARY__',base64.b64encode((r/'K65_with_Palm.glb').read_bytes()).decode()).replace('out vec3 N;',"""uniform vec2 pivot,shift,axis;
uniform float turn,stretch; uniform vec4 lever; uniform vec2 travel;
out vec3 N;""").replace('gl_Position=','''mat2 Q=mat2(cos(turn),sin(turn),-sin(turn),cos(turn));
vec2 rel=p.yz-pivot;
p.yz=pivot+Q*(rel+axis*dot(rel,axis)*stretch)+shift;
n.yz=Q*n.yz;
if(lever.w!=0.){
 float h=radians(8.6);
 mat2 B=mat2(cos(h),sin(h),-sin(h),cos(h));
 vec2 c=vec2(-142.5,25.15);
 vec2 uv=transpose(B)*(p.yz-c),nm=transpose(B)*n.yz;
 mat2 D=mat2(cos(lever.z),sin(lever.z),-sin(lever.z),cos(lever.z));
 vec2 pos2=lever.xy+D*(vec2(p.x*lever.w,uv.y)-lever.xy)+travel;
 p.x=pos2.x*lever.w;p.yz=c+B*vec2(uv.x,pos2.y);
 vec2 nn=D*vec2(n.x*lever.w,nm.y);n.x=nn.x*lever.w;n.yz=B*vec2(nm.x,nn.y);
}
gl_Position=''').replace('return {vao,box','return {name:m.name,vao,box')
html="""<!doctype html><html lang=zh-CN><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>P14.11 · 一体底架手托</title><style>
*{box-sizing:border-box}body{margin:0;background:#f5f4f0;color:#252628;font:15px system-ui}header,nav,footer,.line{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}header{padding:17px 4%;border-bottom:1px solid #ddd}b{font-size:21px}i{color:#c12037;margin-right:18px}button{color:inherit;background:#fff;border:1px solid #dedcd7;padding:9px 14px;border-radius:8px;font:inherit;cursor:pointer;touch-action:none;user-select:none}button.on{background:#24262b;color:white}canvas{width:100%;height:55vh;display:block;touch-action:none;cursor:grab;background:radial-gradient(#fff,#efede9)}article{max-width:850px;margin:auto;padding:12px 3%}section{background:white;padding:17px;border-radius:12px;flex:1;min-width:280px}section button,#auto.on{background:#b71536;color:white}input{width:100%;accent-color:#b71536;margin:15px 0}small,footer{font-size:13px;color:#60646a}output{font:600 18px monospace}footer{margin:12px 0}#error{color:red}@media(max-width:720px){canvas{height:37vh}button{font-size:13px;padding:7px 9px}section{padding:10px}}</style>
<header><b><i>K65 / P14.11</i>一体底架手托</b><nav id="views"></nav></header><div id="error"></div><canvas id="scene"></canvas><article><nav style="margin-bottom:8px"><strong>中央安装孔位</strong><button id="ga" class="on">A　短行程</button><button id="gb">B　长行程</button></nav><section id="joint"><div class="line"><button id="run">演示拆装</button><strong id="stage"></strong></div><input id="phase" aria-label="侧脚拆装" type="range" min="0" max="100" step="0.1" value="0"><small>仅显示右侧接头 · 先拆活动轴及托面 · 反向拖动装配</small></section><div class="line" id="panels"></div><footer><nav><button id="auto">自动按压</button><button id="reset">复位</button><button id="slow">慢动作</button></nav>R4 键盘外壳 · 紧固件仅示意，挂点轴套内孔 Ø2.7 与 M3 不匹配 · 拖动旋转 · 滚轮缩放 · 滑块可停在任意位置</footer><small>透视联动隐藏固定支架、底板及托面 · SCX24 内置弹簧 · 外侧两根、中央两根 · 实物换档需同时移动两端销轴 · 暂定预压 0.50 mm。行程按铰点几何计算，回弹速度为演示设定，未标定实际弹力和阻尼。</small></article>"""
js+='const [H,upper,F,L,A,T]='+ (r/'data.json').read_text()+';'
js+="""
let yaw=.36,pitch=.68,zoom=1,mode=0,auto=false,slow=false,tm=0,prev=0;
const sides=['Deck'],q=[0],target=[0],vel=[0];
const rot=(p,a)=>[H[0]+(p[0]-H[0])*Math.cos(a)-(p[1]-H[1])*Math.sin(a),H[1]+(p[0]-H[0])*Math.sin(a)+(p[1]-H[1])*Math.cos(a)];
const ang=p=>Math.atan2(p[1]-F[1],p[0]-F[0]),axis=[(upper[0]-F[0])/L,(upper[1]-F[1])/L],point=d=>F.map((v,i)=>v+d*axis[i]);
let gear=0;
for(let [i,id] of ['ga','gb'].entries())$(id).onclick=()=>{gear=i;$('ga').classList.toggle('on',!i);$('gb').classList.toggle('on',!!i);draw()};
function draw(){
let v=+$('phase').value;$('stage').textContent=v===0?'已锁紧':v<33.34?'01　退出 M3':v<66.67?'02　分离双榫':'03　取出六角螺母';$('run').textContent=running?'暂停':'演示拆装';
"""+s[s.index(' let d=Math.min(2,devicePixelRatio)'):s.index(' let [dy,dz]=offset(amount),xs=')]+"""
const m=q.map((v,i)=>{let t=rot(upper,A*v),len=Math.hypot(t[0]-F[0],t[1]-F[1]);$('v'+i).textContent='后缘下压 '+(T[1]-rot(T,A*v)[1]).toFixed(2)+' mm';$('d'+i).textContent='每根额外缩回 '+Math.max(0,L-len).toFixed(2)+' mm　 ·　安装孔距 '+len.toFixed(2)+' mm　 ·　总压缩量 '+(32-len).toFixed(2)+' mm';$('s'+i).value=v*1000;return {a:A*v,b:ang(t)-ang(upper),delta:len-L}});
let tilt=m[0].a,hh=-14.5+6/Math.cos(tilt)+42*Math.tan(tilt);
let theta=Math.asin((hh+12.4)/Math.hypot(11.65,3.9))-Math.atan2(3.9,11.65);
let xx=-4+6*gear,zz=-5.6-gear,ex=31.5+xx*(Math.cos(theta)-1)-zz*Math.sin(theta),ez=xx*Math.sin(theta)+zz*(Math.cos(theta)-1),phi=Math.atan2(ez,ex),dl=Math.hypot(ex,ez)-31.5;
$('d0').textContent='中央每根压缩 '+Math.abs(dl).toFixed(2)+' mm　 ·　外侧每根压缩 '+Math.abs(m[0].delta).toFixed(2)+' mm　 ·　摇臂转角 '+Math.abs(theta*180/Math.PI).toFixed(1)+'°';
let center=mode===14?[178,-10,24]:mode>=12?[0,-62,16]:mode===11?[0,-141,11]:mode===5?[0,-141,15]:mode===10?[158,-112,20]:mode===9?[0,-141,11]:mode===8?[0,-141,11]:mode===7?[0,-141,11]:mode===7?[0,-142,10]:mode===6?[177+v*.10,-141,16]:mode===1||mode===2?[mode===1?189:-189,-118,20]:[0,-100,16],k=zoom*Math.min(w/(mode===1||mode===2?144:445),h/(mode===1||mode===2?60:210));
uni('scale',[2*k/w,2*k/h,.001]);uni('center',[dot(center,R),dot(center,U),0]);
gl.enable(gl.DEPTH_TEST);gl.enable(gl.CULL_FACE);gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
for(let o of objects.slice().sort((a,b)=>(a.mat===1)-(b.mat===1))){
 let n=o.name.slice(1).replace(/[01]$/,""),j=o.name[0]=='R'?1:0,z=m[0],pivot=H,turn=0,shift=[0,0],stretch=0;
 if(mode<12&&o.name.startsWith("R4_"))continue; if(mode===6&&!['Bridge','RRail','RLock','RTrap'].includes(o.name))continue; if(mode===5&&o.name!=="Bridge")continue; if(mode===10&&!(o.name==='Deck'||o.name.endsWith('3')&&o.name.startsWith('Deck')||o.name.startsWith('RRearPin')))continue; if((mode===1&&o.name.startsWith('L'))||(mode===2&&j))continue;
 if(mode===11&&(!n.startsWith("C")||n.startsWith("CTab")||n==="CBracket"))continue; if((mode===8||mode===9)&&!n.startsWith('C'))continue;
 if((mode===8||mode===9)&&o.name==='Deck')continue;
 if(o.name.startsWith('Deck')||['RearPin','RearCap','RearPinSpacer'].includes(n))turn=z.a;
 if(['Eye','Body','Neck','Seat','Ram','RearSeat','RearEye','Guide','Band','Seal'].includes(n)){pivot=F;turn=z.b;
 if(['Ram','RearSeat','RearEye'].includes(n))shift=[Math.cos(ang(upper)+turn)*z.delta,Math.sin(ang(upper)+turn)*z.delta];
 }
 let tx=0,tz=0,px=0,pz=0,spin=0,sign=0;
 if(n.startsWith('C')&&!['CBracket','CPivot','CPivotNut'].includes(n)&&!n.startsWith('CTab')){
 sign=j?1:-1;
 if(['CRocker','CSpacer','CContact','CContactNut','CRoller'].includes(n)){px=40;pz=-12.4;spin=theta}
 else{px=4.5;pz=-18;spin=n.startsWith('CFoot')?0:phi;tx=gear*6;tz=-gear;
 if(n.startsWith('CEnd')||['CRam','CRearEye'].includes(n)){tx+=dl*Math.cos(phi);tz+=dl*Math.sin(phi)}}
 }
 gl.uniform4f(un('lever'),px,pz,spin,sign);gl.uniform2f(un('travel'),tx,tz);
 for(let [name,val] of Object.entries({pivot,shift,axis}))gl.uniform2fv(un(name),val);
 gl.uniform1f(un('turn'),turn);gl.uniform1f(un('stretch'),stretch);
 gl.bindVertexArray(o.vao);gl.uniform1i(un('red'),o.name.startsWith('R4_Socket')?3:n==='CRocker'||n==='CBand'?2:n==='CRoller'||n==='CSeal'?3:n==='CBracket'||n==='CTabSeat'?5:n==='CEye'||n==='CRearEye'?5:o.name.startsWith('DeckFix')?3:o.name==='Bridge'?3:n.startsWith('Keeper')?0:n==='Fork'?4:mode===6&&n==='Trap'?2:n==='Lock'||n.startsWith('Nut')?5:n==='Band'?2:['Body','Seal'].includes(n)?3:['Seat','RearSeat','Lug','Eye','RearEye'].includes(n)?5:o.mat);let dx=j?1:-1;
 let off=o.name==='Bridge'?[0,3,-20]:n.startsWith('Keeper')?[0,6,-40]:n.startsWith('Nut')?[0,9,-60]:n.startsWith('Bolt')?[0,-4,25]:n==='Lock'?[dx*48,0,0]:n==='Trap'?[0,3,-20]:n==='Fork'?[0,0,0]:[dx*22,0,0];
 if(mode===7){
 const u=+$('phase').value/100,stage=i=>Math.min(1,Math.max(0,3*u-i));
 let dz=n.startsWith('Nut')?-40*stage(0):n.startsWith('Bolt')?27*stage(0):n.startsWith('Keeper')?-29*stage(1):o.name==='Bridge'?-15*stage(2):0;
 off=[0,-.14954*dz,.98875*dz];
 }
 if(mode===6){
 const phase=i=>Math.max(0,Math.min(1,v*.03-i));
 off=n==='Lock'?[23*phase(0)+16*phase(1),0,0]:n==='Rail'?[16*phase(1),0,0]:n==='Trap'?[0,-2.24*phase(2),14.83*phase(2)]:[0,0,0];
 } uni('offset',mode===6?off:[0,0,0]);
"""+s[s.index(' if(o.mat===1)'):s.index('function update()')]+"""
function stop(){auto=false;$('auto').className='';$('auto').textContent='自动按压'}
sides.forEach((side,i)=>{
 $('panels').insertAdjacentHTML('beforeend','<section><div class="line"><button id="p'+i+'">按住下压 · 松开回弹</button><output id="v'+i+'"></output></div><input type="range" min="0" max="1000" id="s'+i+'"><small id="d'+i+'"></small></section>');
 let btn=$('p'+i);btn.onpointerdown=e=>{stop();btn.setPointerCapture(e.pointerId);target[i]=1};btn.onlostpointercapture=btn.onpointercancel=btn.onpointerup=()=>target[i]=0;
 $('s'+i).oninput=e=>{stop();q[i]=target[i]=e.target.value/1000;vel[i]=0;draw()}
});
let running=false;
$('phase').oninput=()=>{running=false;draw()};
$('run').onclick=()=>{if(running){running=false;draw();return}running=true;let start=performance.now();function tick(t){if(!running)return;let v=Math.min(1,(t-start)/6500);$('phase').value=50*(1-Math.cos(2*Math.PI*v));draw();if(v<1)requestAnimationFrame(tick);else {running=false;draw()}}requestAnimationFrame(tick)};
function view(i){running=false;mode=i;$('joint').hidden=i!==6;$('panels').style.display=i===6?'none':'flex';document.querySelector('footer nav').style.display=i===6?'none':'flex';[yaw,pitch]=[[0,.65],[1.01,.68],[-1.01,.68],[0,1.57],[0,-1.7209],[0,-1.7209],[.78,.78],[Math.PI,-1.4207],[Math.PI,-.89],[Math.PI,1.4207],[1.16,-.51],[Math.PI,-.60],[-.31,.84],[0,1.57],[1.23,.36]][i];zoom=i===14?4.7:i===12?.65:i===13?.71:i===10?5.2:i>=8?3.48:i===7?2.46:i===6?3.65:i===5?1.13:i===4?.89:i===3?.94:1;[...$('views').children].forEach((el,j)=>el.classList.toggle('on',i===+el.dataset.index));draw()}
;['手托整体','右侧特写','左侧特写','俯视','底架','单板','侧脚拆装','底部特写','双摇臂','夹持俯视','耳板局部','透视联动','键盘合体','合体俯视','挂点螺丝'].forEach((n,i)=>{let b=document.createElement('button');b.dataset.index=i;b.textContent=n;b.onclick=()=>view(i);i===12?$('views').prepend(b):i===13||i===14?$('views').children[i-13].after(b):$('views').append(b)});
$('auto').onclick=()=>{if(auto){stop();target.fill(0)}else{auto=true;tm=0;$('auto').className='on';$('auto').textContent='停止演示'}};
$('slow').onclick=()=>{$('slow').classList.toggle('on');slow=!slow};
$('reset').onclick=()=>{stop();target.fill(0);q.fill(0);vel.fill(0);view(12)};
canvas.onpointerdown=e=>canvas.setPointerCapture(e.pointerId);canvas.onpointermove=e=>{if(canvas.hasPointerCapture(e.pointerId)){yaw-=e.movementX*.009;pitch=Math.max(-1.57,Math.min(1.57,pitch+e.movementY*.009));draw()}};
canvas.onwheel=e=>{e.preventDefault();zoom=Math.min(5,Math.max(.5,zoom*Math.exp(-e.deltaY*.001)));draw()};
function step(t){let dt=Math.min(.05,(t-prev)/1000)*(slow?.3:1);prev=t;tm=(tm+dt)%5;let changed=false;
for(let i=0;i<1;i++){if(auto)target[i]=+(tm>.45&&tm<1.6||tm>2.8&&tm<3.6);
if(Math.abs(target[i]-q[i])+Math.abs(vel[i])<.00001)continue;
let k=target[i]===1?23:13,x=q[i]-target[i],b=vel[i]+k*x,f=Math.exp(-k*dt);q[i]=target[i]+(x+b*dt)*f;vel[i]=(vel[i]-k*b*dt)*f;changed=true}
if(changed)draw();requestAnimationFrame(step)}
new ResizeObserver(draw).observe(canvas);view(12);requestAnimationFrame(step)
</script></html>"""
js=js.replace('vec3(.39,.44,.49)*(.42+.58*f)','vec3(.30,.34,.39)*(.35+.59*f)+.13*b*b+.15*strip').replace('vec4(.55+.3*f,.06,.17,1.)','vec4(.39+.38*f+.18*b,.035+.11*strip,.085+.1*strip,1.)')
(r/'P14_11.html').write_text(html+js)
