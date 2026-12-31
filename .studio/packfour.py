from pathlib import Path
import zipfile, shutil, csv,re
d=Path('K65_Palm_P4_Cut')
src=Path('K65_Palm_P3_Cut')
rows=list(csv.reader((src/'五金采购清单.csv').open(encoding='utf-8-sig')))
rows[1][2:]=[2,'侧挂钩与半桥各 1 颗。建议头径 ≤5.8，头高 ≤1.7，平底非沉头']
rows.insert(1,['低头内六角螺丝','M3×14，螺距 0.5',8,'托面。平底头径 ≤5.8，高 ≤1.7。与 0.5 厚平垫一起沉入 Ø8 平底孔'])
with (d/'五金采购清单.csv').open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
s=(src/'装配顺序.txt').read_text(encoding='utf-8-sig').replace('P3','P4').replace('原 3D 预览没有画出螺丝和螺母。','预览中只画出托面 8 组简化紧固件，未含侧钩、中央支脚及键盘侧挂轴的螺丝螺母。')
s=s[:s.index('2  用')] + """2  确认两片亚克力内侧弧口相对，平底沉孔均朝上。前后以 Mounting.png 为准。托面用 M3×14，从上向下依次穿厚 0.5 平垫、沉孔底下的 5.4 亚克力和 4 铝桥，底面装 2.4 厚 M3 六角螺母。螺杆末端名义露出 1.7。头高 1.7 加垫圈 0.5 时，螺丝头低于表面 0.4。所有螺母带上后再对角均匀拧至贴合，避免压裂亚克力。实测螺丝和板厚后复核。
""" + s[s.index('3  每侧'):]
(d/'装配顺序.txt').write_text(s,encoding='utf-8-sig')
s=(src/'下料说明.txt').read_text(encoding='utf-8-sig').replace('P3','P4')
s=s[:s.index('8 mm 透红')] + """8 mm 透红亚克力左右各一。DXF 只有切穿几何，每片 42 个 Ø8 通孔，按 7、9、10、9、7 排列，中排最外孔兼作装配窗口。另有 4 个 Ø3.5 固定通孔。横、竖节距为 13.2，最小孔间留料 5.2，最小外边留料 5.1，内弧处留料 6.6。以上为未倒圆的名义净尺寸，按实测板厚、切缝和背面边缘复核。
重要工序    仅在这 8 个 Ø3.5 孔上从正面同心锪 Ø8 深 2.6 的平底沉孔，上下不可反，严禁切穿或锥形扩孔。见 Mounting.png 与 P4_PMMA_Finished_Z8.step。后者是加工完成状态，两片下表面 Z=0，正面 Z=8，与 DXF 共用 XY 坐标。CSV 是原排版坐标，重新排料后需随零件一起变换。只加工同一套板。若采用钻孔，原 DXF 中相应孔不再重复激光切割。
先用同料边角料试一颗螺钉和平垫，核实孔底厚度和螺钉头余量。去毛刺、轻修每个接触孔口并抛光外缘，避免过度磨薄。孔下局部被铝桥遮挡，不能把这些孔当作整机贯穿孔。掌根会碰到孔阵，需要试握验证。

""" + s[s.index('P4_AL_4mm_7pcs.dxf'):]
s=s.replace('4 mm 铝合金，从','P3 铝件若已制作且实测匹配可直接复用。4 mm 铝合金，从').replace('本图保留','轴套单边壁厚仅 1.15，建议由同材棒料先钻孔再切片，改用棒料时去除 DXF 内这两个小件。\n本图保留')
(d/'下料说明.txt').write_text(s,encoding='utf-8-sig')
model=Path('K65_Palm_P4')
for p in [d,model]:
 file=p.with_suffix('.zip')
 with zipfile.ZipFile(file,'w',zipfile.ZIP_DEFLATED) as z:
  for f in sorted(p.rglob('*')):
   if f.is_file() and f.suffix in ('.step','.html','.py','.template','.glb','.csv','.png','.dxf','.txt'):z.write(f)
 with zipfile.ZipFile(file) as z:
  assert not z.testzip()
  print(file,len(z.namelist()),'files verified',file.stat().st_size)
for f in model.glob('*.html'):
 for url in re.findall('(?:src|href)="([^"]+)"',f.read_text()):assert (model/url).is_file(),url
