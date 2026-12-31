from pathlib import Path
src=Path('../K65_R4/viewer.template').read_text()
s=src[:src.index('</style>')].replace('K65 R4 · 外壳拆解','K65 Palm · 挂钩演示')+'''aside{padding:21px}aside svg{display:block;width:100%;border-radius:8px;margin:12px 0}
#demo{background:#bc173d;color:#fff;font-size:14px;padding:12px;width:100%}#phase{font-weight:600;line-height:1.55}#tip{min-height:44px}
a{color:#bc173d;text-decoration:none}aside h3{margin-top:22px;border-top:1px solid #e5e4e1;padding-top:17px;font-size:14px}
#gap{width:100%;margin:16px 0}#modes{display:flex;gap:4px}#modes button{padding:7px 10px}
@media(max-width:850px){section{height:54dvh;min-height:310px}aside{max-width:500px;margin:auto}aside svg{max-height:230px}nav{justify-content:center}#hint{top:64px}}
</style><header><strong><b>K65</b>双弧挂钩手托</strong><small>PALM　/　P1</small></header>
<main><section><canvas id="scene"></canvas><nav><div class="panel" id="modes"></div></nav><div id="hint"></div><div id="error"></div><div class="tools"><div class="panel" id="views"></div><div class="panel"><button id="reduce">−</button><button id="plus">＋</button><button id="reset">复位</button></div></div></section>
<aside><div><h2>右侧钩口</h2><small>侧视放大</small></div>__HOOK__
<div id="phase"></div><p id="tip"></p><input type="range" min="0" max="1000" value="1000" id="gap" aria-label="挂钩安装行程">
<button id="demo">播放安装过程</button><p>红色圆环是装在键盘上的轴套。拖动滑块可正放或倒放装卸过程。</p><h3>结构尺寸</h3>
<p>355 × 104 mm 透红托面<br>前低后高，17.4 至 32.9 mm<br>8 mm 亚克力 · 4 mm 铝合金</p>
<p>拖动旋转，滚轮缩放。按住 Shift 平移。<br><a href="Guide.html">查看试装说明及 DXF ↗</a></p></aside></main>
<script>'''
s+=src[src.index('const $='):src.index('let endOnly')].replace('catalog=__CATALOG__,','').replace('id:catalog.findIndex(([code])=>m.name===code||m.name.startsWith(code+"_"))','id:i').replace("gl.getProgramInfoLog(prog)","gl.getProgramInfoLog(prog)")
s+="""
let mode=0,view=0,yaw=-.48,pitch=.74,zoom=1,pan=[0,0],amount=1,playing=false,anim=0;
function fit(){zoom=1;pan=[0,0]}
const clamp=t=>Math.max(0,Math.min(1,t));
function offset(t){
 if(t<=.31)return [-80+66*t/.31,0];
 if(t<=.5)return [-14,4*(t-.31)/.19];
 if(t<=.8)return [-14+14*(t-.5)/.3,4];
 return [0,4*(1-t)/.2];
}
"""
s+=src[src.index('function draw()'):src.index('let xs=[]')]
s+="""
 let [dy,dz]=offset(amount),xs=[],ys=[];
 let list=objects.filter(o=>mode===0||mode===1&&o.id>=18&&o.id<22||mode===2&&o.id>=18||mode===3&&[16,21,23].includes(o.id));
 for(let o of list){
   o.off=mode===2?o.dir:((mode===0||mode===3)&&o.id>=18&&o.id<22?[0,dy,dz]:[0,0]);
   o.z=0;
   for(let point of o.box){
      let v=point.map((x,i)=>x+o.off[i]);o.z+=dot(C,v)/8;
      if(mode!==3){xs.push(dot(R,point));ys.push(dot(U,point));if(mode===2){xs.push(dot(R,v));ys.push(dot(U,v))}}
   }
 }
 if(mode===3){let origin=[179,-30,20];xs=[dot(R,origin)-43,dot(R,origin)+43];ys=[dot(U,origin)-22,dot(U,origin)+22]}
 if(mode===0&&amount<1){for(let o of list)if(o.id>=18&&o.id<22)for(let v of o.box){let u=[v[0],v[1]-80,v[2]];xs.push(dot(R,u));ys.push(dot(U,u))}}
"""
s+=src[src.index(' if(!list.length)'):src.index('function update()')]
s+="""
function update(){
 let [dy,dz]=offset(amount);
 $('arm').setAttribute('transform','translate('+dy+','+(-dz)+')');
 $('gap').value=amount*1000;
 let i=amount<.31?0:amount<.5?1:amount<.8?2:amount<.999?3:4;
 $('phase').textContent=['01　沿桌面靠近','02　抬高 4 mm','03　推入 14 mm','04　落回桌面','已就位　·　轴套进入上槽'][i];
 $('tip').textContent=['侧脚先从上框下方穿过。','接近轴套后，再将两侧同时抬起。','保持抬高，让轴套顺着横槽滑入。','对准槽底后轻放，让两个支脚落桌。','平拉会被钩口挡住。拆卸时先抬起，再向外拉。'][i];
 [...$('modes').children].forEach((el,k)=>el.classList.toggle('active',k===mode));
 [...$('views').children].forEach((el,k)=>el.classList.toggle('active',k===view));
 $('hint').textContent=['R4 外壳　/　双侧挂接','单独手托　/　轴套留在键盘上','4 种板件　/　6 件，含两枚轴套','右端外翼与挂钩　/　隐藏上框及邻件'][mode];
 $('demo').textContent=playing?'暂停演示':'播放安装过程';
 draw()
}
const angles=[['立体',-.48,.74],['俯视',0,Math.PI/2],['侧视',Math.PI/2,0],['底视',0,-Math.PI/2]];
function setView(i){view=i;[,yaw,pitch]=angles[i];fit();update()}
function stop(){playing=false;cancelAnimationFrame(anim)}
function select(k){stop();mode=k;amount=1;setView(mode===3?2:0)}
function btn(parent,label,fn){let e=document.createElement('button');e.textContent=label;e.onclick=fn;$(parent).appendChild(e)}
angles.forEach(([label],i)=>btn('views',label,()=>setView(i)));
['组合','手托','爆炸','挂钩特写'].forEach((label,i)=>btn('modes',label,()=>select(i)));
$('reset').onclick=()=>select(0);
$('gap').oninput=e=>{stop();if(mode===1||mode===2)select(0);amount=+e.target.value/1000;update()};
$('demo').onclick=()=>{
 if(playing){stop();update();return}
 if(mode===1||mode===2)select(0);
 if(amount>=.999)amount=0;
 playing=true;let start=performance.now()-amount*7200;
 function step(now){if(!playing)return;amount=clamp((now-start)/7200);if(amount>=1)playing=false;update();if(playing)anim=requestAnimationFrame(step)}
 anim=requestAnimationFrame(step);
};
"""
s+=src[src.index('let drag=null;'):]
Path('viewer.template').write_text(s)
