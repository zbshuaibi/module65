"""K65 Palm P9. Millimetres, keyboard origin retained. Five cut profiles, no bends.
Run with CadQuery 2.5.2, numpy, ezdxf. Includes pad fasteners with simplified sockets and unthreaded shanks.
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
pin=6.0
rad=3.3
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
# P9: reflected laser blanks, finish counterbores from the top on each pad.
pad=trace((32,52),[(154,52),(169,52,177.5,43,177.5,30),(177.5,-25),
    (177.5,-44,154,-52,105,-52),(62,-52,36,-47,22,-39),
    (14,-34.43,11,-28,11,-19),(11,31),(11,44,19,52,32,52)])
mounts=[(161,30),(161,-30),(28,30),(28,-26)]
def fix(i):return [circle(i*x,u,3.5) for x,u in mounts]
nut=[circle(168.4,u,8) for u in (-10,10)]
pitch=13.2
def positions():return [(42+pitch*i,pitch*j) for j in range(-2,3) for i in range(9)]
def finish(blank):
    # Top face at local z=8. Leave 5.4 mm of acrylic beneath the flat seat.
    tool=cq.Compound.makeCompound([cq.Solid.makeCylinder(4.,3.,(x,y,5.4)) for x,y in mounts])
    part=blank.cut(tool).Solids()[0]
    assert part.isValid() and abs(blank.Volume()-part.Volume()-4*math.pi*(4**2-1.75**2)*2.6)<1e-4
    return part
def pair(blank):
    right=finish(blank)
    return right,right.mirror('YZ')
def holes(group):return fix(1)+nut+group
crest=[circle(x,y,8) for x,y in positions()]
blank=plate('A_Pad','等距圆孔托面（正面另锪平底孔）',8,pad,holes(crest),2)
a,left=pair(blank)
# One flat base with hook tabs and captive nut slots at both ends.
half=[(0,33),(22,33,27,41,52,41),(157,41),(170,41,178,36,178,29),
(178,28),(181.85,28),(181.85,16),(178,16),*[(x,u+y) for u in (10,-10) for x,y in [(178,1.75),(169.9,1.75),(169.9,2.9),(166.9,2.9),(166.9,1.75),(163,1.75),(163,-1.75),(166.9,-1.75),(166.9,-2.9),(169.9,-2.9),(169.9,-1.75),(178,-1.75)]],
(178,-16),(181.85,-16),(181.85,-28),(178,-28),(178,-29),
(178,-37,160,-43,107,-43),(51,-43,30,-33,0,-33)]
frame=sym(half)
b=plate('B_Base','一体铝底板',4,frame,fix(1)+fix(-1)+[box(0,k,4.32,6.4) for k in (-20,20)]+[circle(0,0,3.5)])
# Middle runner, two tabs and a single captive nut
path=[(-27,-12),(-23,-12),(-23,-8.3),(-17,-8.3),(-17,-12),(-1.75,-12),(-1.75,-16.3),(-3.36,-16.3),(-3.36,-19.3),(-1.75,-19.3),(-1.75,-20.6),(1.75,-20.6),(1.75,-19.3),(3.36,-19.3),(3.36,-16.3),(1.75,-16.3),(1.75,-12),(17,-12),(17,-8.3),(23,-8.3),(23,-12),(27,-12)]
foot=trace(yz(*path[0]),[yz(*pt) for pt in path[1:]]+[(-113,8,-116,0,-122,0),(-161,0),(-166,0,-168,3,*yz(-27,-12))])
keel=plate('E_Support','中央落地支脚',4,foot,[])
# Planar hook and two feet are one piece. Feed over the side boss, then drop by 4.
lo=pz-lift
top=28.82
nose=py+10.2
rail=trace((-183,0),[(-167,0),(-162,0,-163,3.6,-157,3.6),(-128,3.6),
 (-121,3.6,-123,0,-117,0),(-101,0),(-95,0,-98,7,-90,8.5),
 (-68,12,-46,12.4,nose-4,12.4),
 (nose-1,12.4,nose,13.3,nose,14.5),(nose,lo-rad-.65),(nose-.65,lo-rad),
 (py,lo-rad),(py-rad*.70710678,lo-rad*.70710678,py-rad,lo),
 (py-rad,pz),(py,pz+rad,py+rad,pz),(py+rad,lo+rad+.6),(py+rad+.6,lo+rad),
 (nose-.65,lo+rad),(nose,lo+rad+.65),(nose,24.5),
 (nose,27,nose-1,top,nose-4,top),(-15,top),(-24,27.86),
 (-39,26.26,-60,22.4,-79,22.4),(-88,22.4,-91,26.8,-102,26.8),
 yz(-40,-4.45),(-187,12.45),(-191.5,11.8,-192,8.7,-191,6),
 (-189.2,1.9,-187.8,0,-183,0)])
windows=[poly([yz(u+du,-10+dt) for du,dt in [(-6.2,-2.16),(6.2,-2.16),(6.2,2.16),(-6.2,2.16)]]) for u in (-22,22)]
windows+=[circle(*yz(u,-10),3.4) for u in (-10,10)]
windows+=[slot(-51,z,L,1.65,4.5) for z,L in [(15.65,23),(18.72,31),(21.79,22)]]
d=plate('C_Hook','落锁式挂钩侧脚',4,rail,windows,2)
# Exposed part only. Screw is shown out 3 mm for sliding.
# GB834 envelope with straight knurl. Axial coordinate zero at bearing face.
teeth=[((5.5 if i%2==0 else 5.24)*math.cos(math.pi*i/52),(5.5 if i%2==0 else 5.24)*math.sin(math.pi*i/52)) for i in range(104)]
rim=cq.Workplane('YZ',origin=(4.32,0,0)).polyline(teeth).close().extrude(2.56).val()
core=cq.Workplane('XY').moveTo(0,0).lineTo(0,3).lineTo(1.2,3).lineTo(1.2,2.6).lineTo(3.25,2.6).threePointArc((3.92175,2.87825),(4.2,3.55)).lineTo(4.2,5.19).lineTo(6.88,5.19).lineTo(7,5.07).lineTo(7,0).close().revolve(360,(0,0),(1,0)).val()
cap=core.fuse(rim).Solids()[0]
def thumb(length):
 return cap.fuse(cq.Solid.makeCylinder(1.5,length,(0,0,0),(-1,0,0))).Solids()[0] if length else cap
def head(gap,y,z):
 return thumb(gap).translate((177.25+gap,y,z))
front=head(3.0,py,pz)
rear=head(0,.667,25.142)
def hand(q,i):return q if i==1 else q.mirror('YZ')

parts=[('A_Right',deck(a,-8),8,(16,0,57)),('B_Base',deck(b,-12),4,(0,0,0))]
for i,k in [(-1,'L'),(1,'R')]:
    parts.append(('C_Hook_'+k,along(d,178 if i==1 else -182),4,(i*45,0,-14)))
for i,k in [(-1,'L'),(1,'R')]:
    parts.append(('GB834_exposed_'+k,hand(front,i),0,(i*20,13,0)))
parts.append(('A_Left',deck(left,-8),8,(-16,0,57)))
# Reference low-profile M3x14, head dia 5.8 / height 1.7, compressed stack not assumed.
def cyl(r,z,h):return cq.Solid.makeCylinder(r,h,(0,0,z))
def hexagon(af,z,h):return wp().polygon(6,af/math.cos(math.pi/6)).extrude(h).val().translate((0,0,z))
bolt=cyl(1.5,-16.1,14).fuse(cyl(2.9,-2.1,1.7)).cut(hexagon(2,-1.48,1.2)).Solids()[0]
washer=cyl(3.5,-2.6,.5).cut(cyl(1.6,-2.7,.7)).Solids()[0]
hexnut=hexagon(5.5,-14.4,2.4).cut(cyl(1.51,-14.5,2.6)).Solids()[0]
assert all(q.isValid() for q in [bolt,washer,hexnut])
plateparts=parts[:]+[('E_Support',along(keel,-2),4,(0,0,-30))]
for sign,tag in [(1,'R'),(-1,'L')]:
    for j,(x,y) in enumerate(mounts):
        for code,q,off in [('Screw',bolt,(sign*16,-4.5,87)),('Flat',washer,(sign*16,-1,65)),('Nut',hexnut,(0,3,-17))]:
            parts.append((f'{code}_{tag}{j+1}',deck(q.translate((x*sign,y,0)),0),0,off))
fast=cyl(1.5,-20,12).fuse(cyl(2.9,-8,1.7)).cut(hexagon(2,-7.38,1.2)).Solids()[0]
parts.extend([plateparts[-1],('Lock_M3x12',deck(fast,0),0,(0,-4,28)),('Lock_Nut',deck(hexnut.rotate((0,0,0),(0,0,1),90),-4.3),0,(14,0,-30))])
assert abs(parts[-3][1].BoundingBox().zmin)<1e-5
side_hex=hexnut.translate((0,0,12)).rotate((0,0,0),(0,1,0),90)
assert abs(side_hex.BoundingBox().ylen-5.5)<1e-5
assert abs(side_hex.BoundingBox().xlen-2.4)<1e-5
screw16=thumb(16)
for sig,tag in [(-1,'L'),(1,'R')]:
 for u,loc in [(-10,'Front'),(10,'Back')]:
    parts.append(('Hand_M3x16_'+tag+loc,hand(deck(screw16.translate((182,u,0)),-10),sig),0,(sig*69,0,-14)))
    parts.append(('Hex_M3_'+tag+loc,hand(deck(side_hex.translate((169.9,u,0)),-10),sig),0,(0,-3,23)))
    print('ground & pad',parts[-2][1].BoundingBox().zmin,parts[-2][1].distance(parts[0 if sig>0 else 6][1]),flush=True)
neighbors=[('Rear_'+str(i),hand(rear,i),0,(0,0,0)) for i in (-1,1)]
def common(p,q):
    b1,b2=p.BoundingBox(),q.BoundingBox()
    if any(getattr(b1,k+'max')<=getattr(b2,k+'min')+1.e-6 or getattr(b2,k+'max')<=getattr(b1,k+'min')+1.e-6 for k in 'xyz'):return 0.
    return p.intersect(q).Volume()
def save(items,filename):
    assembly=cq.Assembly(name=filename)
    for name,q,t,_ in items:
        assembly.add(q,name=name,color=cq.Color(.83,.015,.07,.63) if t==8 else cq.Color(.25,.28,.32) if name=="B_Link_Left" else cq.Color(.69,.72,.76))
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
    print('Base edge',min(v.distance(frame) for v in fix(1)))
    ports=crest+nut+[circle(x,y,8) for x,y in mounts]
    print('border',min(v.distance(pad) for v in ports),'web',min(v.distance(u) for i,v in enumerate(ports) for u in ports[:i]))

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
    save([v for v in parts if not v[0].startswith('GB834')],'Palm')
    save([parts[0],parts[6]],'Pads_finished')
    save([(n,q.translate(off),t,off) for n,q,t,off in parts],'Palm_exploded')
    save(keyboard()+parts+neighbors,'K65_with_Palm')
