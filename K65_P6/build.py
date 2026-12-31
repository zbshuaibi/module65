import sys,pathlib,math,json
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'K65_P5'))
from mesh import glb
import palm as p
from palm import cq,wp,yz,deck,along,circle,box,slot,common
H=yz(-39,-.5);U=yz(39,-.5);F=yz(6,-17)
a=-.028
def rot(uv,ang):
 y,z=uv[0]-H[0],uv[1]-H[1]
 return H[0]+y*math.cos(ang)-z*math.sin(ang),H[1]+z*math.cos(ang)+y*math.sin(ang)
def angle(u):return math.atan2(u[1]-F[1],u[0]-F[0])
L=math.dist(F,U)
items=[]
def add(name,q,t=4):
 assert q.isValid(),name
 items.append((name,q,t,[0]*3))
def sheet(w,h=[],t=4):return cq.Solid.extrudeLinear(w,h,(0,0,t))
def shaft(x,pt,r,l):return cq.Solid.makeCylinder(r,l,(x,*pt),(1,0,0))
def slab(u,v,w,h):return p.poly([yz(u+i*w/2,v+j*h/2) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
base=sheet(p.frame)
add('Base',deck(base,-12))
plate=deck(sheet(p.pad,p.crest+[p.nut],8),-4.5)
for pt in [H,U]:plate=plate.cut(shaft(156,pt,1.6,26))
plate=plate.cut(shaft(6,H,1.6,27))
rail=p.d.fuse(sheet(slab(-39,-3,13,15)),sheet(slab(39,-4,13,17))).clean()
for v in [circle(*H,3.2),circle(*F,3.2),slot((U[0]+rot(U,a)[0])/2,(U[1]+rot(U,a)[1])/2,5.48,3.3,97.8)]:
 rail=rail.cut(sheet(v))
# central saddle anchored to base, bore shared by two separate pin ends
saddle=sheet(slab(-39,-2.25,13,11.5),[circle(*H,3.2)])
# shorten saddle to avoid front overhang
lug=along(saddle,6)
def rod(r,start,end):return cq.Solid.makeCylinder(r,end-start,(0,0,start))
def ring(z):
 return cq.Solid.makeCylinder(3.1,4,(-2,0,z),(1,0,0)).cut(cq.Solid.makeCylinder(1.6,4,(-2,0,z),(1,0,0)))
path=cq.Wire.makeHelix(22/7,22,4.1)
coil=cq.Workplane('XZ').center(4.1,0).circle(.5).sweep(path,isFrenet=True).val().translate((0,0,7.5))
def orient(q):return q.rotate((0,0,0),(1,0,0),math.degrees(angle(U))-90).translate((189,*F))
for sg in [1,-1]:
 def put(k,q,t=4):add(('R' if sg==1 else 'L')+k,q if sg==1 else q.mirror('YZ'),t)
 put('Pad',plate,8);put('Rail',along(rail,178));put('Lug',lug)
 put('Pivot',shaft(156,H,1.5,27));put('Inner',shaft(5,H,1.5,26));put('FrontCap',shaft(182,H,3,1.4))
 put('RearPin',shaft(157,U,1.5,35));put('RearCap',shaft(191,U,2.9,1.5))
 put('Lower',shaft(178,F,1.5,14));put('FootCap',shaft(191,F,2.9,1.5))
 put('Sleeve',p.parts[5][1])
 for name,q in [('Eye',ring(0)),('RearEye',ring(L)),('Body',rod(3,5,21).cut(rod(1.45,12,22))),('Neck',rod(1.85,2.5,5)),('Ram',rod(1.3,15,L-2.7)),('Seat',rod(4.85,5.5,7).cut(rod(3,5,8))),('RearSeat',rod(4.85,30,31.5).cut(rod(1.3,29,32))),('Coil',coil)]:
  put(name,orient(q),2 if name=='Coil' else 4)
print(H,U,F,L,math.dist(F,rot(U,a)),flush=True)
(root/'data.json').write_text(json.dumps([H,U,F,L,a,yz(52,3.5)]))
(root/'Palm.glb').write_bytes(glb(items))
asm=cq.Assembly(name='P6')
for n,q,t,_ in items:asm.add(q,name=n,color=cq.Color(.87,.018,.05,.65 if t==8 else 1) if t!=4 else cq.Color(.7,.73,.75))
asm.save(str(root/'Palm.step'))
print('step',cq.importers.importStep(str(root/'Palm.step')).val().isValid())
for v in [0,a/2,a]:
 q=plate.rotate((0,*H),(1,*H),math.degrees(v))
 print(v,rot(yz(52,3.5),v),q.distance(items[0][1]),common(q,along(rail,178)),common(q,lug))
