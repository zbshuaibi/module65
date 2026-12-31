s=open('../K65_P14/build.py').read().replace('H=yz(-39,-.5);U=yz(39,-.5);F=yz(39-math.sqrt(31.5**2-17**2),-17.5)','H=yz(-40,-10.5);U=yz(40,-10.5);F=yz(40-math.sqrt(31.5**2-8**2),-18.5)').replace('a=-.03345','a=-.03265')
def sub(a,b,r):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+r+s[j:]
sub('fork=p.trace','part=part.cut','''profiles={}
def stock(n,q,count):
 assert q.isValid() and len(q.Solids())==1,n
 profiles[n]=(q,count)
def sqnut(x,y,z,w,h,r):
 return sheet(box(x,y,w,w),[circle(x,y,2*r)],h).translate((0,0,z))
fork=p.trace((62,25),[(62,29,65,30,70,30),(99,30,116,34,134,34),(146,34,146,18,156,18),(178,18),(178,16),(181.85,16),(181.85,8),(178,8),(178,-8),(181.85,-8),(181.85,-16),(178,-16),(178,-18),(156,-18),(146,-18,146,-34,134,-34),(116,-34,99,-30,70,-30),(65,-30,62,-29,62,-25)])
window=rounded([(81,6),(134,23),(149,10),(149,-10),(134,-23),(81,-6)],5)
part=sheet(fork,[window]+[circle(73,u,3.4) for u in [-23,23]])
''')
sub('core=p.sym','add(\'Bridge\'', '''stock('02_Fork',part,2)
core=p.sym([(0,16),(20,16,24,30,48,30),(57,30),(61.8,30,61.8,28,61.8,24),(61.8,-24),(61.8,-28,61.8,-30,57,-30),(48,-30),(24,-30,20,-16,0,-16)])
bridge=sheet(core,[slot(0,0,11,4)]+[circle(x,u,3.4) for x in [-51,51] for u in [-23,23]])
for sign in [-1,1]:
 for u in [-6.4,6.4]:
  bridge=bridge.cut(sheet(box(sign*11,u,8.3,4.3))).cut(sheet(circle(sign*22,u,2.8)))
 bridge=bridge.cut(sheet(box(sign*44,0,27,34.4,2)))
stock('03_Bridge',bridge,1)
''')
s=s.replace('[-20.5,20.5]','[-23,23]').replace("  mount('Keeper'", "  stock('04_Link',keeper.translate((-62,-u,0)),4)\n  mount('Keeper'").replace("p.cyl(1.5,-20.1,10.5).fuse(cq.Solid.makeCone(1.5,3,1.5,(0,0,-9.6))).cut(p.hexagon(2,-9.15,1.2))","p.cyl(1.5,-20,12).fuse(p.cyl(3,-8,1)).cut(p.hexagon(2,-7.6,1))")
sub('holes=[','def rod(','''mounts=[(i*159.5,j*29.5) for i in [-1,1] for j in [-1,1]]
holes=[circle(sign*x,y,8) for sign in (1,-1) for x,y in p.positions()+[(168.4,0)] if not(abs(x-152.7)<.1 and abs(y)>30)]
blank=sheet(outline,holes+[circle(x,y,3.6) for x,y in mounts],8)
stock('01_PMMA8',blank,1)
for x,y in mounts:blank=blank.cut(cq.Solid.makeCone(1.8,3.1,1.3,(x,y,6.7)))
plate=deck(blank,-4.5)
add('Deck',plate,8)
lug=sheet(box(33.5,-10.5,25,12,1.5),[circle(40,-10.5,3.3)])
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
for v in [circle(*H,3.3),circle(*F,2.3),slot((U[0]+rot(U,a)[0])/2,(U[1]+rot(U,a)[1])/2,5.35,2.45,89.06)]:
 rail=rail.cut(sheet(v))
stock('06_Rail',rail,2)
''')
sub(" put('Pivot',"," put('Sleeve'", """ put('Pivot',shaft(157.5,H,1.5,26).fuse(shaft(183.5,H,2.8,1.6)))
 put('FrontCap',shaft(155,H,2.75,2.5).cut(shaft(155,H,1.55,2.5)))
 put('NoseShim',shaft(161.5,H,2.5,16).cut(shaft(161.5,H,1.65,16)))
 for pt,tag,cap,x in [(U,'RearPin','RearCap',155),(F,'Lower','FootCap',175)]:
  put(tag,shaft(x,pt,1,188.5-x).fuse(shaft(188.5,pt,2,1.6)))
  put(cap,shaft(x,pt,1.95,1.6).cut(shaft(x,pt,1.05,1.6)))
  put(tag+'Spacer0',shaft(182,pt,1.85,2.5).cut(shaft(182,pt,1.08,2.5)))
 put('RearPinSpacer1',shaft(161.5,U,1.6,16).cut(shaft(161.5,U,1.1,16)))
""")
s=s.replace("l=lug if y>0","l=lug if y>0").replace('circle(40,-10.5,3.3)','circle(40,-10.5,3.3)')
sub(' support=face',' pts=[',""" sw=rounded([(1,-12),(30,-12),(32,-8.6),(44.5,-8.6),(44.5,-16.1),(30,-16.1),(27,-21.3),(2,-21.3)],1)
 flat=sheet(sw,[circle(5,-17.5,2.2),circle(10.5,-18.5,2.2),circle(40,-13.6,2.2)])
 flat=flat.fuse(sheet(box(11,-10.1,8,4.2))).cut(sheet(box(22,-14.4,2.9,8.2))).cut(sheet(box(22,-16.6,5.3,2.25))).clean()
 stock('07_Support',flat,4)
 support=face(flat,-6.4)
 emit('Bracket0',support);emit('Bracket1',support.mirror('XZ'))
 for j,u in enumerate([-6.4,6.4]):
  emit('TabBolt'+str(j),p.cyl(1.25,-18,10).fuse(p.cyl(2.5,-8,1.25)).translate((22,u,0)))
  emit('TabNut'+str(j),sqnut(22,u,-17.6,5,2,1.3))
""")
s=s.replace('circle(5,-17.5','circle(4.5,-18').replace('10.5,-18.5','10.5,-19').replace('27,-21.3),(2,-21.3','27,-22),(1,-22')
s=s.replace('[(42.4,-10.5),(48,-10),(43,-15.8)],1.15','[(43,-10.7),(47.4,-10.2),(43.6,-14.6)],1.05').replace(' rocker=face(rocker,11.2)'," stock('08_Rocker',rocker,4)\n rocker=face(rocker,11.2)")
s=s.replace("4.5,-18,-7.8,7.8","4.5,-18,-8.4,8.4")
sub('  emit(tag,axis',' for n,q in elements:',"""  length=20 if tag=='Foot' else 30
  emit(tag,axis(x,z,lo,lo+length,1).fuse(axis(x,z,lo-1.5,lo,1.9)))
  emit(tag+'Nut',axis(x,z,hi,hi+1.6,2).cut(axis(x,z,hi,hi+1.6,1.05)))
  if tag in ['Foot','End']:
   for kk in [-1,1]:
    sp=axis(x,z,2.1,4.2,1.65).cut(axis(x,z,2,4.3,1.1))
    emit(tag+'Space'+str(int(kk>0)),sp if kk==1 else sp.mirror('XZ'))
""")
s=s.replace('target=-4.5-4/math.cos(v)+41','target=-10.5+2/math.cos(v)+42').replace('P14-A','P14_1-A').replace("name='P14'","name='P14_1'")
open('build.py','w').write(s)
