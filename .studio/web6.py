from pathlib import Path
import base64
old=Path('K65_Palm_P4');d=Path('K65_Palm_P6')
s=(old/'viewer.template').read_text()
s=s[:s.index('<aside>')]+'''<aside><h2>弧形双翼　/　一体底板</h2><p>中央间距 22 mm。两翼下方为同一张 4 mm 铝板，无中间拼接或旋转件。中间加一片落地支脚，双榫定位，M3×12 锁紧。</p>'''+s[s.index('<div><h2>右侧钩口'):]
s=s[:s.index(" $('linkstage')")]+s[s.index(" $('demo').textContent"):]
s=s[:s.index("$('linkslide').oninput")]+s[s.index("$('gap').oninput"):]
s=s[:s.index('   if(mode===6){')]+s[s.index('   o.z=0;'):]
s=s[:s.index(' if(mode===6){let origin')]+s[s.index(' if(mode===7){let origin'):]
for a,b in [('P4','P6'),('双钩手托','弧形手托'),('42 个 Ø8 孔 · 孔距 13.2 mm','9 × 5 个 Ø8 孔 · 孔距 13.2 mm<br>每侧另有 1 个装配孔'),('42 孔','45 孔＋装配孔'),('9 件板件','8 件板件'),('同形回钩半桥 × 2','一体底板'),('双钩咬合　/　沿板面法向嵌入，支脚从下方锁接','底面　/　左右挂钩与紧固件'),("'铝桥','托面','双钩'","'底板','托面','底面'"),('mode===4&&[19,26].includes(o.id)||mode===6&&[19,25,26].includes(o.id)','mode===4&&o.id===19||mode===6&&o.id>=18&&o.id!==22&&o.id!==23'),('o.id>=27&&o.id<=29','o.id>=25&&o.id<=27'),('158,-109.8,29.0','161,-113.2,29.0'),('(mode===6||mode===7)?0','mode===6?3:mode===7?0'),('yaw=.32,pitch=.95','yaw=-.34,pitch=1.03'),('yaw=.32;pitch=.95','yaw=-.34;pitch=1.03'),('<a href="Guide.html">查看试装说明及 DXF ↗</a>','<a href="Palm.step">手托 STEP ↗</a>　<a href="K65_with_Palm.step">组合 STEP ↗</a>')]:s=s.replace(a,b)
hook=(old/'Palm.html').read_text().split('</small></div><svg viewBox=')[-1].split('</svg>')[0]
s=s.replace('__HOOK__','<svg viewBox='+hook+'</svg>')
(d/'Palm.html').write_text(s.replace('__BINARY__',base64.b64encode((d/'K65_with_Palm.glb').read_bytes()).decode()))
s=s.replace("'底面','沉孔'","'支撑','沉孔'").replace('底面　/　左右挂钩与紧固件','中央支脚　/　双榫、M3×12 和螺母').replace('mode===6?3:','mode===6?0:').replace('yaw=.29;pitch=.76','yaw=.94;pitch=-.55').replace(' if(mode===7){let origin',' if(mode===6){let center=[0,-142.5,9];xs=[dot(R,center)-62,dot(R,center)+62];ys=[dot(U,center)-36,dot(U,center)+36]}\n if(mode===7){let origin').replace('new ResizeObserver(draw).observe(canvas);update();','new ResizeObserver(draw).observe(canvas);select(6);')
(d/'Palm.html').write_text(s.replace('__BINARY__',base64.b64encode((d/'K65_with_Palm.glb').read_bytes()).decode()))
