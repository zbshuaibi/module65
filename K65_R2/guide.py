"""Generate an illustrated companion guide from exported geometry. R2 dimensions."""
import cadquery as cq, csv
from pathlib import Path
folder=Path(__file__).resolve().parent
notes=[
'每侧 7 个 Ø21.5 圆孔，中央开 44 × 29 的圆角窗。通过 12 个孔连接 X 撑，另有 2 孔与盖片共用。',
'整片切出四臂和 13 条中缝。每端两只舌片穿过侧板，舌片内的矩形槽接纳锁片。',
'在 X 撑中央格栅的后缘上方。两孔穿过 X 撑和底板，叠厚合计 11。',
'装于靠近使用者的一侧，左右各有一个端榫。上面两只凸耳进入上框的前排槽。',
'两组各 23 条竖槽，中间留弧形缺口。该处未按特定接口尺寸设计。',
'前后挂钩包住上框，下面的两组槽分别接纳横梁和 X 撑。侧板图中右端对应键盘后方。',
'双齿从下方穿过 X 撑的矩形槽，中央部分夹在内侧挂耳板与外侧翼板之间。此锁法是推定方案。',
'三条横槽朝后。两处矩形窗让 X 撑端头穿入，外端面比翼板内缩 0.2。两个圆孔与 06、07 对齐。',
'两侧各 18 道短槽，右前另有 3 道刻槽，均切穿。左右横向长槽共 4 个，供前后横梁上端定位。']
cards=[]
for i,(code,title,mat,t,num,w,h,count) in enumerate(list(csv.reader((folder/'BOM.csv').open(encoding='utf-8-sig')))[1:]):
    f=next((folder/'DXF').glob(code+'_*.dxf'))
    face=cq.importers.importDXF(str(f),tol=1e-5).val()
    b=face.BoundingBox()
    path=''
    for wire in face.Wires():
        pts=wire.sample(.015)[0]
        path+='M'+' '.join(f'{v.x:.3f},{-v.y:.3f}' for v in pts)+'Z'
    clr='#cb2247' if mat=='PMMA' else '#748392'
    svg=f'<svg viewBox="{b.xmin-2} {-b.ymax-2} {b.xlen+4} {b.ylen+4}"><path fill="{clr}" fill-rule="evenodd" d="{path}"/></svg>'
    material='亚克力' if mat=='PMMA' else '铝合金'
    cards.append(f'<article><div>{svg}</div><section><h3><b>{code[:2]}</b>{title} × {num}</h3><small>{material}　{w} × {h} × {t} mm</small><p>{notes[i]}</p><a href="DXF/{f.name}">查看 DXF ↗</a></section></article>')
