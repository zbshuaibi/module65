"""K65 / R2  |  mm, +Y rear, +Z up.  Python 3.9, CadQuery 2.5.2.
Run python3 build.py from any directory. All profiles are in their local XY plane.
"""
from pathlib import Path
from math import radians, sin, cos, tan
import cadquery as cq
import json,csv,struct,base64
import numpy as np
import ezdxf
ROOT=Path(__file__).resolve().parent
D=ROOT/'DXF'
D.mkdir(exist_ok=True)
# Design assumptions, not measured values. Vary within panel margins.
PITCH=19.05
KEY_W,KEY_D=16*PITCH+1.6,5*PITCH+1.6
BLOCK_U=0.5   # set to 0 for a plain continuous opening
SLOPE=5.0
Z0=21.5
GAP=.15      # nominal per side on tab / slot joints before kerf compensation
DIA=3.4
a=radians(SLOPE)
C,S=cos(a),sin(a)
def height(y): return Z0+y*tan(a)
def topPt(u,v):return (u*C-v*S,Z0+u*S+v*C)
def plane():return cq.Workplane('XY')
def hole(x,y,d=DIA):return plane().center(x,y).circle(d/2).val()
def slot(x,y,l,d,ang=0):return plane().center(x,y).slot2D(l,d,ang).val()
def box(x,y,w,h,r=0):
    t=plane().center(x,y).rect(w,h).val()
    return t.fillet2D(r,t.Vertices()) if r else t
def profile(p,rounds=()):
    w=plane().polyline(p).close().val()
    for rad,ids in rounds:
        vs=[v for v in w.Vertices() if any((v.X-p[i][0])**2+(v.Y-p[i][1])**2<1e-8 for i in ids)]
        assert len(vs)==len(ids)
        w=w.fillet2D(rad,vs)
    return w
def curve(start,commands):
    w=plane().moveTo(*start)
    for b in commands:
        if len(b)==2:w=w.lineTo(*b)
        else:w=w.bezier([b[:2],b[2:4],b[4:]],includeCurrent=True)
    return w.close().val()
def flat(z):return lambda s:s.translate((0,0,z))
def side(x):return lambda s:s.rotate((0,0,0),(1,1,1),120).translate((x,0,0))
def rail(y):return lambda s:s.rotate((0,0,0),(1,0,0),90).translate((0,y,0))
def tilted(s):return s.rotate((0,0,0),(1,0,0),SLOPE).translate((0,0,Z0))
parts=[]; catalog=[]
def item(code,title,material,t,w,holes,placements):
    face=cq.Face.makeFromWires(w,holes)
    s=cq.Solid.extrudeLinear(w,holes,(0,0,t))
    assert face.isValid() and s.isValid() and len(s.Solids())==1 and len(face.innerWires())==len(holes),code
    name=f'{code}_{material}_{t}mm_x{len(placements)}'
    path=D/(name+'.dxf')
    cq.exporters.export(plane().newObject([face]),str(path),exportType='DXF')
    doc=ezdxf.readfile(path)
    assert doc.units==4 and not doc.audit().errors
    from ezdxf import edgesmith,edgeminer
    m=doc.modelspace()
    edges=list(edgesmith.edges_from_entities_2d(m))
    deposit=edgeminer.Deposit(edges,gap_tol=1e-5)
    assert set(deposit.degree_counter())=={2}
    assert len(edgeminer.find_all_simple_chains(deposit))+len(m.query('CIRCLE'))==len(holes)+1
    loaded=cq.importers.importDXF(str(path),tol=1e-5)
    assert len(loaded.vals())==1 and loaded.val().isValid() and abs(loaded.val().Area()-face.Area())<.001,code
    bb=s.BoundingBox()
    row=[code,title,material,t,len(placements),round(bb.xlen,3),round(bb.ylen,3),len(holes)]
    print(*row,flush=True)
    catalog.append(row)
    for suffix,move,delta in placements:
        parts.append((code+suffix,title,material,move(s),delta))
def pair(x,t,dx,dz=0):
    return [(s,side(v),(k*dx,0,dz)) for s,k,v in [('_L',-1,-x-t),('_R',1,x)]]
