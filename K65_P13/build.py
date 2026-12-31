import sys,pathlib,math,json
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'K65_P5'))
from mesh import glb
import palm as p
from palm import cq,wp,yz,deck,along,circle,box,slot,common
H=yz(-39,-.5);U=yz(39,-.5);F=yz(39-math.sqrt(31.5**2-17**2),-17.5)
a=-.03345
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
def rounded(points,r):
 w=p.poly(points)
 return w.fillet2D(r,w.Vertices())
fork=p.trace((43,12),[(43,19,48,20,54,20),(98,20,118,34,154,34),(171,34),(178,31),(178,28),(181.85,28),(181.85,16),(178,16),(178,-16),(181.85,-16),(181.85,-28),(178,-28),(178,-31),(171,-34),(154,-34),(118,-34,98,-20,54,-20),(48,-20,43,-19,43,-12)])
window=rounded([(78,6),(156,24),(160,23),(160,-23),(156,-24),(78,-6)],4)
part=sheet(fork,[window]+[circle(55,u,3.4) for u in [-14.5,14.5]]+[circle(169,u,7) for u in [-22,22]])
part=part.cut(sheet(box(173,0,14,3.5))).cut(sheet(box(169,0,2.7,6.7))).clean()
def key(g):
 return sheet(box(47,0,18,10+2*g)).fuse(sheet(circle(56,0,18+2*g))).clean()
part=part.cut(key(.18)).clean()
core=p.sym([(0,13),(14,13,18,20,31,20),(39,20,42.8,18,42.8,12),(42.8,-12),(42.8,-18,39,-20,31,-20),(18,-20,14,-13,0,-13)])
bridge=sheet(core,[slot(0,0,12,4)]+[circle(x,u,3.4) for x in [-30,30] for u in [-14.5,14.5]]).fuse(key(0),key(0).mirror('YZ')).clean()
assert len(bridge.Solids())==len(part.Solids())==1
print('key gap',bridge.distance(part),'overlap',common(bridge,part))
for u in [-14.5,14.5]:
 def sink(x):return cq.Solid.makeCone(1.7,3.1,1.4,(x,u,2.6))
 part=part.cut(sink(55))
 for x in [-30,30]:bridge=bridge.cut(sink(x))
for sign in [-1,1]:
 for x in [11,31]:bridge=bridge.cut(sheet(box(sign*x,-5.8,6.3,4.3)))
 bridge=bridge.cut(sheet(box(sign*43,6.5,26,4.6)))
part=part.cut(sheet(box(43,6.5,26,4.6)))
add('Bridge',deck(bridge,-12))
for sg in [1,-1]:
 def mount(n,q):add(('R' if sg==1 else 'L')+n,q if sg==1 else q.mirror('YZ'))
 mount('Fork',deck(part,-12))
 mount('Lock',deck(shaft(166,(0,0),1.5,16).fuse(shaft(182,(0,0),2.9,2)),-10))
 mount('Trap',deck(along(sheet(wp().polygon(6,6.35).val(),[circle(0,0,3.05)],2.4),167.8),-10))
 for i,u in enumerate([-14.5,14.5]):
  keeper=sheet(slot(42.5,u,35,10),[circle(x,u,3.4) for x in [30,55]])
  mount('Keeper'+str(i),deck(keeper,-16))
  for x in [30,55]:
   bolt=p.cyl(1.5,-20.1,10.5).fuse(cq.Solid.makeCone(1.5,3,1.5,(0,0,-9.6))).cut(p.hexagon(2,-9.15,1.2))
   nut=p.hexagon(5.5,-18.4,2.4).cut(p.cyl(1.54,-19,4))
   for n,q in [('Bolt',bolt),('Nut',nut)]:mount(n+str(i)+'_'+str(x),deck(q.translate((x,u,0)),0))
outline=p.sym([(0,38),(28,38,31,52,65,52),(153,52),(166.53,52,177.5,41.53,177.5,28),(177.5,-28),(177.5,-41.53,166.53,-52,153,-52),(65,-52),(31,-52,28,-38,0,-38)])
holes=[circle(sign*x,y,8) for sign in (1,-1) for x,y in p.positions()+[(168.4,0)]]
plate=deck(sheet(outline,holes,8),-4.5)
for pt in [H,U]:
 for x in [156,-182]:plate=plate.cut(shaft(x,pt,1.6,26))
assert len(plate.Solids())==1
add('Deck',plate,8)
rail=sheet(p.rail,p.windows).fuse(sheet(slab(-39,-3,13,15)),sheet(slab(39,-4,13,17))).clean()
for v in [circle(*H,3.2),circle(*F,3.2),slot((U[0]+rot(U,a)[0])/2,(U[1]+rot(U,a)[1])/2,6.12,3.3,97.65)]:
 rail=rail.cut(sheet(v))
def rod(r,start,end):return cq.Solid.makeCylinder(r,end-start,(0,0,start))
def ring(z):
 return shaft(-2,(0,z),3,4).cut(shaft(-2,(0,z),1.1,4))
