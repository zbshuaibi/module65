from output import *
import base64
p=root/'Review'
v=cq.importers.importStep(str(p/'P8_joint.step')).val().Solids()
print(len(v),[round(q.BoundingBox().xmin) for q in v])
items=[('Base',v[1],4,(0,0,0)),('Hook',v[3],4,(12,0,0)),('Bolt',v[-2],4,(31,0,0)),('Nut',v[-1],4,(0,-2,14))]
s=(root/'Palm.html').read_text()
i=s.index("atob('")+6
s=s[:i]+base64.b64encode(glb(items)).decode()+s[s.index("'",i):]
s=s[:s.index('<aside>')]+'''<aside><h2>P8　/　右侧连接</h2><p>隐藏托面，左右结构对称。拖动滑块分开侧脚、螺丝与螺母。</p><h3 id="status">装配状态</h3><input id="slide" type="range" min="0" max="100" value="42" style="width:100%"><div style="display:flex;justify-content:space-between"><small>合拢</small><small>拆开</small></div><h3>两处定位</h3><p>两枚铝榫中心距 44 mm，每枚宽 12 mm，插深 3.85 mm。侧脚窗口 12.4 × 4.32 mm。</p><h3>一处锁紧</h3><p>红色为 M3×16 螺丝和 M3 螺母。螺母压靠 T 槽外肩，装配时需要夹住螺母，防止跟转。</p><p>此处补画了原清单中的紧固件，未改变切割轮廓。</p></aside>'''+s[s.index('</aside>')+8:]
s=s.replace('弧形手托','连接检查').replace('挂钩演示','侧脚连接').replace('amount=1','amount=.42')
s=s[:s.index(' let list=objects.filter')]+''' let list=objects;
 for(let o of list){o.off=o.dir.map(v=>amount*v);o.z=0}
 let origin=[183,-141,17];xs=[dot(R,origin)-50,dot(R,origin)+50];ys=[dot(U,origin)-37,dot(U,origin)+37];
'''+s[s.index(' if(!list.length)'):]
s=s[:s.index("mode===3?((o.id")]+'''o.id>=2?2:o.id===1?3:4'''+s[s.index(");uni('offset'"):]
s=s[:s.index('function update()')]+'''function update(){
 $('status').textContent='拆开程度　'+Math.round(amount*100)+'%';
 $('hint').textContent='右侧脚　/　双榫与 M3 紧固件';
 [...$('views').children].forEach((el,k)=>el.classList.toggle('active',k===view));draw()
}
'''+s[s.index('const angles='):]
s=s.replace("['立体',-.48,.74]","['立体',1.09,.78]")
s=s[:s.index("['组合','手托'")]+"""$('reset').onclick=()=>{amount=.42;$('slide').value=42;setView(0)};
$('slide').oninput=e=>{amount=e.target.value/100;update()};
"""+s[s.index('canvas.onpointerdown'):]
s=s.replace('select(3);','setView(0);')
(p/'Joint.html').write_text(s)
