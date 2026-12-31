from PIL import Image, ImageDraw,ImageFont
import csv
r=list(csv.reader(open('clearance.csv',encoding='utf-8-sig')))[1:]
print(len(r),list(map(min,zip(*[list(map(float,v)) for v in r]))))
im=Image.new('RGB',(1600,978),'#f6f5f1');d=ImageDraw.Draw(im)
ink='#212935';grey='#596875';red='#bc233d';green='#007767'
def label(x,y,t,size=26,c=ink,a='mm'):
 f=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',size)
 d.text((x,y),t,font=f,anchor=a,fill=c)
label(70,64,'P14    /    手托落脚与离桌间隙',42,ink,'lm')
label(1530,66,'A  +  B    /    mm',28,grey,'rm')
d.rounded_rectangle((54,126,1546,641),22,'white')
label(800,163,'键盘侧',23,grey)
d.rounded_rectangle((179,209,1421,564),68,'#eef0f3')
for s in [-1,1]:
 x=800+630*s
 d.rounded_rectangle((x-7,180,x+7,566),6,'#c2cad2')
 for y in [261,492]:
  d.rectangle((x-7,y-28,x+7,y+28),green)
  d.ellipse((x-42,y-42,x+42,y+42),outline=green,width=3)
  label(x-128*s,y,'16 × 4',25,green)
 x=800+144*s
 d.ellipse((x-12,418,x+12,442),red)
 d.line((x,418,x,372),red,3)
d.line((656,372,944,372),red,3)
label(800,260,'前侧摇臂  /  满压最低点',28)
label(800,322,'1.23 mm',54,red)
label(800,515,'四处绿色区域接触桌面，红点悬空',27,grey)
label(800,601,'靠近使用者',23,grey)
for i,(n,v) in enumerate([('静止','1.42'),('半压','1.32'),('满压','1.23')]):
 x=292+508*i
 d.rounded_rectangle((x-238,671,x+238,871),18,'white')
 label(x,721,n,30,grey);label(x,800,v+' mm',47,red if i==2 else ink)
label(66,922,'落脚位置示意   /   平整硬桌面 · 名义尺寸 · 未计入挠曲、装配误差和软垫下陷',25,grey,'lm')
im.save('P14-clearance.png')
