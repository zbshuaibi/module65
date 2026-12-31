from palm import *
from PIL import Image,ImageFont,ImageDraw
folder=Path('K65_Palm_P4_Cut')
k=2
pic=Image.new("RGB",(1240*k,958*k),"#f7f6f2")
w=ImageDraw.Draw(pic)
black='#20252c'; red='#b2183e';gray='#586270';silver='#a1aab3';teal='#006566';white='#ffffff'
def xy(x,y):return (int(x*k),int(y*k))
def txt(x,y,v,size=20,col=black,bold=False):
 font=ImageFont.truetype('/System/Library/Fonts/STHeiti '+('Medium' if bold else 'Light')+'.ttc',size*k)
 w.text(xy(x,y),v,font=font,fill=col)
def line(p,q,cl=gray,weight=1):w.line([xy(*p),xy(*q)],fill=cl,width=weight*k)
def rect(x,y,X,Y,cl):w.rectangle([xy(x,y),xy(X,Y)],cl)
def dot(x,y,r,cl):w.ellipse([xy(x-r,y-r),xy(x+r,y+r)],fill=cl)
txt(53,26,'K65   /   P4      托面固定孔位与装配剖面',31,black,True)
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
dot(70,481,12,teal);dot(70,481,5,white)
txt(94,469,'绿环  ×  8     Ø3.5 通孔，正面另锪 Ø8 平底孔，深 2.6',20,teal,True)
txt(672,469,'白孔  ×  84     Ø8 贯通，横竖中心距均为 13.2',20,black,True)
line((53,516),(1188,516),'#c3c3c3')
txt(55,536,'02    螺丝座剖面',22,black,True)
cx=211;top=615;sc=13
def piece(a0,b0,c0,d0,color):
 rect(cx+a0*sc,top+b0*sc,cx+c0*sc,top+d0*sc,color)
for sg in [-1,1]:
 for t0,end,inner,outer,cl in [(0,2.6,4,11,'#d2304f'),(2.6,8,1.75,11,'#d2304f'),(8.1,12,1.75,11,silver),(2.1,2.6,1.6,3.5,teal),(12.1,14.4,1.5,2.75,gray)]:
  x1,x2=sorted([sg*inner,sg*outer]);piece(x1,t0,x2,end,cl)
piece(-1.5,2.1,1.5,16.1,black)
piece(-2.9,.4,2.9,2.1,black)
piece(-.93,.4,.93,1.3,'#555e65')
for yy in range(top+158,top+209,5):line((cx-19,yy),(cx+19,yy-3),silver,1)
for x in range(155,266,10):line((x,top),(x+5,top),gray,1)
for x,y,yt,label in [(245,623,575,'M3 × 14   头高 ≤1.7'),(252,644,609,'平垫圈  Ø3.2 × Ø7 × 0.5'),(354,680,665,'透红亚克力   8'),(354,745,729,'铝合金半桥   4'),(249,787,781,'M3 六角螺母   厚 2.4')]:
 line((x,y),(379,yt+12));line((379,yt+12),(400,yt+12));txt(410,yt,label,18)
line((704,545),(704,831),'#c3c3c3')
txt(740,536,'03    加工检查',22,black,True)
for j,l in enumerate(['只在 8 个 Ø3.5 孔的正面加工平底沉孔。','沉孔底下余厚 5.4，头顶比托面低 0.4。','内弧至邻孔留 6.6，外端最薄处留 5.1。','相邻 Ø8 通孔之间留 5.2。','侧边中排最外孔兼作装配窗口。','两端各 1 孔，已计入 84 个通孔内。']):
 txt(740,586+j*39,l,18,red if j<2 else gray)
line((53,855),(1188,855),'#c3c3c3')
txt(55,881,'先试一颗螺丝和垫圈，确认头部低于表面。两片托面的正面均朝上，内凹侧相对。',19,black,True)
txt(55,916,'尺寸为设计值，剖面简化。仅用于定位和检查，禁止按图量取下料。',15,gray)
pic.resize((1240,958),Image.Resampling.LANCZOS).save(folder/'Mounting.png')
