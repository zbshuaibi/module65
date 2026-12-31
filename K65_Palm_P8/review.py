from output import *
import base64,re
out=root/'Review'
extra=[]
for sign in [-1,1]:
 # Rotate Z onto X; the nut bears against the outer slot shoulder at x=169.9
 def axial(q,x):
  return hand(deck(q.rotate((0,0,0),(0,1,0),90).translate((x,0,0)),-10),sign)
 nut0=hexagon(5.5,-2.4,2.4).cut(cyl(1.51,-2.5,2.6)).Solids()[0]
 screw=axial(cyl(1.5,-16,16).fuse(cyl(2.9,0,1.7)).cut(hexagon(2,.62,1.2)).Solids()[0],182)
 nn=axial(nut0,169.9)
 group=[('Side_M3x16_'+str(sign),screw,0,(28*sign,0,0)),('Side_Nut_'+str(sign),nn,0,(0,-4,24))]
 for n,q,*_ in group:
  for k,o,*_ in parts+keyboard()+extra:
   assert common(q,o)<1e-6,(n,k)
  print(n,'pad clearance',min(q.distance(parts[j][1]) for j in [0,6]),'base gap',q.distance(parts[1][1]),'hook gap',q.distance(parts[2 if sign<0 else 3][1]),flush=True)
  extra.append(next(v for v in group if v[0]==n))
 for ang in range(0,61,5):
  test=axial(nut0.rotate((0,0,0),(0,0,1),ang),169.9)
  assert common(test,b if False else parts[1][1])<1e-6 and common(test,parts[6 if sign<0 else 0][1])<1e-6
 print('nut can spin',sign,flush=True)
root=out; import palm; palm.root=out; save([v for v in parts if not v[0].startswith('GB834')]+extra,'P8_joint')
