from pathlib import Path
import base64
h=Path('../K65_R4/K65.html').read_text()
h=h.replace('let objects=g.meshes.map','''catalog.push(["16","液压组件","AL",4,4,48,13]);
const data=Uint8Array.from(atob("'''+base64.b64encode(Path('modules.bin').read_bytes()).decode()+'''"),v=>v.charCodeAt(0)).buffer;
let size=new DataView(data).getUint32(12,true),extra=JSON.parse(new TextDecoder().decode(new Uint8Array(data,20,size)));
function make(g,buf,l){
function read(i){let a=g.accessors[i],v=g.bufferViews[a.bufferView];return new (a.type=='SCALAR'?Uint32Array:Float32Array)(buf,28+l+v.byteOffset,v.byteLength/4)}
return g.meshes.map''').replace('let endOnly','}let objects=make(g,buf,l).concat(make(extra,data,size));let endOnly').replace('if(red==1)','if(red==2){outColor=vec4(vec3(.94,.51,.09)*(.78+.39*k)+.18*strip,1.);}else if(red==1)').replace('if(o.mat)','if(o.mat==1)').replace('a.mat-b.mat','(a.mat==1)-(b.mat==1)').replace('原图装配 · 8-30','H1 · 内梁液压布局').replace('13 种板件　/　18 件','R4 原壳　/　四组避震').replace('铝合金\')+','铝合金\')+').replace("mat==='PMMA'?'亚克力':'铝合金'","i===13?'摇臂板厚':mat==='PMMA'?'亚克力':'铝合金'").replace('只装整条双钩侧板。','金色为拟装避震器及滚轮。轴孔尚未开设，未含内胆、限位和紧固件，仅供空间评估。').replace('yaw=-.61,pitch=.62','yaw=-.22,pitch=1.03').replace('K65 R4 · 外壳拆解','K65 H1 · 空间评估')
Path('H1.html').write_text(h)
