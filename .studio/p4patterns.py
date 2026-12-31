from palm import *
exec(open('.studio/p4motifs.py').read())
from PIL import Image,ImageDraw
scl=2.6
img=Image.new('RGB',(1000,1210),'#F2EFED')
canvas=ImageDraw.Draw(img)
def draw(v,col,k=1):
    canvas.polygon([(500+k*p.x*scl,yo-p.y*scl) for p in v.sample(.008)[0]],col)
for j,fn in enumerate([aviation,dots,fan,pulse]):
    yo=150+300*j
    holes=fn()
    print(fn.__name__,'spacing',round(min(v.distance(u) for i,u in enumerate(holes) for v in holes[:i]),2),
     'frame',round(min(cq.Solid.extrudeLinear(v,[],(0,0,4)).distance(b) for v in holes),2),
     'edge',round(min(v.distance(pad) for v in holes),2),
     'cbore',round(min(v.distance(circle(x,y,8)) for v in holes for x,y in mounts),2))
    for sgn in [-1,1]:
        draw(frame,'#b3babe' if sgn==1 else '#5b6371',sgn)
    for plate0,color in [(b,'#b3babe'),(mate,'#5b6371')]:
        face=min(plate0.Faces(),key=lambda f:f.Center().z)
        draw(face.outerWire(),color)
        for w in face.innerWires():draw(w,'#F2EFED')
    for sgn in [-1,1]:
        draw(pad,'#c3213f',sgn)
        for w in holes+vents(1)+[nut]:draw(w,'#F2EFED',sgn)
        for x,y in mounts:
            for r,col in [(8,'#770421'),(6.2,'#d6d5d4'),(2,'#4f5156')]:draw(circle(x,y,r),col,sgn)
img.save('.studio/pat.png')
