s=open('../K65_P12/build.py').read().replace('5.5,0,-18','4.5,0,-18')
s=s[:s.index(' support=')]+''' support=face(sheet(rounded([(1,-12),(44,-12),(44,-16.5),(17,-16.5),(13,-23),(7,-23),(1,-21)],1.2),[circle(4.5,-18,2.2),circle(10.5,-20,2.2),circle(40,-13.6,2.2),slot(26,-14.25,15,1.8)]),-5.8)
''' +s[s.index(" emit('Bracket'"):]
s=s[:s.index(' rocker=')]+''' pts=[(36,-18),(39,-10.4),(50.65,-7.5),(42,-20)]
 rocker=sheet(p.poly(pts)).fuse(*[bar(*pts[i-1],*pts[i],6) for i in range(4)]).clean()
 cutout=rounded([(42,-10.4),(49,-8.65),(43,-17.15)],1.25)
 rocker=rocker.cut(sheet(cutout))
 for x,z in [(36,-18),(42,-20),(40,-13.6)]:rocker=rocker.cut(sheet(circle(x,z,2.2)))
 rocker=face(rocker,6.5)
''' +s[s.index(" emit('Rocker'"):]
s=s.replace('(5.5,-18,-7.8','(4.5,-18,-7.8').replace('(37,-13.6,-7.8','(40,-13.6,-7.8').replace('(37,-18,-2','(36,-18,-2')
s=s[:s.index('for i in [0,.5,1]')]+'''for i in [0,.5,1]:
 v=a*i
 target=-.5-7/math.cos(v)+45.5*math.tan(v)
 theta=math.asin((target+13.6)/math.hypot(10.65,6.1))-math.atan2(6.1,10.65)
 for dx,dz in [(-4,-4.4),(2,-6.4)]:
  length=math.hypot(31.5+dx*(math.cos(theta)-1)-dz*math.sin(theta),dx*math.sin(theta)+dz*(math.cos(theta)-1))
  print('motion',i,theta,length,flush=True)
 ar=rocker.rotate((40,0,-13.6),(40,1,-13.6),-math.degrees(theta))
 print('ground',place(ar).BoundingBox().zmin,'deck overlap',common(place(ar),plate.rotate((0,*H),(1,*H),math.degrees(v))),'frame',common(place(ar),deck(part,-12))+common(place(ar),deck(bridge,-12)),flush=True)
(root/'Palm.glb').write_bytes(glb(items))
'''
open('build.py','w').write(s)
