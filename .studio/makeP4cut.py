from pathlib import Path
import ezdxf, cadquery as cq, zipfile, math
from ezdxf import bbox
from ezdxf.upright import upright_all
from ezdxf.math import Matrix44
src=Path('K65_Palm_P4/DXF')
dest=Path('K65_Palm_P4_Cut')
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
  if k=='A':
   for e in shapes:
    if e.dxftype()=='CIRCLE' and abs(e.dxf.radius-1.75)<.0001:
     v=e.dxf.center
     pts.append(('L' if op=='flip' else 'R',v.x+x-lo.x,v.y+y-lo.y))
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
pts=[]
p=sheet('P4_PMMA_RED_8mm_2pcs.dxf',[('A',8,8,'flip'),('A',180,8,None)])
a=sheet('P4_AL_4mm_7pcs.dxf',[('B',8,8,None),('B',8,100,'turn'),('C',8,192,None),('C',8,228,None),('E',8,264,None),('D',94,264,None),('D',108,264,None)])

from palm import a as right,left
import csv,shutil
assert len(pts)==8
cs=[(e.dxf.center.x,e.dxf.center.y,e.dxf.radius*2) for e in ezdxf.readfile(p).modelspace().query('CIRCLE')]
assert len([q for q in cs if abs(q[-1]-8)<.001])==84
assert len([q for q in cs if abs(q[-1]-3.5)<.001])==8
assert all(any(abs(q[0]-x)<.001 and abs(q[1]-y)<.001 and abs(q[2]-3.5)<.001 for q in cs) for _,x,y in pts)
with (dest/'P4_Counterbores_mm.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['托面','X（原排版）','Y（原排版）','通孔','正面平底沉孔直径','自正面深度','板厚','单位'])
 for side,x,y in sorted(pts):w.writerow([side,round(x,4),round(y,4),3.5,8,2.6,8,'mm'])
print(pts,flush=True)
job=cq.Assembly(name='P4_8MM_FINAL')
for side,x0,part in [('L',8,left),('R',180,right)]:
 box=part.BoundingBox()
 piece=part.translate((x0-box.xmin,8-box.ymin,0))
 for f in [min(piece.Faces(),key=lambda f:f.Center().z),max(piece.Faces(),key=lambda f:f.Center().z)]:
  for ss,x,y in pts:
   if ss==side:
    expected=4 if f.Center().z>4 else 1.75
    assert any(math.hypot(h.Center().x-x,h.Center().y-y)<.0001 and abs(h.Length()-math.tau*expected)<.001 for h in f.innerWires())
 job.add(piece,name='Pad_'+side,color=cq.Color(.82,.02,.09,.59))
out=dest/'P4_PMMA_Finished_Z8.step'
job.save(str(out))
solids=cq.importers.importStep(str(out)).val().Solids()
assert len(solids)==2 and all(u.isValid() and abs(u.Volume()-right.Volume())<.001 for u in solids)
for k in 'BCDE':
 prev=next(Path('K65_Palm_P3/DXF').glob(k+'*.dxf'))
 before=read(prev)[0];after=faces[k][0]
 assert abs(before.Area()-after.Area())<1e-5 and len(before.Edges())==len(after.Edges())
 for edge in before.Edges():
  assert min((edge.Center()-e.Center()).Length+abs(edge.Length()-e.Length()) for e in after.Edges())<.0001
print('4 metal profiles same as P3. Flat solids, DXF and all eight spotfaces validated.')
