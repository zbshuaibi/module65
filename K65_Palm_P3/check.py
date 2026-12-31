"""Conservative collision checks for the three translational stages, in both directions."""
from palm import *
kb=keyboard()
R4=[item[1] for item in kb]
for v in [q for n,q,t,o in parts]:assert v.BoundingBox().zmin>=-1.e-6
# Plates A/B can only move away from the keyboard along -Y and/or rise.
# Bound the front-most 4 end webs by an X half-space and the rest by Y.
for n,q,*_ in parts[:2]+parts[6:]:
    for j,obj in enumerate(R4):
        b1,b2=q.BoundingBox(),obj.BoundingBox()
        if b1.ymax<b2.ymin:continue
        region=cq.Solid.makeBox(b2.xlen,400,200,(b2.xmin,b2.ymin,-40))
        print('front clearance',n,j,q.distance(region))
        assert not common(q,region)
# Each side runner is beyond all R4 parts except the 8 mm top.
assert max(max(abs(n.BoundingBox().xmin),abs(n.BoundingBox().xmax)) for n in R4[:-1])<178
# In the runner's X band the front edge of the top is recessed to -67.197.
# Bound the top by the space above its oblique underside, extending to y=-77.63.
# Also verify that bound against the actual keyboard using a local slab.
angle=math.radians(6.079289307278272)
def height(y):return 28.15332+math.tan(angle)*(y+76.77566)-.001
L=-77.63;R=30
for x in (-182,178):
    low=poly([(L,-10),(R,-10),(R,height(R)),(L,height(L))])
    lower=along(cq.Solid.extrudeLinear(low,[],(0,0,4)),x)
    front=cq.Solid.makeBox(4,110,120,(x,L-110,-30))
    assert not common(lower,R4[-1]) and not common(front,R4[-1])
# Approach at desk height. The lowest red underside within these X bands.
height0=height(L)-d.BoundingBox().ymax
print('underlip at rest >=',height0);assert height0>.25
# All lifted positions are bounded by moving from local y-14 to y.
# Largest obstruction is the plane translated by +14 toward the tip.
restriction=poly([(L,height(L)-lift),(L+slide,height(L)-lift),(R,height(R-slide)-lift),(R,100),(L,100)])
stop=cq.Solid.extrudeLinear(restriction,[],(0,0,4))
print('elevated swept plane lower bound',d.distance(stop))
assert d.distance(stop)>.1
# Exact swept 5 mm cylindrical boss relative to the 2D hook plate.
for label,shape in [('drop',slot(py,pz-lift/2,lift+pin,pin,90)),('slide',slot(py+slide/2,pz-lift,slide+pin,pin))]:
    sweep=cq.Solid.extrudeLinear(shape,[],(0,0,4))
    print(label,'minimum slot clearance',d.distance(sweep))
    assert d.distance(sweep)>.25
assert nose<py+slide-pin/2
# With the rest down, straight extraction meets the retaining wall.
assert common(d,cq.Solid.makeCylinder(pin/2,4,(py+3,pz,0)))>1
print('straight pull blocked; seated engagement across X',181.25-178)
# Check two assumed side pin centre lines through the complete R4 end stacks.
for x in (-178,152):
    pinTool=cq.Solid.makeCylinder(1.25,26,(x,py,pz),(1,0,0))
    assert all(not common(pinTool,z) for z in R4)
for i in [-1,1]:
    # screw path through nut pocket, side and base
    bolt=deck(cq.Solid.makeCylinder(1.5,17,(i*165,0,-10),(i,0,0)),0)
    assert all(not common(bolt,q) for n,q,*_ in parts)
    for x,u in mounts:
        bolt=deck(cq.Solid.makeCylinder(1.5,17,(i*x,u,-15)),0)
        assert all(not common(bolt,q) for n,q,*_ in parts)
print('M2.5 end and M3 panel shank paths verified')


for u in [-21.5,21.5]:
    bolt=deck(cq.Solid.makeCylinder(1.5,12,(0,u,-20)),0)
    assert all(not common(bolt,q) for n,q,*_ in parts)
    bolt_head=deck(cq.Solid.makeCylinder(3,2,(0,u,-8)),0)
    assert all(not common(bolt_head,q) for n,q,*_ in parts)
for q in (a,left):
    sign=1 if q==a else -1
    zone=cq.Solid.makeBox(96,48,8,(sign*100-48,-26,0))
    assert abs(zone.Volume()-zone.intersect(q).Volume())<.005
print('Unbroken pad area each side >= 96 x 48 mm.')
print('Central foot stand-off',f0.BoundingBox().ymin)
print('Both bridge halves: minimum gap',b.distance(mate))
assert .39<b.distance(mate)<.41
# Extruded plates are constant through their thickness, so if the XY projections
# are disjoint the whole normal insertion stroke is clear.
assert not common(b,mate)
for dx in [.39,.41,1]:
    V=common(b.translate((dx,0,0)),mate)
    print('Pull apart by',dx,'without keel, overlap mm3',V)
    assert (V>1.e-6)==(dx>.4)
print('Keel tab pair insertion checked using the full tab depth.')
tabs=[deck(cq.Solid.makeBox(4,6,4,(-2,u-3,-12)),0) for u in [-31.5,31.5]]
assert all(not common(t,p) for t in tabs for p in [deck(b,-12),deck(mate,-12)])
for v in crest:
    tool=cq.Solid.extrudeLinear(v,[],(0,0,4))
    assert tool.distance(b)>1,tool.distance(b)
print('Both sets of 14 vents open directly through.')
print('Minimum edge ligament at bridge fixing holes',min(frame.distance(v) for v in fix(1)+[circle(0,21.5,3.5)]))
assert min(frame.distance(v) for v in fix(1)+[circle(0,21.5,3.5)])>3
assert all(v.distance(w)>2 for j,v in enumerate(crest) for w in crest[:j])
print('Minimum vent to bridge gap',min(cq.Solid.extrudeLinear(v,[],(0,0,4)).distance(b) for v in crest))
