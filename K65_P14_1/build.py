import sys,pathlib,math,json
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'K65_P5'))
from mesh import glb
import palm as p
from palm import cq,wp,yz,deck,along,circle,box,slot,common
H=yz(-40,-10.5);U=yz(40,-10.5);F=yz(40-math.sqrt(31.5**2-8**2),-18.5)
a=-.03359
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
profiles={}
def stock(n,q,count):
 assert q.isValid() and len(q.Solids())==1,n
 profiles[n]=(q,count)
def sqnut(x,y,z,w,h,r):
 return sheet(box(x,y,w,w),[circle(x,y,2*r)],h).translate((0,0,z))
fork=p.trace((62,25),[(62,29,65,30,70,30),(99,30,116,34,134,34),(146,34,146,18,156,18),(178,18),(178,16),(181.85,16),(181.85,8),(178,8),(178,-8),(181.85,-8),(181.85,-16),(178,-16),(178,-18),(156,-18),(146,-18,146,-34,134,-34),(116,-34,99,-30,70,-30),(65,-30,62,-29,62,-25)])
window=rounded([(81,6),(134,23),(149,10),(149,-10),(134,-23),(81,-6)],5)
part=sheet(fork,[window]+[circle(73,u,3.4) for u in [-23,23]])
part=part.cut(sheet(box(173,0,14,3.5))).cut(sheet(box(169,0,2.7,6.7))).clean()
stock('02_Fork',part,2)
core=p.sym([(0,16),(20,16,24,30,48,30),(57,30),(61.8,30,61.8,28,61.8,24),(61.8,-24),(61.8,-28,61.8,-30,57,-30),(48,-30),(24,-30,20,-16,0,-16)])
bridge=sheet(core,[slot(0,0,11,4)]+[circle(x,u,3.4) for x in [-51,51] for u in [-23,23]])
for sign in [-1,1]:
 for u in [-6.4,6.4]:
  bridge=bridge.cut(sheet(box(sign*11,u,8.3,4.3))).cut(sheet(circle(sign*22,u,2.8)))
 bridge=bridge.cut(sheet(box(sign*44,0,27,34.4,2)))
stock('03_Bridge',bridge,1)
add('Bridge',deck(bridge,-12))
for sg in [1,-1]:
 def mount(n,q):add(('R' if sg==1 else 'L')+n,q if sg==1 else q.mirror('YZ'))
 mount('Fork',deck(part,-12))
 mount('Lock',deck(shaft(166,(0,0),1.5,16).fuse(shaft(182,(0,0),2.9,2)),-10))
 mount('Trap',deck(along(sheet(wp().polygon(6,6.35).val(),[circle(0,0,3.05)],2.4),167.8),-10))
 for i,u in enumerate([-23,23]):
  keeper=sheet(slot(62,u,34,10),[circle(x,u,3.4) for x in [51,73]])
  stock('04_Link',keeper.translate((-62,-u,0)),4)
  mount('Keeper'+str(i),deck(keeper,-16))
  for x in [51,73]:
   bolt=p.cyl(1.5,-20,12).fuse(p.cyl(3,-8,1)).cut(p.hexagon(2,-7.6,1))
   nut=p.hexagon(5.5,-18.4,2.4).cut(p.cyl(1.54,-19,4))
   for n,q in [('Bolt',bolt),('Nut',nut)]:mount(n+str(i)+'_'+str(x),deck(q.translate((x,u,0)),0))