def one(move,dz,dy=0):return [('',move,(0,dy,dz))]
# 01 Red hourglass base, cubic Bezier perimeter with a through window.
def wing(k,j):
    seg=[[(0,24),(56,24),(68,63),(112,63)],[(112,63),(145,63),(155,39),(155,0)]]
    return [[(k*x,j*y) for x,y in b] for b in seg]
def loop(segs):
    return curve(segs[0][0],[sum(b[1:],()) for b in segs])
def rev(segs):return [b[::-1] for b in segs[::-1]]
base=loop(wing(1,1)+rev(wing(1,-1))+wing(-1,-1)+rev(wing(-1,1)))
bolts=[(i*x,j*y) for i in [-1,1] for j in [-1,1] for x,y in [(39,10.5),(69,18),(124,35)]]
mount=[hole(x,y) for x,y in bolts]
bowbolts=[hole(26*i,10.5) for i in [-1,1]]
perfs=[hole(111*i+dx,y,21.5) for i in [-1,1] for dx,ys in [(0,[-28,0,28]),(-24.25,[-14,14]),(24.25,[-14,14])] for y in ys]
item('01_Base','蝶形底板','PMMA',5,base,perfs+mount+bowbolts+[box(0,0,44,29,5)],one(flat(0),-49))
# 02 Single-piece X brace. Each end has two tongues; vertical key slots in them.
p=[(0,20),(32,18),(154,52),(168,52),(168,47.5),(177.8,47.5),(177.8,32.5),(168,32.5),(168,30),(151,30),(50,0)]
def mirror(seq,i,j):return [(i*x,j*y) for x,y in seq]
edge=p+mirror(p[-2::-1],1,-1)
edge+=mirror(edge[-2:0:-1],-1,1)
brace=profile(edge,[(5,[i for i,(x,y) in enumerate(edge) if abs(x)==50]),(2,[i for i,(x,y) in enumerate(edge) if abs(x) in (32,151,154)])])
vent=[slot(x,0,23,1.65,90) for x in range(-18,19,3)]
keys=[box(i*173,j*40,4+2*GAP,8+2*GAP) for i in [-1,1] for j in [-1,1]]
item('02_Brace','一体式 X 形底撑','AL',3,brace,mount+vent+keys+bowbolts,one(flat(5),-12))
# 03 Small top detail over the rear portion of the grille
cap=curve((-31,10),[(-31,3,-25,2,-18,3),(-8,4,-8,8,0,8),(8,8,8,4,18,3),(25,2,31,3,31,10),(31,17,24,17,18,16),(7,14,7,12,0,12),(-7,12,-7,14,-18,16),(-24,17,-31,17,-31,10)])
item('03_Bow','中央蝶形盖片','PMMA',3,cap,bowbolts,one(flat(8),15))
# 04/05 Vertical long walls, Y intervals [-56,-53] and [53,56].
# Tall tabs at the top locate the bezel. Their tips remain slightly recessed.
def longwall(sign):
    h=height(sign*54.5)-1.5*tan(a)-.05
    p=[(-168,h)]
    for x in [-132,132]:p.extend([(x-6,h),(x-6,h+4.7),(x+6,h+4.7),(x+6,h)])
    p += [(168,h),(168,14),(170.9,14),(170.9,10),(168,10)]
    return p
front=profile(longwall(-1)+[(168,7),(161,5.5),(-161,5.5),(-168,7),(-168,10),(-170.9,10),(-170.9,14),(-168,14)],[(2,[15,16])])
item('04_Front','前横梁','AL',3,front,[],one(rail(-53),3,-37))
rear=curve((-168,height(53)-.05),longwall(1)[1:]+[(168,7),(162,5),(25,5),(11,5,13,16,0,16),(-13,16,-11,5,-25,5),(-162,5),(-168,7),(-168,10),(-170.9,10),(-170.9,14),(-168,14)])
vents=[slot(i*(23+j*5.7),15.8,15.2-.28*j,1.85,90) for i in [-1,1] for j in range(23)]
item('05_Rear','后格栅横梁','AL',3,rear,vents,one(rail(56),3,37))
# 06 Paired hook plates, cut upright (drawing X = assembly Y).
p=[topPt(-65-GAP,0),topPt(65+GAP,0),topPt(65+GAP,5+GAP),topPt(52,5+GAP),topPt(52,7.7),topPt(69,7.7),
   (69,4),(66,1.7),(-52,1.7),(-57,8),(-69,10),topPt(-69,7.7),topPt(-52,7.7),topPt(-52,5+GAP),topPt(-65-GAP,5+GAP)]