def tube(r,b,h,bore=1.6):return rod(r,b,h).cut(rod(bore,b-1,h+1))
body=rod(3.25,4,18).cut(rod(1.6,5,19))
ram=rod(1.5,14,L-2.4).cut(ring(L))
def orient(q,x):return q.rotate((0,0,0),(1,0,0),math.degrees(angle(U))-90).translate((x,*F))
for v in [i*a/100 for i in range(101)]:
 length=math.dist(F,rot(U,v))
 assert 24<length<32 and 14+length-L>5
print("min length",length,"gap",orient(body,186.5).distance(orient(body,196.5)),"rail",orient(body,186.5).distance(along(rail,178)))
for sg in [1,-1]:
 def put(k,q,t=4):add(('R' if sg==1 else 'L')+k,q if sg==1 else q.mirror('YZ'),t)
 put('Rail',along(rail,178))
 put('Pivot',shaft(156,H,1.5,26));put('FrontCap',shaft(182,H,3,1.4))
 for pt,tag,cap,x in [(U,'RearPin','RearCap',157),(F,'Lower','FootCap',178)]:
  put(tag,shaft(x,pt,1.5,182-x).fuse(shaft(182,pt,1,6.5)))
  put(cap,shaft(188.5,pt,2.3,1.3))
  for i,(b,l) in enumerate([(182,2.5)]):
   put(tag+'Spacer'+str(i),shaft(b,pt,1.85,l).cut(shaft(b,pt,1.08,l)))
 put('Sleeve',p.parts[5][1])
 for j,x in enumerate([186.5]):
  elements=[('Eye',ring(0)),('RearEye',ring(L)),('Body',body),('Neck',rod(1.8,2.2,4).cut(ring(0))),('Ram',ram),('Seat',rod(3.25,3.6,4).cut(rod(1.8,3,5))),('Band',tube(3.25,18,18.9)),('Guide',tube(2.9,18.9,20)),('Seal',tube(2,20,20.5))]
  for name,q in elements:
   put(name+str(j),orient(q,x),2 if name=='Band' else 4)
# local deck coordinates, y rearward, t normal to deck
def face(q,y):return q.rotate((0,0,0),(1,0,0),90).translate((0,y+2,0))
def axis(x,z,y1,y2,r):return cq.Solid.makeCylinder(r,y2-y1,(x,y1,z),(0,1,0))
def place(q):return deck(q,0)
def bar(x,z,X,Z,w):
 return sheet(slot((x+X)/2,(z+Z)/2,math.hypot(X-x,Z-z)+w,w,math.degrees(math.atan2(Z-z,X-x))))
def trans(q):return q.rotate((0,0,0),(1,1,1),120).translate((4.5,0,-18))
for sg in [1,-1]:
 def emit(n,q,t=4):add(('R' if sg>0 else 'L')+'C'+n,place(q if sg>0 else q.mirror('YZ')),t)
 support=face(sheet(rounded([(1,-12),(44,-12),(44,-16.5),(17,-16.5),(13,-23),(7,-23),(1,-21)],1.2),[circle(4.5,-18,2.2),circle(10.5,-20,2.2),circle(40,-13.6,2.2),slot(26,-14.25,15,1.8)]),-5.8)
 emit('Bracket',support)
 for x in [11,31]:
  emit('Tab'+str(x),sheet(box(x,-5.8,6,4)).translate((0,0,-12)))
 pts=[(36,-18),(39,-10.4),(50.65,-7.5),(42,-20)]
 rocker=sheet(p.poly(pts)).fuse(*[bar(*pts[i-1],*pts[i],6) for i in range(4)]).clean()
 cutout=rounded([(42,-10.4),(49,-8.65),(43,-17.15)],1.25)
 rocker=rocker.cut(sheet(cutout))
 for x,z in [(36,-18),(42,-20),(40,-13.6)]:rocker=rocker.cut(sheet(circle(x,z,2.2)))
 rocker=face(rocker,6.5)
 emit('Rocker',rocker,2)
 for x,z,lo,hi,tag in [(4.5,-18,-7.8,2,'Foot'),(40,-13.6,-7.8,8.5,'Pivot'),(36,-18,-2,8.5,'End')]:
  emit(tag,axis(x,z,lo,hi,1).fuse(axis(x,z,lo-1,lo,1.8),axis(x,z,hi,hi+1,1.8)))
 for n,q in elements:emit(n,trans(q),2 if n=='Band' else 4)
for i in [0,.5,1]:
 v=a*i
 target=-3.5-4/math.cos(v)+47.5*math.tan(v)
 theta=math.asin((target+13.6)/math.hypot(10.65,6.1))-math.atan2(6.1,10.65)
 for dx,dz in [(-4,-4.4),(2,-6.4)]:
  length=math.hypot(31.5+dx*(math.cos(theta)-1)-dz*math.sin(theta),dx*math.sin(theta)+dz*(math.cos(theta)-1))
  print('motion',i,theta,length,flush=True)
 ar=rocker.rotate((40,0,-13.6),(40,1,-13.6),-math.degrees(theta))
 print('ground',place(ar).BoundingBox().zmin,'deck overlap',common(place(ar),plate.rotate((0,*H),(1,*H),math.degrees(v))),'frame',common(place(ar),deck(part,-12))+common(place(ar),deck(bridge,-12)),flush=True)
(root/'Palm.glb').write_bytes(glb(items))
