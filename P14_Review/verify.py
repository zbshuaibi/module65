exec(open('audit.py').read().split('def clashes')[0])
O=dict(zip(D,step.Solids()))
def local(o):return o.translate((0,-p.Y,-p.Z)).rotate((0,0,0),(1,0,0),-p.deg)
for n in ['RCPivot','RCContact','LCPivot','LCContact']:
 v=O['Bridge'].intersect(O[n])
 print(n,v.Volume(),len(v.Solids()),[[round(a,4) for a in bounds(local(k))] for k in v.Solids()])
for n in ['RCBracket0','RCBracket1']:
 for m in ['RCTab110','RCTab111','RCTab310','RCTab311']:
  if O[m].distance(O[n])<1e-4:print(n,m,'touch',O[m].distance(O[n]),'slot clearance',O[m].distance(O['Bridge']))
phi=math.radians(97.65)
mid=[(u+v)/2 for u,v in zip(U,rot(U,a))]
def margin(t):
 y,z=[u-v for u,v in zip(rot(U,t),mid)]
 return .15-math.hypot(max(0,abs(y*math.cos(phi)+z*math.sin(phi))-1.41),z*math.cos(phi)-y*math.sin(phi))
for ang in [-.05,.02]:
 l,h=0,ang
 for i in range(40):
  t=(l+h)/2
  if margin(t)<0:h=t
  else:l=t
 print('stop angle',t,'relative travel',yz(52,3.5)[1]-rot(yz(52,3.5),t)[1],'length',math.dist(F,rot(U,t)))
print('slot min',min(margin(a*i/1000) for i in range(1001)))
print('bore centre depth',158.0+math.sqrt(19.5**2-(39-28)**2)-156)
