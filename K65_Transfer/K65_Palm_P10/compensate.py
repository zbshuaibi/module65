from pathlib import Path
import cadquery as cq,ezdxf,math,collections
p=Path('Cut_005')
def read(f):return cq.importers.importDXF(str(f),tol=1e-5).vals()
def offset(w,dist):
 if len(w.Edges())==1 and w.Edges()[0].geomType()=='CIRCLE':
  e=w.Edges()[0]
  return cq.Workplane('XY').center(*e.arcCenter().toTuple()[:2]).circle(e.radius()+dist).val()
 v,=w.offset2D(dist,kind='arc')
 assert v.isValid() and v.IsClosed()
 return v
for f in sorted(Path('Order').glob('*.dxf')):
 faces=read(f); new=[]
 for q in faces:
  out=offset(q.outerWire(),.05)
  ins=[offset(w,-.05) for w in q.innerWires()]
  F=cq.Face.makeFromWires(out,ins)
  assert F.isValid() and F.Area()>q.Area()
  new.append(F)
 g=p/(f.stem+'_OFFSET005.dxf')
 cq.exporters.export(cq.Workplane().newObject(new),str(g),exportType='DXF')
 doc=ezdxf.readfile(g)
 print(g,doc.units,collections.Counter(e.dxftype() for e in doc.modelspace()))
 assert doc.units==4 and not doc.audit().errors
 again=read(g)
 assert len(again)==len(faces)
 for o,n in zip(faces,new):
  a=min(again,key=lambda x:(x.Center()-n.Center()).Length)
  print('read',a.isValid(),len(a.innerWires()),a.Area()-n.Area(),a.BoundingBox().xlen-o.BoundingBox().xlen)
  assert a.isValid() and len(a.innerWires())==len(o.innerWires()) and abs(a.Area()-n.Area())<.01
