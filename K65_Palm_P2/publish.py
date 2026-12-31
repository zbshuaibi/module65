from palm import *
from html import escape
def contour(f):
    path=''
    for w in f.Wires():
        pts=w.sample(.006)[0]
        path+='M'+' '.join(f'{v.x:.3f},{-v.y:.3f}' for v in pts)+'Z'
    return path
def bottom(q):return min(q.Faces(),key=lambda f:f.Center().z)
def hook_svg(dx,dz,id=''):
    p=contour(bottom(d))
    return f'''<svg viewBox="-48 -37 39 30" xmlns="http://www.w3.org/2000/svg" aria-label="挂钩与轴套侧视放大图">
    <rect x="-48" y="-37" width="39" height="30" fill="#eeefec"/>
    <path d="M-50 -40 H-8 V-35 L-50 -30.8Z" fill="#b0243e" opacity=".82"/>
    <path d="M-48 -15 H-9" stroke="#babcb8" stroke-dasharray=".55 .65" stroke-width=".08"/>
    <path d="M{py} -8 V-35" stroke="#a9acaa" stroke-dasharray=".5 .5" stroke-width=".09"/>
    <path id="arm{id}" transform="translate({dx},{-dz})" d="{p}" fill-rule="evenodd" fill="#a2afbb" stroke="#415260" stroke-linejoin="round" stroke-width=".17"/>
    <circle cx="{py}" cy="{-pz}" r="2.5" fill="#c61b42" stroke="#8c0f27" stroke-width=".15"/>
    <circle cx="{py}" cy="{-pz}" r="1.35" fill="#f3f1ec"/>
    <path d="M{py-0.65} {-pz}h1.3M{py} {-pz-.65}v1.3" stroke="#6b3f40" stroke-width=".11"/>
    </svg>'''
# DXF for a single preliminary dry fit. Rigid hook rests on the same two feet as the final part.
trial=cq.Compound.makeCompound([bottom(d),bottom(e).translate((-119,35,0))])
fn=root/'Test_one_side_AL4.dxf'
cq.exporters.export(wp().newObject([trial]),str(fn),exportType='DXF')
test=cq.importers.importDXF(str(fn),tol=1e-5)
assert len(test.vals())==2 and all(t.isValid() for t in test.vals())
css='''*{box-sizing:border-box}body{margin:0;color:#242629;background:#f5f4f1;font:15px/1.6 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif}main{max-width:1180px;margin:0 auto;padding:32px 36px}b{color:#bb173b}header{font-weight:600;letter-spacing:1px;border-bottom:1px solid #d6d4d0;padding-bottom:15px;display:flex;align-items:center;justify-content:space-between}header b{font:italic 900 24px Arial}h1{font-size:30px;letter-spacing:-.03em;margin:19px 0 6px}h2{font-size:21px;margin:28px 0 10px}p{margin:5px 0 14px}small{color:#686a69}figure{margin:0}img,svg{width:100%;display:block}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.grid figure{background:white;border:1px solid #dadbd8}.grid figcaption{padding:10px 15px 14px;font-weight:600}.grid figcaption b{font:600 14px monospace;margin-right:10px}aside{border-left:3px solid #bf1b40;padding:2px 15px;margin:24px 0}a{color:#b81738;text-decoration:none}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:10px;border-bottom:1px solid #dadbd8}th{color:#585d61;font-weight:500}td:nth-child(1){white-space:nowrap}article{display:flex;gap:14px;align-items:center}article figure{width:50%}li{margin:6px 0}@media(max-width:680px){main{padding:18px}.grid{grid-template-columns:1fr}table{font-size:12px}th,td{padding:4px}article{display:block}article figure{width:100%}}'''
head='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>K65 Palm · 挂钩手托</title><style>'+css+'</style><main><header><b>K65　/　PALM</b><span>P2　·　R4 外壳适配</span></header>'
diagram='<h1>挂钩怎样扣住键盘</h1><p>从右侧看，红色圆环是固定在外翼板上的轴套。手托向右推入，落桌后，钩口挡住轴套。</p><div class="grid">'
for k,(dy,dz,desc) in enumerate([(-14,4,'抬高 4 mm，钩口对准轴套'),(0,4,'向键盘推入 14 mm'),(0,0,'放回桌面，挂钩就位')]):
    diagram+=f'<figure>{hook_svg(dy,dz,k)}<figcaption><b>0{k+1}</b>{desc}</figcaption></figure>'
