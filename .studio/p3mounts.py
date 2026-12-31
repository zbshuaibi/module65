from palm import *
from PIL import Image,ImageFont,ImageDraw
folder=Path('K65_Palm_P3_Cut')
k=2
pic=Image.new("RGB",(1240*k,870*k),"#f7f6f2")
w=ImageDraw.Draw(pic)
black='#20252c'; red='#b2183e';gray='#586270';silver='#a1aab3';teal='#006566';white='#ffffff'
def xy(x,y):return (int(x*k),int(y*k))
def txt(x,y,v,size=20,col=black,bold=False):
 font=ImageFont.truetype('/System/Library/Fonts/STHeiti '+('Medium' if bold else 'Light')+'.ttc',size*k)
 w.text(xy(x,y),v,font=font,fill=col)
def line(p,q,cl=gray,weight=1):w.line([xy(*p),xy(*q)],fill=cl,width=weight*k)
def rect(x,y,X,Y,cl):w.rectangle([xy(x,y),xy(X,Y)],cl)
def dot(x,y,r,cl):w.ellipse([xy(x-r,y-r),xy(x+r,y+r)],fill=cl)
txt(53,26,'K65   /   P3      托面固定孔位与装配剖面',31,black,True)
txt(935,35,'01    上方为键盘侧    /    mm',17,gray)
line((53,86),(1188,86),'#c3c3c3')
scale=3.1
def view(x,y):return (620+x*scale,286-y*scale)
for obj,cl in [(b,silver),(mate,'#536170'),(a,'#c73d54'),(left,'#c73d54')]:
 face=min(obj.Faces(),key=lambda j:j.Center().z)
 for loop,color in [(face.outerWire(),cl)]+[(i,'#f7f6f2') for i in face.innerWires()]:
  w.polygon([xy(*view(v.x,v.y)) for v in loop.sample(.012)[0]],fill=color)
for sg in [-1,1]:
 for x,y in mounts:
  xx,yy=view(x*sg,y)
  for r,cl in [(16,'white'),(13,teal),(6,'white')]:dot(xx,yy,r,cl)
for x in [310,930]:
 txt(x-65,273,'M3 × 16   × 4',21,white,True)
dot(70,483,12,teal);dot(70,483,5,white)
txt(94,471,'绿色圆环标出 8 个固定孔。两层都是 Ø3.5 通孔，螺丝从上往下装。',21,teal,True)
line((53,518),(1188,518),'#c3c3c3')
txt(55,539,'02    单个固定点',22,black,True)
cx=211;top=633;sc=11
def piece(a0,b0,c0,d0,color):
 rect(cx+a0*sc,top+b0*sc,cx+c0*sc,top+d0*sc,color)
for sg in [-1,1]:
 for t0,end,inner,outer,cl in [(0,8,1.75,11,'#db526a'),(8.1,12,1.75,11,silver),(-.5,0,1.6,3.5,teal),(12.1,14.4,1.5,2.75,gray)]:
  x1,x2=sorted([sg*inner,sg*outer]);piece(x1,t0,x2,end,cl)
piece(-1.5,-.5,1.5,15.5,black)
w.rounded_rectangle([xy(cx-31,top-24),xy(cx+31,top-6)],radius=6*k,fill=black)
for yy in range(top+133,top+169,5):line((cx-16,yy),(cx+16,yy-3),silver,1)
for x,y,yt,label in [(245,614,577,'M3 × 16 低头螺丝'),(252,630,611,'平垫圈  Ø3.2 × Ø7 × 0.5'),(334,673,660,'透红亚克力  8 mm'),(334,743,728,'铝合金半桥  4 mm'),(245,780,774,'M3 六角螺母  厚约 2.4 mm')]:
 line((x,y),(367,yt+12));line((367,yt+12),(390,yt+12));txt(400,yt,label,18)
line((707,545),(707,813),'#c3c3c3')
txt(744,541,'03    装配提醒',22,black,True)
for j,l in enumerate(['先把两片铝桥和中央支脚锁好。','左、右托面分别对孔，每片穿 4 颗螺丝。','先全部带上螺母，再对角逐步拧紧。','贴合后停止，避免压裂亚克力。','图纸没有沉头槽。按 1.7 mm 头高计算，','装上 0.5 mm 平垫后约高出托面 2.2 mm。']):
 txt(744,587+j*36,l,18,red if j>=4 else gray)
txt(55,831,'仅示意托面固定。螺纹和棱边简化，切割以 DXF 为准。',15,gray)
pic.resize((1240,870),Image.Resampling.LANCZOS).save(folder/'Mounting.png')
