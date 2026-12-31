from pathlib import Path
import cadquery as cq,ezdxf,collections
def read(f):return cq.importers.importDXF(str(f),tol=1e-5).vals()
for f in sorted(Path('Order').glob('*.dxf')):
 g=Path('Cut_005')/(f.stem+'_OFFSET005.dxf')
 a,b=read(f),read(g)
 def circles(t):return {(round(e.dxf.center.x,5),round(e.dxf.center.y,5)):e.dxf.radius*2 for e in ezdxf.readfile(t).modelspace().query('CIRCLE')}
 c,h=circles(f),circles(g)
 assert c.keys()==h.keys() and all(abs(c[k]-h[k]-.1)<1.e-6 for k in c)
 print(g,collections.Counter(round(v,3) for v in h.values()))
 for orig in a:
  cut=min(b,key=lambda x:(x.Center()-orig.Center()).Length)
  distances=[]
  for old in orig.Wires():
   if len(old.Edges())==1:continue
   fresh=min(cut.Wires(),key=lambda w:(w.BoundingBox().center-old.BoundingBox().center).Length+abs(w.Length()-old.Length()))
   for e in fresh.Edges():
    for pt in e.positions([0,.25,.5,.75,1]):
     distances.append(cq.Vertex.makeVertex(*pt.toTuple()).distance(old))
  print(len(distances),min(distances),max(distances))
  assert min(distances)>.049 and max(distances)<.051
