exec(open('../P14_Freeze/check.py').read().split('print(len(items)')[0])
import zipfile,itertools
assert zipfile.ZipFile('../P14_Freeze/P14-original.zip').read('P14-A.step')==(src/'P14-A.step').read_bytes()
D={n:o for n,o,*_ in items}
print('valid',step.isValid(),len(step.Solids()),len(items),max(abs(o.Volume()-k.Volume()) for (n,o,*_),k in zip(items,step.Solids())),flush=True)
def clashes(d,stage,skip=None):
 bb={n:bounds(o) for n,o in d.items()}
 cnt=0
 for n,m in itertools.combinations(d,2):
  if skip and skip(n,m):continue
  b,c=bb[n],bb[m]
  if any(min(b[i+3],c[i+3])-max(b[i],c[i])<1e-6 for i in range(3)):continue
  cnt+=1
  vol=d[n].intersect(d[m]).Volume()
  if vol>1e-5:print('OVERLAP',stage,n,m,round(vol,6),flush=True)
 print('checks',stage,cnt,flush=True)
clashes(D,'A0')
for n in ['RCBracket0','RCRocker0','Bridge','RRail','RFork']:
 o=D[n]; f=max(o.Faces(),key=lambda f:f.Area())
 ws=f.Wires()
 print(n,'thinnest',sorted([(x.distance(y),[tuple(round(v,2) for v in w.Center().toTuple()) for w in [x,y]]) for x,y in itertools.combinations(ws,2)])[:3],flush=True)
for n in ['RCTab110','RCBracket0','RCPivot','RCFoot','RCEnd','RCContact','RRearPin','RPivot','RLower']:
 print(n,bounds(D[n]),flush=True)
def state(v,B):
 out={n:o for n,o in D.items() if n[0]!='L'}
 V=rot(U,v);l=math.dist(F,V)
 t=math.asin((-4.5-4/math.cos(v)+41*math.tan(v)+13.6)/math.hypot(11.65,5.1))-math.atan2(5.1,11.65)
 dx,dz=(2,-5.4) if B else (-4,-4.4)
 x=31.5+dx*(math.cos(t)-1)-dz*math.sin(t);z=dx*math.sin(t)+dz*(math.cos(t)-1)
 dl=math.hypot(x,z)-31.5
 pt=(4.5+6*B,*yz(0,-18-B))
 def twist(q,center,ang):return q.rotate(center,(center[0],center[1]+p.c,center[2]+p.s),-math.degrees(ang))
 for n,o in list(out.items()):
  k=n[1:]
  if n=='Deck' or k in ['RearPin','RearCap','RearPinSpacer0']:out[n]=o.rotate((0,*H),(1,*H),math.degrees(v))
  if k in [s+'0' for s,q in elements]:
   if k in ['RearEye0','Ram0']:o=o.translate((0,(l-L)*math.cos(angle(U)),(l-L)*math.sin(angle(U))))
   out[n]=o.rotate((0,*F),(1,*F),math.degrees(angle(V)-angle(U)))
  if k.startswith(('CRocker','CContact','CSpacer','CRoller')):out[n]=twist(o,(40,*yz(0,-13.6)),t)
  if k in ['C'+s for s,q in elements]+['CEnd','CFoot']:
   o=o.translate((6*B+ (dl if k in ['CEnd','CRam','CRearEye'] else 0),p.s*B,-p.c*B))
   out[n]=twist(o,pt,math.atan2(z,x))
 return out
for b in (0,1):
 for i in ([.25,.5,.75,1] if b==0 else [0,.25,.5,.75,1]):
  d=state(a*i,b)
  def skip(n,m):
   ns=[n,m]
   if b:return not any(e.startswith('RC') for e in ns)
   return not any(e.startswith(('RC','RRear','RRam','RBody','RBand','RSeal','RGuide','RSeat','REye','RNeck','Deck')) for e in ns)
  clashes(d,(b,i),skip)
  print('dist',b,i,*[(n,m,round(d[n].distance(d[m]),5)) for n,m in [('RRail','RRearPin'),('Deck','RCContact'),('Deck','RCRocker0'),('RCBracket0','RCEnd'),('RCEye','RCBracket0'),('RCRoller','Deck'),('RCContact','Bridge')]],flush=True)
