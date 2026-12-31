"""K65 Palm P1. Millimetres, keyboard origin retained. Four cut profiles, no bends.
Run with CadQuery 2.5.2, numpy, ezdxf. Fasteners outside of plate model.
"""
from pathlib import Path
import math,csv,struct,json,base64
import numpy as np
import cadquery as cq
import ezdxf
root=Path(__file__).resolve().parent
(root/'DXF').mkdir(exist_ok=True)
deg=8.6
c=math.cos(math.radians(deg));s=math.sin(math.radians(deg))
Y,Z=-142.5,25.15
py,pz=-18.8358271962,23.0565568952
pin=5.0
rad=2.83
lift=4.0
slide=14
# Local coords (forward edge -52, back edge +52), t measured from the contact face
def yz(u,t):return (Y+c*u-s*t,Z+s*u+c*t)
def deck(q,t):return q.translate((0,0,t)).rotate((0,0,0),(1,0,0),deg).translate((0,Y,Z))
def along(q,x):return q.rotate((0,0,0),(1,1,1),120).translate((x,0,0))
def wp():return cq.Workplane('XY')
def circle(x,y,d):return wp().center(x,y).circle(d/2).val()
def slot(x,y,l,w,a=0):return wp().center(x,y).slot2D(l,w,a).val()
def box(x,y,w,h,r=0):
    v=wp().center(x,y).rect(w,h).val()
    return v if not r else v.fillet2D(r,v.Vertices())
def poly(points):return wp().polyline(points).close().val()
def trace(start,segments):
    q=wp().moveTo(*start)
    for it in segments:
        if len(it)==2:q=q.lineTo(*it)
        elif len(it)==4:q=q.threePointArc(it[:2],it[2:])
        else:q=q.bezier([it[:2],it[2:4],it[4:]],includeCurrent=True)
    return q.close().val()
def sym(half):
    # top middle to bottom middle, right hand half
    def reflect(row):return tuple(j*(-1 if k%2==0 else 1) for k,j in enumerate(row))
    rev=[]
    for i in range(len(half)-1,0,-1):
        a,b=half[i],half[i-1]
        r=(() if len(a)==2 else a[:2] if len(a)==4 else a[2:4]+a[:2])+b[-2:]
        rev.append(reflect(r))
    return trace(half[0],half[1:]+rev)
def plate(name,title,t,w,h,qty=1):
    face=cq.Face.makeFromWires(w,h)
    solid=cq.Solid.extrudeLinear(w,h,(0,0,t))
    assert face.isValid() and solid.isValid() and len(face.innerWires())==len(h) and len(solid.Solids())==1,name
    assert abs(face.Area()*t-solid.Volume())<.005,name
    fn=f'{name}_{"PMMA" if t==8 else "AL"}_{t}mm_x{qty}.dxf'
    if __name__ != "__main__":
        b=solid.BoundingBox()
        catalog.append([name,title,"PMMA" if t==8 else "AL",t,qty,round(b.xlen,3),round(b.ylen,3),len(h)])
        return solid
    cq.exporters.export(wp().newObject([face]),str(root/'DXF'/fn),exportType='DXF')
    doc=ezdxf.readfile(root/'DXF'/fn)
    assert doc.units==4 and not doc.audit().errors
    reread=cq.importers.importDXF(str(root/'DXF'/fn),tol=1e-5)
    assert len(reread.vals())==1 and reread.val().isValid() and abs(reread.val().Area()-face.Area())<.001,fn
    b=solid.BoundingBox()
    row=[name,title,'PMMA' if t==8 else 'AL',t,qty,round(b.xlen,3),round(b.ylen,3),len(h)]
    print(*row,flush=True);catalog.append(row)
    return solid
catalog=[]
# A shallow, symmetric scallop leaves two uninterrupted contact areas.
outline=sym([(0,50),(49,50,73,52,119,52),(145,52,151,51,162,47),
  (171,44,177.5,40,177.5,31),(177.5,-28),(177.5,-43,158,-52,118,-52),
  (61,-52,46,-39,0,-39)])
fix=[circle(i*158,j*33,3.5) for i in (-1,1) for j in (-1,1)]
vents=[slot(i*162,j*(9+4.4*k),11-k*.72,2.1) for i in (-1,1) for j in (-1,1) for k in range(5)]
nut=[box(i*168.4,0,4.2,7.15,.65) for i in (-1,1)]
a=plate('A_Palm','双弧托面',8,outline,fix+vents+nut)
# Opposed shoulders and four lateral tongues. The central open T captures a nut.
upper=[(0,15),(35,15,101,43,143,43),(157,43,166,40,172,36),(175,34,178,33,178,30),
  (178,28),(181.85,28),(181.85,16),(178,16),
  (178,1.75),(169.9,1.75),(169.9,3.36),(166.9,3.36),(166.9,1.75),(159.8,1.75)]
def mirrorZ(r):return tuple(v if k%2==0 else -v for k,v in enumerate(r))
lower=[]
for ix in range(len(upper)-1,0,-1):
    aa,bb=upper[ix],upper[ix-1]
    lower.append(mirrorZ((aa[2:4]+aa[:2] if len(aa)==6 else ())+bb[-2:]))
