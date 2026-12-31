from palm import *
for sign in [-1,1]:
 for x,u in mounts:
  for radius,t,length in [(1.5,-15.5,16),(3.5,0,.5),(2.9,.5,1.7),(3.25,-14.4,2.4)]:
   model=deck(cq.Solid.makeCylinder(radius,length,(x*sign,u,t)),0)
   assert model.BoundingBox().zmin>0
   for n,q,_,_ in parts:
    assert common(model,q)<1e-5,(x*sign,u,n,t)
 print('Pads OK',sign,flush=True)
 for x,r,l in [(165.99,1.5,16),(182,2.9,1.7)]:
  bolt=deck(cq.Solid.makeCylinder(r,l,(x*sign,0,-10),(sign,0,0)),0)
  for n,q,_,_ in parts:
   assert common(bolt,q)<1e-5,(x,sign,n)
 print('M3x16 sides OK',sign,flush=True)
for sign in [-1,1]:
 r4=keyboard()
 for pos,r,l in [(181.25,2.5,2.5),(153.25,1.25,28)]:
  w=cq.Solid.makeCylinder(r,l,(sign*pos,py,pz),(sign,0,0))
  for n,q,_,_ in r4+parts:
   assert common(w,q)<1e-5,(n,sign,r)
 print('M2.5x28 OK',sign,flush=True)