diagram+='</div><p style="margin-top:14px"><small>先沿桌面平推到轴套前方，再按图操作。拆卸时先抬起 4 mm，向外拉 14 mm，放回桌面后再拉出。</small></p>'
(root/'Hook.html').write_text(head+diagram+'</main></html>')
plan='<svg viewBox="-185 -60 370 120" xmlns="http://www.w3.org/2000/svg">'
for obj in (a,left):
    plan+=f'<path fill="#c72145" fill-rule="evenodd" d="{contour(bottom(obj))}"/>'
for x in [-100,100]:
    plan+=f'<rect x="{x-48}" y="-22" width="96" height="48" rx="4" fill="#ffffff1e" stroke="white" stroke-width=".45" stroke-dasharray="2 1.6"/><text x="{x}" y="4" text-anchor="middle" fill="white" font-size="5.6" font-family="Arial">96 × 48 mm</text>'
plan+='</svg>'
(root/'Plan.html').write_text(head+'<h1>掌根支撑区</h1><p>虚线内保持平整无孔，圆孔由背缘向中间延伸。</p>'+plan+'</main></html>')
guide='''<h1>双翼挂钩手托</h1><p>左右挂钩和轴套沿用上一版。两片透红托面之间露出银色铝桥，中央两圈弧槽直接从桥面切出。手托前后各有一条横梁，两侧支脚落桌。首次安装需固定两个轴套，之后拆装无需工具。</p>
<p><a href="Palm.html">交互演示 ↗</a>　<a href="K65_with_Palm.step">组合 STEP ↗</a>　<a href="Palm.step">手托 STEP ↗</a>　<a href="Test_one_side_AL4.dxf">单侧试切 DXF ↗</a></p>
<img src="Palm.png" alt="双翼托面"><h2>44 个圆孔的分布</h2><p>每侧后排 9 孔直接贯通，直径由内到外从 9 mm 渐减至 4.2 mm。第二排错开半个孔距，8 孔加上内沿 5 孔均露出银色铝面。这里的 44 孔不含固定孔和两端短槽。装配后内排孔底封闭，清洁时可卸下单片托面。</p><img src="Plan.png" alt="掌根连续区域及孔位"><h2>一体切出的双梁铝桥</h2><p>两个 102 × 42 mm 的长圆窗减去掌根下方的材料。两条长梁经中央圆弧槽区域连在一起，中央支脚用双榫定位。空载时设计留空 0.25 mm，受压下挠后才接触桌面。实际间隙需考虑板材平直度和桌面情况。</p><img src="Bridge.png" alt="铝桥俯视"><h2>与键盘组合</h2><img src="Together.png" alt="手托与 R4 外壳装配效果"><h2>高度与轮廓</h2>
<p>以 R4 底板下表面为桌面。键盘上框前沿中部约高 35.6 mm。手托上表面靠键盘一侧最高 32.9 mm，两翼靠使用者一侧最低 17.4 mm，斜度 8.6°。两片托面总外宽 355 mm，板面最大进深 104 mm。左右侧脚外宽 364 mm。安装后外廓向前增加约 104 mm。高度按裸壳估算，尚未做实物输入测试。</p>
<img src="Exploded.png" alt="手托分件图">'''
guide+=diagram
guide+='''<aside><b>先试左侧或右侧一片。</b>　单侧试切图含一个完整侧脚和一个轴套，使用 4 mm 铝板。合适时可直接用于成品。试切图与正式 DXF 有重复件，勿重复计数。先确认键盘底面实际离桌高度、侧面螺钉头部和上框下沿，必要时修正挂点。</aside>
<h2>首次装配</h2><ol>
<li>每侧用三横槽外翼板中央两孔中靠前的一孔。沿用 R4 坐标，中心 Y = −18.836 mm，Z = 23.057 mm。轴套外径 5 mm、孔径 2.7 mm、厚 4 mm，贴合外侧面。装入适长的 M2.5 螺钉固定，螺钉头外径须不大于 5 mm。先核对现有螺母和夹紧长度，保证轴套同心。不要在 R4 上另钻孔。</li>
<li>先将 E 支脚双榫插入 B 铝桥中央两处槽孔，使高端朝键盘。将一枚薄 M3 螺母放进支脚 T 形槽，用一颗低头 M3×12 从铝桥中央圆孔向下锁紧。核对螺母厚度不超过 2.8 mm、对角不超过 6.6 mm。</li><li>A 图为右片，两片按同一图切出，左边翻面使用。若材料有指定表面，则需镜像切左片。圆孔排朝键盘，内凹边朝中央。每片四孔与铝桥对齐，两片共用 8 组低头 M3 穿栓及螺母，夹紧厚度 12 mm。亚克力接触边需去毛刺、磨圆和抛光，建议试样 R1.5–2。图纸保留直切断面，未预扣倒圆。</li>
<li>将铝桥两端的横舌各插入侧脚两处矩形孔。两侧各从外向内用一颗 M3 螺钉穿过侧脚圆孔，拧入铝桥 T 形槽捕获的螺母。可先试 M3×16 和厚不超过 2.8 mm、对角不超过 6.6 mm 的螺母，锁紧时扶住螺母。确认上方窗口留空、下方不触桌。五金为选配规格，未建实体。</li>
<li>侧脚只在最后 14 mm 行程抬高。向内推到底后放下，使侧脚两处平底均落桌。确认手托不晃动、不会平拉脱出，也不把键盘架空。挂钩只限位，不用手托提起键盘。</li></ol>
<h2>五种板件</h2><table><tr><th>板件</th><th>材料</th><th>板面外接尺寸 / mm</th><th>数量</th><th>轮廓</th></tr>'''
for code,name,mat,t,qty,w,h,n in catalog:
    file=next((root/'DXF').glob(code+'*.dxf'))
    guide+=f'<tr><td>{code[0]}　{name}</td><td>{t} mm '+('亚克力' if mat=='PMMA' else '铝合金')+f'</td><td>{w} × {h}</td><td>{qty}</td><td><a href="DXF/{file.name}">DXF</a></td></tr>'