outline=p.sym([(0,38),(28,38,31,52,65,52),(153,52),(166.53,52,177.5,41.53,177.5,28),(177.5,-28),(177.5,-41.53,166.53,-52,153,-52),(65,-52),(31,-52,28,-38,0,-38)])
mounts=[(i*159.5,j*29.5) for i in [-1,1] for j in [-1,1]]
holes=[circle(sign*x,y,8) for sign in (1,-1) for x,y in p.positions()+[(168.4,0)] if not(abs(x-152.7)<.1 and abs(y)>30)]
blank=sheet(outline,holes+[circle(x,y,3.6) for x,y in mounts],8)
stock('01_PMMA8',blank,1)
for x,y in mounts:blank=blank.cut(cq.Solid.makeCone(1.8,3.1,1.3,(x,y,6.7)))
plate=deck(blank,-4.5)
add('Deck',plate,8)
lug=sheet(box(33.5,-10.5,25,12,1.5),[circle(40,-10.5,2.3)])
lug=lug.cut(sheet(box(29.5,-8,3.5,10))).cut(sheet(box(29.5,-10.85,5.8,2.7))).clean()
stock('05_DeckEar',lug,4)
for i,(x,y) in enumerate(mounts):
 l=lug if y>0 else lug.mirror('YZ')
 add('DeckEar'+str(i),deck(along(l,x-2),0))
 bolt=p.cyl(1.5,-12.6,14.5).fuse(cq.Solid.makeCone(1.5,3,1.5,(0,0,1.9))).cut(p.hexagon(2,2.35,1.3))
 add('DeckFix'+str(i),deck(bolt.translate((x,y,0)),0))
 add('DeckNut'+str(i),deck(sqnut(x,y,-12,5.5,2.5,1.55),0))
wins=[slab(u,-10,8.4,4.35) for u in [-12,12]]+[p.windows[2],slot(-51,18.75,27,2.4,4.5)]
rail=sheet(p.rail,wins)
for v in [circle(*H,2.3),circle(*F,2.3),slot((U[0]+rot(U,a)[0])/2,(U[1]+rot(U,a)[1])/2,5.62,2.45,97.64)]:
 rail=rail.cut(sheet(v))
stock('06_Rail',rail,2)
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
 put('Pivot',shaft(152,H,1,30).fuse(shaft(182,H,2,1.6)))
 put('FrontCap',shaft(155.9,H,2,1.6).cut(shaft(155.9,H,1.05,1.6)))
 put('NoseShim',shaft(161.5,H,2.5,16).cut(shaft(161.5,H,1.15,16)))
 for pt,tag,cap,x in [(U,'RearPin','RearCap',153.5),(F,'Lower','FootCap',174.5)]:
  put(tag,shaft(x,pt,1,188.5-x).fuse(shaft(188.5,pt,2,1.6)))
  put(cap,shaft(155.9 if tag=="RearPin" else 176.4,pt,1.95,1.6).cut(shaft(x,pt,1.05,5)))
  put(tag+'Spacer0',shaft(182,pt,1.85,2.5).cut(shaft(182,pt,1.08,2.5)))
 put('RearPinSpacer1',shaft(161.5,U,1.6,16).cut(shaft(161.5,U,1.1,16)))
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
 sw=rounded([(1,-12),(32,-12),(34,-8.6),(44.5,-8.6),(44.5,-15.7),(30,-15.7),(27,-22.45),(1,-22.45)],1)
 flat=sheet(sw,[circle(4.5,-18,2.2),circle(10.5,-19,2.2),circle(40,-12.4,2.2)])
 flat=flat.fuse(sheet(box(11,-10.1,8,4.2))).cut(sheet(box(22,-14.4,2.9,8.2))).cut(sheet(box(22,-16.6,5.3,2.25))).clean()
 stock('07_Support',flat,4)
 support=face(flat,-6.4)
 emit('Bracket0',support);emit('Bracket1',support.mirror('XZ'))
 for j,u in enumerate([-6.4,6.4]):
  emit('TabBolt'+str(j),p.cyl(1.25,-18,10).fuse(p.cyl(2.5,-8,1.25)).translate((22,u,0)))
  emit('TabNut'+str(j),sqnut(22,u,-17.6,5,2,1.3))
 pts=[(36,-18),(39,-10.4),(51.65,-8.5),(42,-19)]
 rocker=sheet(p.poly(pts)).fuse(*[bar(*pts[i-1],*pts[i],6.4) for i in range(4)]).clean()
 cutout=rounded([(43,-10.7),(47.4,-10.2),(43.6,-14.6)],1.05)
 rocker=rocker.cut(sheet(cutout))
 for x,z in [(36,-18),(42,-19),(40,-12.4),(51.65,-8.5)]:rocker=rocker.cut(sheet(circle(x,z,2.2)))
 stock('08_Rocker',rocker,4)
 rocker=face(rocker,11.2)
 emit('Rocker0',rocker,2);emit('Rocker1',rocker.mirror('XZ'),2)
 roller=axis(51.65,-8.5,-2,2,4).cut(axis(51.65,-8.5,-2,2,1.1))
 emit('Roller',roller)
 for j in [-1,1]:
  spacer=axis(51.65,-8.5,2.1,9.1,1.75).cut(axis(51.65,-8.5,2,9.2,1.1))
  emit('Spacer'+str(int(j>0)),spacer if j>0 else spacer.mirror('XZ'))
 for x,z,lo,hi,tag in [(4.5,-18,-8.4,8.4,'Foot'),(40,-12.4,-13.2,13.2,'Pivot'),(36,-18,-13.2,13.2,'End'),(51.65,-8.5,-13.2,13.2,'Contact')]:
  length=20 if tag=='Foot' else 30
  emit(tag,axis(x,z,lo,lo+length,1).fuse(axis(x,z,lo-1.5,lo,1.9)))
  emit(tag+'Nut',axis(x,z,hi,hi+1.6,2).cut(axis(x,z,hi,hi+1.6,1.05)))
  if tag in ['Foot','End']:
   for kk in [-1,1]:
    sp=axis(x,z,2.1,4.2 if tag=="Foot" else 9.1,1.5).cut(axis(x,z,2,9.2,1.1))
    emit(tag+'Space'+str(int(kk>0)),sp if kk==1 else sp.mirror('XZ'))
 for n,q in elements:emit(n,trans(q),2 if n=='Band' else 4)
