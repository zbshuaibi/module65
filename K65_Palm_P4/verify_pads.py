from palm import *
from collections import Counter
points=positions()+[(168.4,0)]
counts=[sum(abs(y-pitch*j)<1e-6 for x,y in points) for j in [2,1,0,-1,-2]]
assert counts==[7,9,10,9,7]
print('Per wing grid: ',counts,'D8 pitch',pitch)
bores=[circle(x,y,8) for x,y in mounts]
group=crest+[nut]
web=min(v.distance(w) for k,v in enumerate(group) for w in group[:k])
border=min(v.distance(pad) for v in group+bores)
inner=min(v.distance(pad) for v in crest)
gap=min(v.distance(w) for v in bores for w in group)
print('Round grid minimum web',web,'outer border',border,'inner waist',inner,'to mounting seats',gap,flush=True)
assert abs(web-5.2)<1.e-5 and border>5.09 and inner>6.59 and gap>6.54
for side,shape in [(1,a),(-1,left)]:
    assert shape.isValid()
    for x,y in mounts:
        for rad,z,h in [(4.,5.4,2.6),(1.75,0,8)]:
            assert common(shape,cq.Solid.makeCylinder(rad,h,(side*x,y,z)))<1e-5
    assert not common(shape,cq.Solid.makeCylinder(4,8,(side*168.4,0,0)))
    bottom=min(shape.Faces(),key=lambda f:f.Center().z)
    top=max(shape.Faces(),key=lambda f:f.Center().z)
    assert len(bottom.innerWires())==46 and len(top.innerWires())==46
    print('Top and bottom checked. 42 round openings + 4 screw stations.')
print('Mounts: D3.5 through, D8 depth 2.6 top only, 5.4 remaining',flush=True)
print('Recess of top metal face',-bolt.BoundingBox().zmax)
assert bolt.BoundingBox().zmax<-.39
for name,shape,_,_ in parts[9:]:
    assert shape.BoundingBox().zmin>0
print('Fastener ground clearance',min(q.BoundingBox().zmin for n,q,t,o in parts[9:]))
# Nut recedes into deck. A 6.6 across-corners envelope with thickness up to 2.8 can clear the round service opening.
assert math.hypot(3.3,1.4+.1)<4
