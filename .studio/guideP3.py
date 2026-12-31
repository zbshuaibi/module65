from pathlib import Path
p=Path('K65_Palm_P3/publish.py')
s=Path('K65_Palm_P2/publish.py').read_text().replace('P2　·','P3　·')
s=s.replace("css='''", """# Actual centre cropped out of the bridge, plus one uncut locking foot.
joint=b.intersect(cq.Solid.makeBox(74,96,8,(-40,-48,-2)))
testset=cq.Compound.makeCompound([bottom(joint),bottom(joint).translate((70,0,0)),bottom(f0).translate((180,53,0))])
testfile=root/'Test_joint_AL4.dxf'
cq.exporters.export(wp().newObject([testset]),str(testfile),exportType='DXF')
samples=cq.importers.importDXF(str(testfile),tol=1e-5)
assert len(samples.vals())==3 and all(j.isValid() for j in samples.vals())
assert abs(sum(j.Area() for j in samples.vals())-testset.Area())<1e-4
css='''""")
s=s.replace('for obj in (a,left):',"""for bridge,colour in [(b,'#bcc2c5'),(mate,'#555f68')]:
    plan+=f'<path fill="{colour}" fill-rule="evenodd" d="{contour(bottom(bridge))}"/>'
for obj in (a,left):""").replace('圆孔由背缘向中间延伸。','靠键盘的边缘每侧有 11 道斜槽和 3 个圆孔。')
s=s.replace('双翼挂钩手托','双钩手托').replace('左右挂钩和轴套沿用上一版。两片透红托面之间露出银色铝桥，中央两圈弧槽直接从桥面切出。手托前后各有一条横梁，两侧支脚落桌。首次安装需固定两个轴套，之后拆装无需工具。','外侧挂钩连接键盘，中央两只回钩连接手托本身。两片半桥由同一份图切出，任选一片在板面内旋转 180°。银色、烟灰色表示铝件的两种表面处理，也可以统一用原色铝。')
s=s[:s.index('<h2>44')]+'''<h2>双钩怎样扣住</h2><p>先沿板厚方向错开两片，平面对准后再落入。图中银色和深灰色各自都连到外侧脚。钩肩相对的直边留 0.40 mm 间隙，弧线处放宽。仅看两片半桥，沿宽度方向拉开约 0.4 mm 时钩肩相抵。双钩本身允许上下分离，因此需要下方 E 支脚的两处榫头和两颗螺钉维持两片共面。</p><img src="Joint.png" alt="回钩咬合位置"><p>建议先用 <a href="Test_joint_AL4.dxf">中央咬合试片 DXF ↗</a> 试切。内含两块截短半桥和一块完整支脚，用成品相同批次的 4 mm 铝板，按成品工艺割缝补偿、去毛刺并处理表面。测试能否垂直嵌入、两颗螺钉顺利穿过、装配后有无翘曲和松动。试片不能代替整机承重测试。支脚可转用于正式件，勿重复计数。</p><img src="Bridge.png" alt="两件同形铝桥"><h2>掠翼托面</h2><p>每片靠键盘一侧的斜槽逐渐收短为圆孔，28 个后缘开孔全部避开下方铝桥。两片亚克力的内弧环抱中央咬合处，左右各保留 96 × 48 mm 的连续承托区域。中央铝面比托面低 8 mm。空载时支脚离桌 0.25 mm，需实测板材平直度和桌面高度。</p><img src="Plan.png" alt="掌根位置和孔阵">'''+s[s.index('<h2>与键盘组合'):]
s=s[:s.index('<li>先将 E')]+'''<li>按上图装合两片 B 半桥。E 支脚高端朝键盘，由下向上将双榫插入两片半桥各自的方槽。两处 T 形槽各放一枚 M3 薄螺母，从上面各穿一颗 M3×12 低头螺钉锁紧。螺母厚度不超过 2.8 mm、对角不超过 6.6 mm，试配检查螺钉伸出量及桌面间隙。</li>'''+s[s.index('<li>A 图'):]
s=s.replace('圆孔排朝键盘','斜槽排朝键盘').replace('8 个板件','9 个板件').replace('圆形小件可由打孔或管料定长切片完成','轴套按 4 mm 铝板外切、中心打孔设计').replace('首次装配','首次装配与上机').replace('名义模型已核查','名义模型已核查中央双钩的相对平拉限位、')
p.write_text(s)
