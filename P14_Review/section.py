from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1680,970),'#f4f3ef');d=ImageDraw.Draw(im)
ink='#182530';grey='#456372';red='#bb193b';steel='#94b6c6';metal='#344351'
def label(x,y,t,size=26,c=ink,a='mm'):
 f=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',size)
 d.text((x,y),t,font=f,anchor=a,fill=c)
label(66,68,'P14-A   /   中央桥与轴头干涉复核',44,ink,'lm')
label(1614,68,'暂缓整套下料',34,red,'rm')
label(68,133,'静止位置  ·  沿销轴剖切，取一端放大  ·  左右镜像，前后同样干涉  ·  单位 mm',26,grey,'lm')
for i in [0,1]:
 l=54+803*i; mid=l+383
 d.rounded_rectangle((l,187,l+766,816),24,'white')
 label(l+42,245,['01   接触轮轴     RCContact / LCContact','02   摇臂枢轴     RCPivot / LCPivot'][i],29,ink,'lm')
 def pt(u,z):return (mid+(u-13.6)*46,383+(-8-z)*46)
 def rect(a,b,c,e,col):d.rectangle([pt(a,b),pt(c,e)],fill=col)
 h=[-8.5,-13.6][i]
 rect(13.6,-8,20.4,-12,steel)
 rect(6.7,h+1,13.2,h-1,metal)
 rect(13.2,h+1.8,14.2,h-1.8,metal)
 rect(13.6,min(-8,h+1.8),14.2,max(-12,h-1.8),red)
 label(*pt(17.3,-10),'桥板',26)
 label(*pt(9.6,h),'轴身',24,'white')
 x,y=pt(13.9,[-9.15,-11.9][i])
 d.line([(x,y),(x+75,y+125),(x+125,y+125)],fill=red,width=3)
 label(x+132,y+125,'重叠区',24,red,'lm')
 label(mid,768,['轴头伸过窗口边界 0.60','轴头高出桥板下表面 0.20'][i],31,red)
label(67,875,'每一类各有 2 根轴 × 2 个轴头，共 8 处实体重叠。图中仅显示桥板和销轴。',29,ink,'lm')
label(67,929,'以上为名义重叠量，不是开槽尺寸。实际避让需包含运动范围、安装路径和公差。',25,grey,'lm')
im.save('P14-section.png')