head='''<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>K65 · 外壳结构说明</title>
<style>
body{background:#f5f4f1;color:#21252a;font:15px/1.75 -apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif;max-width:1060px;padding:4% 5%;margin:auto}header{border-bottom:1px solid #bbb;display:flex;align-items:center;justify-content:space-between}b,a{color:#b31338}header b{font:italic 900 30px Arial}a{font-size:14px;text-decoration:none}a:hover{text-decoration:underline}h1{font-size:clamp(26px,4vw,44px);letter-spacing:-.04em;margin:28px 0 5px}p{margin:5px 0 14px}h2{margin-top:35px}h3{font-size:18px;margin:0}h3 b{margin-right:12px;font:600 15px monospace}small{font-size:14px;color:#606974}figure{margin:0}img{display:block;width:100%}figcaption{padding:9px 0 16px;color:#535960;font-size:13px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}article{background:#fff;display:grid;grid-template-columns:46% auto;align-items:center;border-bottom:1px solid #e5e3e0;padding:20px 28px;gap:28px}article div{text-align:center;display:flex;align-items:center;justify-content:center}article p{font-size:14px;margin-bottom:0}svg{width:100%;max-height:154px}article:nth-child(3) svg{width:55%}article:nth-child(n+6):nth-child(-n+8) svg{width:80%}li{margin:9px 0}footer{font-size:13px;border-top:1px solid #bbb;padding-top:14px;margin-top:25px}aside{border-left:3px solid #c5153d;padding:0 15px;margin:20px 0}
@media(max-width:650px){article,.grid{grid-template-columns:1fr}article{padding:18px;gap:14px}header b{font-size:22px}}
@media print{article,figure,li{break-inside:avoid}body{padding:0;font-size:12px}article{padding:10px}article a{display:none}svg{max-height:90px}}
</style>
<header><b>K65　/　R2</b><div><a href="K65.html">交互拆解 ↗</a>　<a href="K65.step">装配 STEP ↗</a></div></header>
<h1>65% 键盘外壳结构说明</h1>
<p>尺寸推定版　·　铝合金 7 件，透明红亚克力 5 件　·　以下尺寸均为毫米</p>
<figure><img src="Assembly.png"><figcaption>01　左前方。平放的底板支撑 X 形铝板。前低后高的横梁配合两端挂耳，确定上框斜度。</figcaption></figure>
<div class="grid"><figure><img src="Bottom.png"><figcaption>02　翻到底面可见收腰轮廓、14 个圆孔和中央格栅。</figcaption></figure><figure><img src="Rear.png"><figcaption>03　从后面可见两组竖槽、中央弧口和端板三条横槽。</figcaption></figure></div>
<aside><b>参考图没有比例尺。</b> 上框和底板的颜色、镂空形式、双层侧板及 X 形撑来自可见外观。厚度、倾角、孔位、挡块、锁片、榫槽与连接方法均为本版设计假设。省略品牌字样、脚垫和五金实体，仅保留外壳的连接孔。没有设计或校核 PCB、定位板、键帽和轴体。</aside>
<h2>尺寸基准</h2>
<p>以底板下表面中心为原点，X 向右，Y 向后，Z 向上。总外廓约 356 × 140.10 × 34.83。底板平放，厚 5。X 撑位于 Z = 5 至 8。上框下表面中心高 21.5，绕 X 轴倾斜 5°，前后缘下表面分别高约 15.83 和 27.17。</p>
<p>上框平面尺寸 356 × 130。按 16U × 5 行、键距 19.05 估计键区，长宽各加 1.6，得到 306.4 × 96.85 的开口包络。右前方暂取 0.5U 间隔，扣除两侧余量后挡块宽 7.925，伸入 19.05。65% 配列有多种底行布局，必须用目标键区复核。</p>
<h2>分件与切割轮廓</h2>
<figure><img src="Exploded.png"><figcaption>04　爆炸位置仅表明部件关系。下方轮廓取自 DXF，各图缩放比例不同。标注顺序为板面外接宽 × 高 × 板厚。</figcaption></figure><main>'''
tail='''</main>
<h2>建议试装顺序</h2><ol>
<li>将 02 平放在 01 上，再将 03 放在 02 上。先对正 12 处底板连接孔与 2 处共用孔。普通连接处叠厚 8，中央两处叠厚 11。</li>
<li>将 04、05 的上端凸耳装入 09 的四个槽，保持前低后高。临时托住横梁和上框，将两块 06 分别从左右向中心推入，使横梁端榫和 X 撑舌片进入对应槽位，同时让前后挂钩包住上框边缘。</li>
<li>将两块 07 从底部向上插入伸出的 X 撑舌片。把 08 从外侧套到舌片末端，对齐每端两组侧孔。06、07、08 总叠厚为 10。侧孔中心位于 Y = ±18、Z = 12.2，贯穿方向平行 X 轴。</li>
<li>核对定位和水平后再决定紧固方式。18 处孔轴均按 Ø3.4 通孔预留，未做沉头或螺纹。若装普通螺栓，底部头部可能凸出，需为桌面支承及内部螺母另留空间。</li></ol>
<h2>打样前的检查</h2>
<p>9 份 DXF 均为 1∶1 毫米图，按文件名末尾的数量下料。所有板件均为等厚板，平面轮廓与孔槽均贯穿，不需要折弯或铣腔。外形含样条曲线，先确认切割软件支持 SPLINE。若改为钻孔，须在切割路径中排除对应圆孔。</p>
<p>榫槽名义单侧间隙 0.15，图中未预补激光割缝。建议先实测 3、4、5 毫米板厚，再用相同板材试切榫槽与窄缝。重点检查 07 锁片根部、08 三横槽间的薄边、上框四角挂钩及紧固处的开裂风险。</p>
<p>模型已检查 12 个实体的静态体积干涉、18 处通孔轴线、STEP 回读与 DXF 轮廓闭合。未验证实物强度、装配公差、线缆接口及键盘内件净空。加工前至少复核上框实测宽深、键区底行、前后高度和端板孔距。</p>
<footer>模型文件　<a href="K65.glb">GLB</a>　·　<a href="K65_exploded.step">爆炸 STEP</a>　·　<a href="BOM.csv">零件表</a>　·　<a href="build.py">CadQuery 源码</a>
<p>复现环境为 Python 3.9、CadQuery 2.5.2、ezdxf 1.4.2、NumPy 2.0.2。在副本中运行 python3 build.py 重新生成 STEP、DXF、BOM、GLB 和交互页面。参数 BLOCK_U 设为 0 可去掉挡块。若大幅调整倾角或尺寸，需要同步修改侧板轮廓。静态渲染和说明文字对应本次 R2 版本。</p></footer></html>'''
(folder/'Guide.html').write_text(head+''.join(cards)+tail)