hooks=profile(p,[(4,[5,11]),(2.5,[6,7,8,9,10]),(1,[3,12])])
sideholes=[hole(x,12.2) for x in [-18,18]]
tongues=[box(i*40,6.5,15+2*GAP,3+2*GAP) for i in [-1,1]]
tenons=[box(i*54.5,12,3+2*GAP,4+2*GAP) for i in [-1,1]]
tri=profile([(56,19),(64.8,14),(64.8,24)],[(1.7,[0,1,2])])
item('06_Hook','内侧挂耳板','AL',3,hooks,sideholes+tongues+tenons+[tri],pair(168,3,26))
# 07 Key plate inserts from below. The two tabs cross the X brace.
p=[(-47,1.7),(47,1.7),(47,4.85),(44,4.85),(44,13),(36,13),(36,4.85),(31.8,4.85),(31.8,17),(-31.8,17),(-31.8,4.85),(-36,4.85),(-36,13),(-44,13),(-44,4.85),(-47,4.85)]
# Top edge at front must clear sloping frame
key=profile(p,[(1.2,[0,1,8,9])])
item('07_Lock','双齿锁片','PMMA',4,key,sideholes,pair(171,4,49,-18))
# 08 Outer wing plates, three slots aft and two through-tongue windows
cover=curve((-56,14.8),[(-55,16.0,-54,16.2,-52,16.35),(50,25.25),(55,25.7,54.5,22,55,19),(56,13,66,14,69,12),
    (72,10,71,2,68,1.5),(66,1),(-43,1),(-51,1,-52,6,-56,14.8)])
# Keep gills clear of the end windows
gills=[slot(58.5,z,18.5,1.55) for z in [3.5,6.65,9.8]]
item('08_Cheek','外侧翼板','AL',3,cover,sideholes+tongues+gills,pair(175,3,73))
# 09 Bezel. +Y is the rear. A half-unit divider is ahead of the arrows.
r,b=KEY_W/2,KEY_D/2
if BLOCK_U:
    c=4.75*PITCH; t=(PITCH*BLOCK_U-1.6)/2
    opening=profile([(-r,-b),(c-t,-b),(c-t,-b+PITCH),(c+t,-b+PITCH),(c+t,-b),(r,-b),(r,b),(-r,b)],[(1,range(8))])
else:opening=box(0,0,KEY_W,KEY_D,1)
slots=[slot(i*162,y,8.8,1.85) for i in [-1,1] for y in range(-34,35,4)]
slots += [slot(x,-56.5,9,1.9,90) for x in [106,114,122]]
mortises=[box(i*132,(j*54.5+2.35*S)/C,12+2*GAP,(3+4.7*S)/C+2*GAP) for i in [-1,1] for j in [-1,1]]
item('09_Bezel','透红上框','PMMA',5,box(0,0,356,130,6),[opening]+slots+mortises,one(tilted,58))
# B-rep checks & exports
def common(s,q):
    b,c=s.BoundingBox(),q.BoundingBox()
    if any(getattr(b,d+'max') <= getattr(c,d+'min')+1e-5 or getattr(b,d+'min') >= getattr(c,d+'max')-1e-5 for d in 'xyz'):return 0.
    return s.intersect(q).Volume()
for idx,(n,_,_,s,_) in enumerate(parts):
    for m,_,_,q,_ in parts[:idx]:
        v=common(s,q)
        if v>1e-5:raise ValueError((m,n,'Overlap mm3',v))
# Verify that all intended fastener axes pass through the assembled stack.
for x,y in bolts+[(26*i,10.5) for i in (-1,1)]:
    pin=cq.Solid.makeCylinder(DIA/2-.01,13,(x,y,-1))
    assert all(common(s,pin)<1e-6 for _,_,_,s,_ in parts)
