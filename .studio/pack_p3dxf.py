from pathlib import Path
import ezdxf, cadquery as cq, zipfile, math
from ezdxf import bbox
from ezdxf.upright import upright_all
from ezdxf.math import Matrix44
src=Path('K65_Palm_P3/DXF')
dest=Path('K65_Palm_P3_Cut')
dest.mkdir(exist_ok=True)
files={p.name[0]:p for p in src.glob("*.dxf")}
def read(f):
 d=ezdxf.readfile(f)
 assert d.units==4 and not d.audit().errors
 faces=cq.importers.importDXF(str(f),tol=1.e-5).vals()
 assert all(p.isValid() and p.geomType()=='PLANE' for p in faces)
 return faces
faces={k:read(v) for k,v in files.items()}
assert all(len(items)==1 for items in faces.values())
def sheet(name,layout):
 d=ezdxf.new("R2013",units=4)
 d.header['$MEASUREMENT']=1
 m=d.modelspace()
 compare=[]
 for k,x,y,op in layout:
  q=ezdxf.readfile(files[k])
  shapes=[e.copy() for e in q.modelspace()]
  if op:
   mat=Matrix44.scale(-1,1,1) if op=='flip' else Matrix44.z_rotate(math.pi)
   for e in shapes:e.transform(mat)
   upright_all(shapes)
  lo=bbox.extents(shapes).extmin
  for e in shapes:
   e.translate(x-lo.x,y-lo.y,0)
   m.add_entity(e)
  compare.append((k,x,y))
 bounds=bbox.extents(m)
 d.header['$EXTMIN']=bounds.extmin
 d.header['$EXTMAX']=bounds.extmax
 d.set_modelspace_vport(bounds.size.y*1.2,center=bounds.center.xy)
 out=dest/name
 d.saveas(out)
 items=read(out)
 print(name,len(items),bounds,flush=True)
 assert len(items)==len(layout)
 for k,x,y in compare:
  ref=faces[k][0]
  found=[f for f in items if abs(f.BoundingBox().xmin-x)<.002 and abs(f.BoundingBox().ymin-y)<.002]
  assert len(found)==1,(k,x,y)
  f=found[0]
  print(k,len(f.innerWires()),round(f.Area(),4),flush=True)
  assert abs(f.Area()-ref.Area())<.001 and len(f.innerWires())==len(ref.innerWires())
  assert abs(f.BoundingBox().xlen-ref.BoundingBox().xlen)<.002 and abs(f.BoundingBox().ylen-ref.BoundingBox().ylen)<.002
 return out
p=sheet('P3_PMMA_RED_8mm_2pcs.dxf',[('A',8,8,'flip'),('A',180,8,None)])
a=sheet('P3_AL_4mm_7pcs.dxf',[('B',8,8,None),('B',8,100,'turn'),('C',8,192,None),('C',8,228,None),('E',8,264,None),('D',94,264,None),('D',108,264,None)])
note=dest/'下料说明.txt'
note.write_text("""K65 P3 双钩手托  |  一套
两张 DXF 均按毫米 1:1 制图，每张各加工一次，数量已排足。无板材边界和标注线。加工方可按设备重新排料，保留原尺寸和左右方向。

P3_PMMA_RED_8mm_2pcs.dxf
8 mm 透红亚克力，左、右托面各 1 件，已镜像。切割后清除毛刺，掌根接触外缘磨圆抛光。先用余料确认手感，图中为直切轮廓。

P3_AL_4mm_7pcs.dxf
4 mm 铝合金，从图纸下方向上依次为
B 回钩半桥 2 件，图中下片为右半桥，上片为左半桥。可选右银色、左烟灰色。
C 侧挂钩 2 件，左右各 1。
E 双榫支脚 1 件，D 轴套 2 件。轴套外径 5 mm，内径 2.7 mm。请先确认小件夹持以及加工精度，必要时先钻孔再切外圆。

本图保留原始样条曲线、圆弧、直线和圆，需确认 CAM 导入后轮廓闭合。按成品尺寸绘制，未做割缝或表面处理补偿。内孔先加工。实测板厚后核对榫槽，4 mm 铝板配合槽宽 4.32 mm，双钩肩部间隙 0.40 mm，侧钩与轴套单边余量 0.33 mm。
此为首版样件，尚未实物验证，建议先试切中央接头与单侧挂钩。试切图另附，不计入本套数量。若复用试切所得的完整支脚、侧挂钩或轴套，请在正式下料时相应扣除。螺钉、螺母另配。
""",encoding='utf-8-sig')
with zipfile.ZipFile('K65_Palm_P3_Cut.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in [p,a,note]:z.write(f,f.name)
with zipfile.ZipFile('K65_Palm_P3_Cut.zip') as z:
 assert z.testzip() is None
 print(z.namelist())
