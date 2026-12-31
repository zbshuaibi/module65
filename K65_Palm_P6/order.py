import cadquery as cq,ezdxf
from pathlib import Path
p=Path('P6_Order')
def read(n):return cq.importers.importDXF(str(n),tol=1e-5).vals()
a,b,c,d,e=[read(next(Path('DXF').glob(i+'_*')))[0] for i in 'ABCDE']
def save(name,faces):
 f=p/name
 cq.exporters.export(cq.Workplane().newObject(faces),str(f),exportType='DXF')
 doc=ezdxf.readfile(f)
 assert doc.units==4 and not doc.audit().errors
 again=read(f)
 assert len(again)==len(faces)
 for q in faces:
  x=min(again,key=lambda z:(z.Center()-q.Center()).Length)
  assert x.isValid() and abs(x.Area()-q.Area())<.001 and (x.Center()-q.Center()).Length<.001 and len(q.innerWires())==len(x.innerWires())
 print(name,len(again),[len(x.innerWires()) for x in again])
save('P6_PMMA_RED_8mm_2pcs.dxf',[a.mirror('YZ'),a])
def put(q,x,y):
 bb=q.BoundingBox()
 return q.translate((x-bb.xmin,y-bb.ymin,0))
save('P6_AL_4mm_6pcs.dxf',[put(b,0,0),put(c,0,100),put(c,0,140),put(e,205,100),put(d,210,145),put(d,233,145)])
