from palm import *
from PIL import Image, ImageDraw
scl=2.6
img=Image.new('RGB',(1000,1210),'#F2EFED')
canvas=ImageDraw.Draw(img)
def draw(v,col,k=1):
    canvas.polygon([(500+k*p.x*scl,yo-p.y*scl) for p in v.sample(.008)[0]],col)
def pattern(j):
    holes=[]
    if j==0:
        for x in [45+14.125*k for k in range(9)]:
            holes+=[(x,h*14.125,8) for h in range(-1 if x in [45,158] else -2,2 if x in [45,158] else 3)]
    if j==1:
        for y in [-36,-24,-12,0,12,24,36]:
            for x in range(59,144,12):
                holes.append((x,y,6.4))
    if j==2:
        for y in [-36,-24,-12,0,12,24,36]:
            for x in range(59,144,12):
                if abs(y)>=24 or x in [59,143]:holes.append((x,y,7))
    if j==3:
        for y in [-36,-18,0,18,36]:
            for x in [65,83,101,119,137]:holes.append((x,y,8))
    return [circle(*pt) for pt in holes]
for j in range(4):
    yo=150+300*j
    holes=pattern(j)
    print(j,len(holes),min(w.distance(pad) for w in holes))
    for plate0,color in [(b,'#b3babe'),(mate,'#5b6371')]:
        face=min(plate0.Faces(),key=lambda f:f.Center().z)
        draw(face.outerWire(),color)
        for w in face.innerWires():draw(w,'#F2EFED')
    for sgn in [-1,1]:
        draw(pad,'#c3213f',sgn)
        for w in holes+[circle(168.4,0,8)]:draw(w,'#F2EFED',sgn)
        for x,y in mounts:
            for r,col in [(8,'#770421'),(6.2,'#d6d5d4'),(2,'#4f5156')]:draw(circle(x,y,r),col,sgn)
img.save('.studio/grid.png')
