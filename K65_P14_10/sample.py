import cadquery as cq
import ezdxf
from pathlib import Path
Path('TestOnly').mkdir(exist_ok=True)
for k,angle,x,y,w,h in [('02',0,162,0,44,40),('06',-8.6,0,-10,54,22)]:
 q=cq.importers.importDXF(str(next(Path('DXF').glob(k+'*'))),tol=1e-5).extrude(4)
 if angle:q=q.translate((142.5,-25.15,0)).rotate((0,0,0),(0,0,1),angle)
 q=q.intersect(cq.Workplane('XY').center(x,y).rect(w,h).extrude(4)).translate((-x,-y,0))
 assert len(q.solids().vals())==1
 f=q.faces('<Z'); path='TestOnly/Test_'+k+'_AL4_x1.dxf'
 cq.exporters.export(f,path)
 r=cq.importers.importDXF(path,tol=1e-5)
 print(k,len(r.vals()),r.val().Area(),f.val().Area())
 assert abs(r.val().Area()-f.val().Area())<.01 and len(r.vals())==1 and not ezdxf.readfile(path).audit().errors