for i in [0,.5,1]:
 v=a*i
 target=-14.5+6/math.cos(v)+42*math.tan(v)
 theta=math.asin((target+12.4)/math.hypot(11.65,3.9))-math.atan2(3.9,11.65)
 for dx,dz in [(-4,-5.6),(2,-6.6)]:
  length=math.hypot(31.5+dx*(math.cos(theta)-1)-dz*math.sin(theta),dx*math.sin(theta)+dz*(math.cos(theta)-1))
  pin=axis(40+dx,-12.4+dz,-13.2,13.2,1).rotate((40,0,-12.4),(40,1,-12.4),-math.degrees(theta))
  print('motion',i,theta,length,'pin gap',pin.distance(support),flush=True)
 ar=cq.Compound.makeCompound([rocker,rocker.mirror('XZ'),roller,axis(51.65,-8.5,-13.2,13.2,1)]).rotate((40,0,-12.4),(40,1,-12.4),-math.degrees(theta))
 print('ground',place(ar).BoundingBox().zmin,'deck overlap',common(place(ar),plate.rotate((0,*H),(1,*H),math.degrees(v))),'frame',common(place(ar),deck(part,-12))+common(place(ar),deck(bridge,-12)),flush=True)
(root/'data.json').write_text(json.dumps([H,U,F,L,a,yz(52,3.5)]))
(root/'Palm.glb').write_bytes(glb(items))
asm=cq.Assembly(name='P14_1')
for n,q,t,_ in items:asm.add(q,name=n,color=cq.Color(.83,.03,.1,.62 if t==8 else 1) if t!=4 else cq.Color(.28,.32,.38) if n=='Bridge' or 'Body' in n or 'Bracket' in n else cq.Color(.72,.75,.78))
asm.save(str(root/'P14_1-A.step'))
print('STEP',cq.importers.importStep(str(root/'P14_1-A.step')).val().isValid())