brace=sym(upper+[(159.8,-1.75)]+lower)
# Silver X visible beneath the face. Two triangular apertures and six round lightening holes.
def wedge(i):
    return trace((44*i,0),[(44*i,5,106*i,15,124*i,15),(136*i,15,136*i,-15,124*i,-15),(106*i,-15,44*i,-5,44*i,0)])
cuts=fix+vents+[wedge(i) for i in [-1,1]]
cuts+=[circle(i*x,u,d) for i in (-1,1) for x,u,d in [(145,0,15),(136,28,12),(136,-28,12)]]
cuts+=[slot(j*4,0,19-abs(j)*1.25,2.1,90) for j in range(-5,6)]
b=plate('B_X','镂空铝底撑',4,brace,cuts)
# Planar hook and two feet are one piece. Feed over the side boss, then drop by 4.
lo=pz-lift
top=27.58
nose=py+10.2
rail=trace((-183,0),[(-167,0),(-162,0,-163,3.6,-157,3.6),(-128,3.6),
 (-121,3.6,-123,0,-117,0),(-101,0),(-95,0,-98,7,-90,8.5),
 (-68,12,-46,12.4,nose-4,12.4),
 (nose-1,12.4,nose,13.3,nose,15.2),(nose,lo-rad-.65),(nose-.65,lo-rad),
 (py,lo-rad),(py-rad*.70710678,lo-rad*.70710678,py-rad,lo),
 (py-rad,pz),(py,pz+rad,py+rad,pz),(py+rad,lo+rad+.6),(py+rad+.6,lo+rad),
 (nose-.65,lo+rad),(nose,lo+rad+.65),(nose,24.5),
 (nose,26.6,nose-1,top,nose-4,top),(-21,top),
 (-39,top,-60,22.4,-79,22.4),(-88,22.4,-91,26.8,-102,26.8),
 yz(-40,-4.45),(-187,12.45),(-191.5,11.8,-192,8.7,-191,6),
 (-189.2,1.9,-187.8,0,-183,0)])
windows=[poly([yz(u+du,-10+dt) for du,dt in [(-6.2,-2.16),(6.2,-2.16),(6.2,2.16),(-6.2,2.16)]]) for u in (-22,22)]
windows+=[circle(*yz(0,-10),3.4)]
windows+=[slot(-51,z,L,1.65,4.5) for z,L in [(15.65,23),(18.72,31),(21.79,22)]]
d=plate('C_Hook','落锁式挂钩侧脚',4,rail,windows,2)
e=plate('D_Boss','侧挂轴套',4,circle(0,0,pin),[circle(0,0,2.7)],2)
parts=[('A_Palm',deck(a,-8),8,(0,0,51)),('B_X',deck(b,-12),4,(0,0,9))]
for i,k in [(-1,'L'),(1,'R')]:
    parts.append(('C_Hook_'+k,along(d,178 if i==1 else -182),4,(i*45,0,-14)))
for i,k in [(-1,'L'),(1,'R')]:
    parts.append(('D_Boss_'+k,along(e,177.25 if i==1 else -181.25).translate((0,py,pz)),4,(i*20,13,0)))
def common(p,q):
    b1,b2=p.BoundingBox(),q.BoundingBox()
    if any(getattr(b1,k+'max')<=getattr(b2,k+'min')+1.e-6 or getattr(b2,k+'max')<=getattr(b1,k+'min')+1.e-6 for k in 'xyz'):return 0.
    return p.intersect(q).Volume()
def save(items,filename):
    assembly=cq.Assembly(name=filename)
    for name,q,t,_ in items:
        assembly.add(q,name=name,color=cq.Color(.83,.015,.07,.63) if t==8 else cq.Color(.69,.72,.76))
    path=root/(filename+'.step')
    assembly.save(str(path))
    v=cq.importers.importStep(str(path)).val()
    print(filename,len(v.Solids()),v.isValid(),flush=True)
    assert len(v.Solids())==len(items) and v.isValid()
def keyboard():
    ref=cq.importers.importStep(str(root/'R4_reference.step')).val().Solids()
    assert len(ref)==18
    return [('R4_%02d'%j,k,8 if j in [0,2,17] else 4,(0,0,0)) for j,k in enumerate(ref)]
if __name__=='__main__':
    for j,(name,p,_,_) in enumerate(parts):
        for other,q,_,_ in parts[:j]:
            assert common(p,q)<1e-6,(name,other,common(p,q))
    for j,k in enumerate(keyboard()):
        print(j,round(k[1].BoundingBox().xmin,3),round(k[1].BoundingBox().zmin,3),flush=True)
        for name,p,_,_ in parts:
            assert common(k[1],p)<1.e-6,(name,j,common(k[1],p))
    print(yz(52,0),yz(-52,0))
    with open(root/'BOM.csv','w',encoding='utf-8-sig') as file:
        csv.writer(file).writerows([['图号','名称','材质','厚度 mm','数量','平面宽 mm','平面高 mm','内轮廓数']]+catalog)
    save(parts,'Palm')
    save([(n,q.translate(off),t,off) for n,q,t,off in parts],'Palm_exploded')
    save(keyboard()+parts,'K65_with_Palm')
