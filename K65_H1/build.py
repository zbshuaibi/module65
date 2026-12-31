from pathlib import Path
import cadquery as cq,numpy as np,json,struct,base64,math
R=Path('../K65_R4')
exec(Path('../K65_P14_11/mesh.py').read_text().split('from palm import *')[1].split("if __name__")[0].replace('name=="Bridge"','"gold" in name'))
A=math.degrees(math.atan2(3.3838,31.7717))
items=[]
def pin(x,z,r,d,h):
 return cq.Solid.makeCylinder(r,h,(x,d,z),(0,1,0))
def tube(x,r,h):return cq.Solid.makeCylinder(r,h,(x,0,22),(1,0,0))
for i,(y,k) in enumerate([(42.632,-1),(-54.975,1)]):
 for j in [1,-1]:
  def add(n,q):
   if j<0:q=q.mirror('YZ')
   if k<0:q=q.mirror('XZ')
   q=q.translate((0,y,3)).rotate((0,0,0),(1,0,0),A)
   items.append(('16_'+n+str(i)+str(j),q,4,[0,k*10,32]))
  def eye(x):return pin(x,22,2.5,4,4).cut(pin(x,22,1.1,3,6))
  add('gold',tube(72.5,3.25,16).translate((0,6,0)))
  add('metal',cq.Compound.makeCompound([eye(68.5),eye(100),tube(70.9,1.6,1.6).translate((0,6,0)),tube(88.5,1.5,9.1).translate((0,6,0))]))
  arm=cq.Workplane('XZ',origin=(0,12.5,0)).polyline([(97,19.5),(103,19.5),(103,25),(112,25),(112,31),(97,31)]).close().extrude(4).val()
  for x,z in [(100,22),(100,28),(109,28)]:arm=arm.cut(pin(x,z,1.1,8,5))
  add('arm',arm)
  add('goldwheel',pin(109,28,4,4,4).cut(pin(109,28,1.1,3,6)))
  add('pins',cq.Compound.makeCompound([pin(x,z,1,d,13-d) for x,z,d in [(68.5,22,-4),(100,28,-4),(100,22,3),(109,28,3)]]))
Path('modules.bin').write_bytes(glb(items))
print('modules',flush=True)
shell=cq.importers.importStep(str(R/'K65_DXF.step')).val()
print(len(shell.Solids()),flush=True)
for n,q,*_ in items:
 if 'pins' not in n:
  for b in shell.Solids():
   if all(getattr(q.BoundingBox(),a+'max')>getattr(b.BoundingBox(),a+'min') and getattr(b.BoundingBox(),a+'max')>getattr(q.BoundingBox(),a+'min') for a in 'xyz'):
    v=q.intersect(b).Volume()
    if v>1e-5:print(n,v,flush=True)
cq.exporters.export(cq.Compound.makeCompound([shell]+[t[1] for t in items]),'H1.step')
