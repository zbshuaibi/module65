"""65% keyboard enclosure concept. Units: mm. Run with Python + CadQuery."""
import cadquery as cq
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
CUT = OUT / "cutting"
CUT.mkdir(exist_ok=True)

def poly(points):
    return cq.Workplane("XY").polyline(points).close().val()

def chamfer_rect(w, h, c=3):
    a,b=w/2,h/2
    return poly([(-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),
                 (a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c)])

def rect(w,h):
    return cq.Workplane("XY").rect(w,h).val()

def circle(x,y,d):
    return cq.Workplane("XY").center(x,y).circle(d/2).val()

def slot(x,y,length,width,angle=0):
    return cq.Workplane("XY").center(x,y).slot2D(length,width,angle).val()

def plate(outer, holes, thickness):
    return cq.Solid.extrudeLinear(outer, holes, cq.Vector(0,0,thickness))

def cutfile(name, outer, holes, thickness):
    # Export planar geometry at Z=0 for 1:1 cutting.
    face = cq.Face.makeFromWires(outer, holes)
    cq.exporters.export(face, str(CUT / (name + ".dxf")), exportType="DXF")

W,D=325,125
fasteners=[(x,y) for x in (-155,0,155) for y in (-56,56)]
mount_holes=[circle(x,y,3.4) for x,y in fasteners]
xmount=[(x,y) for x in (-120,120) for y in (-25.5,25.5)]
base_outer=chamfer_rect(W,D)
base_holes=mount_holes+[circle(x,y,3.4) for x,y in xmount]
base_holes += [circle(x,y,20) for x in (-92,92) for y in (-30,30)]
base_holes += [circle(x,0,16) for x in (-65,65)]
base=plate(base_outer,base_holes,5)
cutfile("01_base_acrylic_5",base_outer,base_holes,5)

ring_outer=chamfer_rect(W,D)
ring_holes=[rect(299,99)]+mount_holes
ring=plate(ring_outer,ring_holes,5)
cutfile("02_spacer_acrylic_5_x2",ring_outer,ring_holes,5)
# Middle spacer has four additional edge drillings, made after cutting.
middle=plate(ring_outer,ring_holes,5).translate((0,0,10))
for y in (-35,35):
    drill=cq.Solid.makeCylinder(1.7,330,cq.Vector(-165,y,12.5),cq.Vector(1,0,0))
    middle=middle.cut(drill)
cutfile("03_spacer_edge_drill_acrylic_5_x1",ring_outer,ring_holes,5)

top_outer=chamfer_rect(W,D)
top_holes=[rect(299,99)]+mount_holes
top_holes += [slot(x,y,7,1.8) for x in (-155.8,155.8) for y in range(-39,40,6)]
top=plate(top_outer,top_holes,4).translate((0,0,20))
cutfile("04_top_frame_acrylic_4",top_outer,top_holes,4)

# Flat aluminum X brace. The central slots are decorative ventilation.
angle=math.degrees(math.atan2(25.5,120))
bar=cq.Workplane("XY").rect(295,18).extrude(3).val()
brace=bar.rotate((0,0,0),(0,0,1),angle).fuse(
    bar.rotate((0,0,0),(0,0,1),-angle)).clean()
for x,y in xmount:
    brace=brace.cut(cq.Solid.makeCylinder(1.7,3,cq.Vector(x,y,0)))
for x in range(-9,10,3):
    cutter=cq.Workplane("XY").center(x,0).slot2D(12,1.5,90).extrude(3).val()
    brace=brace.cut(cutter)
# Export flat brace outline and holes from its bottom face.
bottom_face=min(brace.Faces(),key=lambda f:f.Center().z)
cq.exporters.export(bottom_face,str(CUT/"05_cross_brace_aluminum_3.dxf"),exportType="DXF")
brace=brace.translate((0,0,5))

# End cheeks are flat laser-cut aluminum. Local X maps to global Y,
# local Y to global Z, and local Z to global X.
cheek_outer=poly([(-60,1),(-57,-1),(48,-1),(57,3),(60,8),
                   (60,19),(56,22),(-54,22),(-60,17)])
cheek_holes=[circle(y,12.5,3.4) for y in (-35,35)]
cheek_holes += [slot(-49,z,12,1.8) for z in (5,9,13)]
cheek=plate(cheek_outer,cheek_holes,3)
cutfile("06_end_cheek_aluminum_3_x2",cheek_outer,cheek_holes,3)
def orient_cheek(shape,x):
    return shape.rotate((0,0,0),(1,1,1),120).translate((x,0,0))
right=orient_cheek(cheek,162.5)
left=orient_cheek(cheek,-165.5)

assembly=cq.Assembly(name="65pct_keyboard_case")
acrylic=cq.Color(0.87,0.025,0.08,0.55)
aluminum=cq.Color(0.72,0.75,0.79)
parts=[("base",base,acrylic),("spacer_lower",ring.translate((0,0,5)),acrylic),
       ("spacer_drilled",middle,acrylic),("spacer_upper",ring.translate((0,0,15)),acrylic),
       ("top_frame",top,acrylic),("cross_brace",brace,aluminum),
       ("end_right",right,aluminum),("end_left",left,aluminum)]
for name,shape,color in parts:
    if not shape.isValid():
        raise ValueError("Invalid part: "+name)
    assembly.add(shape,name=name,color=color)
assembly.save(str(OUT/"65pct_case.step"))
compound=cq.Compound.makeCompound([s for _,s,_ in parts])
cq.exporters.export(compound,str(OUT/"65pct_case.stl"),tolerance=0.12,angularTolerance=0.15)
print("Exported",len(parts),"parts; bounding box",compound.BoundingBox().xlen,compound.BoundingBox().ylen,compound.BoundingBox().zlen)