for x in [-180,166]:
    for y in [-18,18]:
        pin=cq.Solid.makeCylinder(DIA/2-.01,14,(x,y,12.2),(1,0,0))
        assert all(common(s,pin)<1e-6 for _,_,_,s,_ in parts)
print('No volume collisions. 18 virtual pin checks passed.',flush=True)
with (ROOT/'BOM.csv').open('w',encoding='utf-8-sig') as f:
    csv.writer(f).writerows([['编号','板件','材质','厚度 mm','数量','切割宽 mm','切割高 mm','内轮廓数']]+catalog)
for exploded in [False,True]:
    assembly=cq.Assembly(name='K65_R2')
    for n,_,mat,s,offset in parts:
        color=cq.Color(.86,.025,.09,.62) if mat=='PMMA' else cq.Color(.76,.78,.81)
        assembly.add(s.translate(offset) if exploded else s,name=n,color=color)
    assembly.save(str(ROOT/('K65_exploded.step' if exploded else 'K65.step')))
    if not exploded:
        comp=assembly.toCompound(); bb=comp.BoundingBox()
        print('Envelope',bb.xlen,bb.ylen,bb.zlen)
        loaded=cq.importers.importStep(str(ROOT/'K65.step')).val()
        assert len(loaded.Solids())==len(parts) and loaded.isValid() and abs(loaded.Volume()-comp.Volume())<.01
        print('STEP roundtrip OK',len(parts))
# Compact glTF 2.0, right handed Y up, metres; keep individual named nodes.
def meshes():
    for name,title,mat,shape,direction in parts:
        v,f=shape.tessellate(.015,.13)
        v=np.array([p.toTuple() for p in v]); f=np.array(f)
        normal=np.zeros_like(v)
        a,b,c=v[f].transpose(1,0,2)
        fn=np.cross(b-a,c-a)
        for j in range(3):np.add.at(normal,f[:,j],fn)
        normal/=np.maximum(1e-12,np.linalg.norm(normal,axis=1)[:,None])
        yield name,title,int(mat=='PMMA'),v,normal,f,direction
def glb():
    buf=bytearray()
    g=dict(asset=dict(version='2.0',generator='K65 / CadQuery'),scene=0,scenes=[dict(nodes=list(range(len(parts))))],nodes=[],meshes=[],bufferViews=[],accessors=[],materials=[
        dict(name='Aluminium',pbrMetallicRoughness=dict(baseColorFactor=[.72,.75,.79,1],metallicFactor=.65,roughnessFactor=.32)),
        dict(name='Ruby PMMA',alphaMode='BLEND',doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[.88,.004,.032,.59],metallicFactor=0,roughnessFactor=.16))])
    def add(arr,idx=False):
        d=np.array(arr,dtype='<u4' if idx else '<f4')
        n=len(g['accessors'])
        g['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=d.nbytes,target=34963 if idx else 34962))
        g['accessors'].append(dict(bufferView=n,componentType=5125 if idx else 5126,count=len(d),type='SCALAR' if idx else 'VEC3',min=d.min(0).reshape(-1).tolist(),max=d.max(0).reshape(-1).tolist()))
        buf.extend(d.tobytes())
        return n
    def yUp(v):return v[:,[0,2,1]]*[1,1,-1]
    for name,title,mat,v,n,f,direction in meshes():
        g['nodes'].append(dict(mesh=len(g['nodes']),name=name,extras=dict(title=title,explode=direction)))
        g['meshes'].append(dict(name=name,primitives=[dict(attributes=dict(POSITION=add(yUp(v)/1000),NORMAL=add(yUp(n))),indices=add(f.flatten(),True),material=mat)]))
    g['buffers']=[dict(byteLength=len(buf))]
    j=json.dumps(g,separators=(',',':')).encode()
    j+=b' '*(-len(j)%4)
    data=struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(buf),len(j),0x4e4f534a)+j+struct.pack('<II',len(buf),0x004E4942)+buf
    (ROOT/'K65.glb').write_bytes(data)
    template=ROOT/'viewer.template'
    if template.exists():
        (ROOT/'K65.html').write_text(template.read_text().replace('__BINARY__',base64.b64encode(data).decode()).replace('__CATALOG__',json.dumps(catalog,ensure_ascii=False)))
glb()