guide+='''</table><h2>试配边界</h2><p>8 个板件包括 2 个留在键盘上的轴套。激光轮廓为 1∶1 毫米图，圆形小件可由打孔或管料定长切片完成。样条曲线须由切割软件正确识别。未做割缝、表面处理或实测板厚补偿。</p>
<p>名义模型已核查手托内部、手托与 R4 的静态干涉、螺杆孔道和三段装卸行程。钩口宽 5.66 mm，轴套单边余量 0.33 mm，轴向接触宽度 3.25 mm。上框下沿平推余量保守值约 0.48 mm，抬起后约 0.34 mm。若螺钉头、脚垫或实际厚度改变，这些余量可能消失。两侧挂臂与原侧板名义横向间距 0.75 mm，路径内其他外露螺钉需避让。</p>
<p>此方案为初样。未验证承载、疲劳、滑动磨损和舒适度。组合文件保留 R4 原图装配及其已有内部干涉，未改动键盘零件。演示省略键盘内件、紧固件和桌面保护垫。</p>
<small>在副本内使用 Python 3.9、CadQuery 2.5.2、ezdxf 1.4.2 和 NumPy 2.0.2，依次运行 palm.py、check.py、output.py、publish.py。脚本与静态说明对应本次名义尺寸。<a href="Motion_check.txt">几何检查记录</a></small>'''
(root/'Guide.html').write_text(head+guide+'</main></html>')
if (root/'viewer.template').exists():
    data=base64.b64encode((root/'K65_with_Palm.glb').read_bytes()).decode()
    (root/'Palm.html').write_text((root/'viewer.template').read_text().replace('__BINARY__',data).replace('__HOOK__',hook_svg(0,0)))
