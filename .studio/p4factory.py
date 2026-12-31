from pathlib import Path
src=Path('.studio/pack_p3dxf.py').read_text()
s=src.split('note=dest')[0].replace('P3','P4')
s=s.replace("  for e in shapes:\n   e.translate", """  if k=='A':
   for e in shapes:
    if e.dxftype()=='CIRCLE' and abs(e.dxf.radius-1.75)<.0001:
     v=e.dxf.center
     pts.append(('L' if op=='flip' else 'R',v.x+x-lo.x,v.y+y-lo.y))
  for e in shapes:
   e.translate""")
s=s.replace("p=sheet(", "pts=[]\np=sheet(")
s+="""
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
"""
Path('.studio/makeP4cut.py').write_text(s)
