"""K65 Palm P3. Millimetres, keyboard origin retained. Five cut profiles, no bends.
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
# Paired mirror pads. Both sides of the clear through-cut blank can be used.
pad=trace((48,52),[(148,52),(154,52,157,51,162,47),(173.5,37),
 (176,34.8,177.5,32,177.5,28),(177.5,-29),
 (177.5,-43,161,-52,128,-52),(100,-52),
 (72,-52,43,-43,29,-36),(24,-33.5,23,-31,27,-26),
 (39,0,27,26),(21,33,12,37,14,43),
 (16,49,32,52,48,52)])
mounts=[(158,33),(158,-33),(45,27),(45,-27)]
def fix(i):return [circle(i*x,u,3.5) for x,u in mounts]
def vents(i):return [slot(i*163,j*(10+5*k),10-k*1.4,2.4) for j in [-1,1] for k in range(3)]
nut=box(168.4,0,4.2,7.15,.65)
# The rear vents turn from slanted louvers to circular ports.
crest=[slot(59+6.65*k,36.3+.46*k,20-1.42*k,3.4,62) for k in range(11)]
crest+=[circle(59+6.65*k,41.36,3.4) for k in range(11,14)]
a=plate('A_Pad','掠翼透红托面',8,pad,fix(1)+vents(1)+[nut]+crest,2)
left=a.rotate((0,0,0),(0,1,0),180).translate((0,0,8))
# The bridge uses a single cut profile twice, turned through 180 degrees in-plane.
# Parameter r is the setback from a serpentine construction line, locally narrowed to 0.20.
def upper(r):
    a0=(-15-(.2 if r>0 else -.2))
    b0=-27+r
    R=16-r
    q=R/math.sqrt(2)
    T=4+r
    j=T/math.sqrt(2)
    return [(r,0),(r,10),((r+a0)/2,10+(r-a0)/2,a0,10),
        (a0,3),((a0+b0)/2,3-(a0-b0)/2,b0,3),(b0,11),
        (-11-q,11+q,-11,11+R),(-11+j,31-j,-11+T,31),(-7+r,37)]
def reverse(points):
    return [points[-1][-2:]]+[(points[k][2:4]+points[k][:2] if len(points[k])==6 else points[k][:-2])+points[k-1][-2:] for k in range(len(points)-1,0,-1)]
def turn(points):return [tuple(-x for x in p) for p in points]
edge_top=[(-6.1,37),(-6.1,40,-4,41,0,41),(17,41,27,34,41,34),
 (51,34,49,22.5,60,22.5),(139,22.5),(149,22.5,146,42,158,42),
 (166,42,178,36,178,30),(178,28),(181.85,28),(181.85,16),(178,16),
 (178,1.75),(169.9,1.75),(169.9,3.36),(166.9,3.36),(166.9,1.75),(159.8,1.75)]
# Keep enough metal beside the lower datum slot when joining the other half.
edge_low=[(7.9,37),(7.9,39.6,10,40.5,13,40),(24,38,31,34,41,34)]+edge_top[3:]
profile=upper(.9)+edge_top[1:]+reverse([tuple(p*(-1 if k%2 else 1) for k,p in enumerate(row)) for row in edge_low])+turn(reverse(upper(-.9)))[1:]
frame=trace(profile[0],profile[1:])
cuts=fix(1)+vents(1)+[box(0,31.5,4.32,6.4),circle(0,21.5,3.5)]
# Two knuckle tips and the long rib windows.
cuts += [circle(7.5,-10,7.5),circle(-20.65,3,5.2)]
cuts += [slot(99,0,98,8),slot(98,12,84,6),slot(100,-12,84,6)]
b=plate('B_Link','回钩半桥',4,frame,cuts,2)
mate=b.rotate((0,0,0),(0,0,1),180)
# Longitudinal foot positively keys the two hooks. Captive nut windows on each side.
def fin(u,t):return yz(u,t)
def captive(u):return [fin(u+x,t) for x,t in [(-1.75,-12),(-1.75,-16.3),(-3.36,-16.3),(-3.36,-19.3),(-1.75,-19.3),(-1.75,-20.4),(1.75,-20.4),(1.75,-19.3),(3.36,-19.3),(3.36,-16.3),(1.75,-16.3),(1.75,-12)]]
foot=trace(fin(-36,-12),[fin(-34.5,-12),fin(-34.5,-8.25),fin(-28.5,-8.25),fin(-28.5,-12)]+captive(-21.5)+captive(21.5)+[
    fin(28.5,-12),fin(28.5,-8.25),fin(34.5,-8.25),fin(34.5,-12),fin(36,-12),
    (-104,8,-109,.25,-114,.25),(-123,.25),(-128,.25,-128,3.3,-133,3.3),
    (-150,3.3),(-155,3.3,-155,.25,-159,.25),(-169,.25),(-174,.25,-176,2,*fin(-36,-12))])
f0=plate('E_Keel','双榫锁接支脚',4,foot,[])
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
parts=[('A_Right',deck(a,-8),8,(16,0,57)),('B_Link_Right',deck(b,-12),4,(27,0,17))]
for i,k in [(-1,'L'),(1,'R')]:
    parts.append(('C_Hook_'+k,along(d,178 if i==1 else -182),4,(i*45,0,-14)))
for i,k in [(-1,'L'),(1,'R')]:
    parts.append(('D_Boss_'+k,along(e,177.25 if i==1 else -181.25).translate((0,py,pz)),4,(i*20,13,0)))
parts.extend([('A_Left',deck(left,-8),8,(-16,0,57)),('E_Keel',along(f0,-2),4,(0,0,-34))])
parts.append(('B_Link_Left',deck(mate,-12),4,(-27,0,0)))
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
