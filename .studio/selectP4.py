from pathlib import Path
p=Path('K65_Palm_P4/palm.py')
s=p.read_text()
s=s[:s.index('# All decorative')]+'''# Uniform 13.2 mm grid. The service port at x=168.4 is also the 10th centre hole.
pitch=13.2
def positions():
    return [(168.4-pitch*(9-i),pitch*j) for j in range(-2,3)
            for i in (range(1,8) if abs(j)==2 else range(9))]
''' +s[s.index('def finish(blank)'):]
s=s.replace('crest=grid(0)','crest=[circle(x,y,8) for x,y in positions()]')
s=s[:s.index('def alternate(')]+s[s.index('# The bridge uses'):]
p.write_text(s)
p=Path('K65_Palm_P4/output.py')
s='\n'.join(l for l in p.read_text().splitlines() if 'ViewerData' not in l)
p.write_text(s+'\n')
p=Path('K65_Palm_P4/verify_pads.py')
s=p.read_text()
s="""from palm import *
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
"""+s[s.index("print('Recess of"):]
p.write_text(s)
