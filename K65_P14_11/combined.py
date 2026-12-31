exec(open('build.py').read().split('for i in [0,.5,1]:')[0])
# Visual envelopes only. Use existing knurl outline.
src=(root.parent/'K65_Palm_P10/palm.py').read_text()
exec(src[src.index('teeth=['):src.index('cap=core')])
def hardware(tag,o):items.append(('R4_'+tag,o,4,[0]*3))
for tag,x,y,z,radius in [('Front',182.3,p.py,p.pz,1.30),('Back',177.25,.667,25.142,1.49)]:
 for kind,o in [('Hub',core),('Knurl',rim),('Pin',cq.Solid.makeCylinder(radius,x-153.3,(0,0,0),(-1,0,0)))]:
  o=o.translate((x,y,z))
  hardware(tag+kind+'R',o);hardware(tag+kind+'L',o.mirror('YZ'))
ref=p.keyboard()
for j,w in enumerate(max(ref[1][1].Faces(),key=lambda f:f.Area()).innerWires()):
 b=w.BoundingBox()
 if not 2.4<b.xlen<2.6 or b.ylen>2.6:continue
 x,y,_=b.center.toTuple()
 bottom=abs(x)<35
 z=8 if bottom else 12
 head=p.cyl(2.12,-1.45,1.45).cut(p.hexagon(1.5,-1.55,1))
 if not bottom:head=head.mirror('XY')
 hardware('Socket'+str(j),head.translate((x,y,z)))
 hardware('Stem'+str(j),p.cyl(1.16,8 if bottom else .2,11.7 if bottom else 11.8).translate((x,y,0)))
(root/'K65_with_Palm.glb').write_bytes(glb(items+ref))
