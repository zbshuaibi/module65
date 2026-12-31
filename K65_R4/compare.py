from fit import *
def local(i):
    if i==161:return flat(i,bowRef,0)
    if i==1000:return flat(i,center(i),0)
    if i==1035:return flat(i,center(i),0).rotate((0,0,0),(0,0,1),180)
    if i in (39,72,231):return flat(i,mid(i+1,i+2),0)
    if i==240:return flat(i,mid(i+3,i+4),0)
    return flat(i,center(i),0)
def path(s,color):
    f=min(s.Faces(),key=lambda f:f.Center().z)
    h=''
    for w in f.Wires():
        pts=w.sample(.009)[0]
        h+='M'+' '.join(f'{v.x:.4f},{-v.y:.4f}' for v in pts)+'Z'
    return f'<path fill="{color}" fill-rule="evenodd" d="{h}"/>'
def svg(s,t=None):
    b=s.BoundingBox()
    c='#c91b42' if b.zlen>5 else '#697785'
    img=path(s,'#ff912a' if t else c)
    if t:img+=path(t,c)
    return f'<svg viewBox="{b.xmin-1} {-b.ymax-1} {b.xlen+2} {b.ylen+2}">{img}</svg>'
changes={3:'后缘局部切平，让出后格栅梁所在空间，保留六孔。',4:'略扩两端缺口，避开端板。',5:'略扩两端缺口，避开端板。',8:'放宽四处与长梁连接的槽口。',9:'放宽四处槽口，每侧向外移 0.0175 mm。',10:'沿 X 撑倾斜方向加长前后斜槽，放宽两处内梁孔。',11:'调整上框槽和内梁孔，取消上一版为分体钩增设的两个通孔。'}
rows=[]
for code,title,m,t,q,w,h,n in catalog:
    j=next(j for j,(k,*_) in enumerate(parts) if k.startswith(code))
    k=parts[j][0]
    idx=int(code[:2])
    s=local(sources[j])
    row=f'<article><div><h3>{code[:2]}　{title} × {q}</h3>{w} × {h} × {t} mm<p>'+changes.get(idx,'保留原轮廓。')+'</p></div><div>'+svg(s,mod.get(k))+'</div></article>'
    rows.append(row)
html='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>K65 / 8-30 拆件对照</title><style>
body{background:#f7f6f3;color:#20242a;max-width:1060px;margin:4% auto;padding:0 5%;font:15px/1.7 -apple-system,"PingFang SC",sans-serif}h1{font-size:clamp(23px,3vw,40px);margin:18px 0 0}h2{font-size:22px;margin-top:32px}h3{margin:0;color:#171c20}a,b{color:#bc153c}a{text-decoration:none}a:hover{text-decoration:underline}article{display:grid;grid-template-columns:37% 1fr;gap:26px;align-items:center;padding:20px;background:white;border-bottom:1px solid #e8e8e8;break-inside:avoid}article p{margin:6px 0;color:#525c62}svg{width:100%;max-height:210px}nav{display:flex;flex-wrap:wrap;gap:20px;padding:12px 0;border-top:1px solid #b6b7b7}aside{border-left:3px solid #dc802c;padding:0 14px}img{width:100%}.caption{font-size:13px;color:#68696b}details{margin:24px 0}summary{cursor:pointer} @media(max-width:670px){article{grid-template-columns:1fr;gap:8px}article svg{max-height:150px}}</style>
<b>K65　/　R4　·　8-30 DXF</b><h1>键盘外壳分件与试配对照</h1>
<p>13 种板件，装配 18 件。按最新规格，透红亚克力 3 件均厚 8 mm，铝合金 15 件均厚 4 mm。全部是平板，模型只包含外壳。</p>
<nav><a href="K65.html">交互拆解 ↗</a><a href="K65_DXF.step">原轮廓装配 ↗</a><a href="K65_fit.step">试配装配 ↗</a><a href="K65_exploded.step">爆炸 STEP ↗</a><a href="BOM.csv">零件表 ↗</a></nav>
<img src="View_0.png" alt="原轮廓装配"><p class="caption">图中装配使用原始轮廓。尺寸取自原文件。倾角及侧板叠放顺序根据孔、槽和轮廓推定。</p>
<h2>两份图如何合并</h2>
<p>8-30.dxf 中，上框为 368.703 × 144.394，开口包络为 306.400 × 97.650。上框左右各 17 条短槽，前缘另有 3 条槽。底板保留 14 个不规则圆形开口及中央窗口。X 撑保留 10 条中槽。底板与 X 撑依靠 10 处同心孔定位，中央盖片的两个连接孔也与其中两孔同心。孔径按图分别保留。</p>
<p>原图左区的 4 mm 透明亚克力材料标注按本次要求改为铝合金。四根长梁直接使用 8-30-1铝.dxf，弧面梁在装配时旋转 180°。同形长梁不重复装。原图中的全部分体钩、第三套开槽端板、六角孔端板、双钩侧板和多出的一根同形长梁，均留在原排版中。</p>
<p><a href="Original_layout.step">总图原排版 28 件</a>　·　<a href="Al_layout.step">铝件原排版 4 件</a>　·　<a href="Source/8-30.dxf">原始总图</a>　·　<a href="Source/8-30-1铝.dxf">原始铝件图</a></p>
<img src="View_2.png" alt="分件爆炸图">
<h2>装配关系与未确定项</h2>
<p>底板、X 撑和盖片水平叠放，三层下表面分别为 0、8、12 mm。倾斜的上部按斜槽推算为 6.08°。从中心向外，每端依次放置 08 六角孔端板、09 开槽端板、10 斜槽侧板、11 整条双钩侧板、14 外翼板。原编号 12、13 的分体钩不参与装配。左右外翼板分别向内移 4 mm，贴合双钩侧板。两端的层序是试装假设。爆炸位移用来识别零件，不代表插入路径。</p>
<aside><p><b>原轮廓装配</b>保留所有源轮廓。按这套摆法，X 撑和左右斜槽侧板每侧相交约 488 mm³，中央盖片与后格栅梁相交约 32.3 mm³。还有端槽局部重叠。结果取决于装配假设，不能由此判定原图画错。<a href="Contacts.csv">查看全部干涉记录</a></p>
<p><b>试配装配</b>在副本上调整 7 种、11 件板件，18 个实体的 153 对静态干涉已检查。零件均为单一有效实体。尚未确认外翼方孔与 X 撑舌端的连接、两端层距与钩件锁紧方式。现有层序下，X 撑端头距外翼板内侧面约 0.05 mm，未插入方孔。试配仅用于核对，不可据此直接下料。</p></aside>
<h2>轮廓变化</h2><p>下方用橙色标出试配版去掉的材料，细微改动可放大查看。尺寸为原图单件外接宽 × 高 × 板厚，图形分别缩放。左右件展示左侧一件。<a href="Fit_changes.csv">查看各件减料面积</a></p>'''
html+=''.join(rows)+'''<details><summary>文件与复现方法</summary><p>总图用原图模型空间实体顺序及句柄定位。对三次样条按原控制点分段生成贝塞尔曲线，跳过零长度段。图框和文字不建模。模型单位为 mm，GLB 按米换算。使用 Python 3.9、CadQuery 2.5.2、ezdxf 1.4.2 和 NumPy 2.0.2。在副本中依次运行 model.py、assembly.py、deliver.py 和 compare.py 可生成原排版、核对表、装配、预览及本页。fit.py 单列试配调整。静态渲染为本版快照。</p></details></html>'''
(ROOT/'Guide.html').write_text(html,encoding='utf8')
