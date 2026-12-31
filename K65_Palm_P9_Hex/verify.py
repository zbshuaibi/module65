from output import *
for i in (35,37,39,41):
 n,q,*_=parts[i]
 sign=1 if i>=39 else -1
 u=-10 if i in (35,39) else 10
 pad=parts[0 if sign==1 else 6][1]
 # swept prism for drop-in assembly before adding acrylic and screws
 sweep=hand(deck(cq.Solid.makeBox(2.4,5.5,14,(167.2,u-2.75,-4)),-10),sign)
 assert common(sweep,parts[1][1])<1e-7 and common(sweep,parts[2 if sign<0 else 3][1])<1e-7
 print(n,q.distance(pad),q.distance(parts[1][1]))
 assert q.distance(pad)>.2 and q.distance(parts[1][1])<1e-5
 for angle in (-6,6):
  test=hand(deck(side_hex.rotate((0,0,0),(1,0,0),angle).translate((169.9,u,0)),-10),sign)
  assert common(test,parts[1][1])>1e-5
print('fit and rotation stop OK')
