from pathlib import Path
import ezdxf,math,html,zipfile,shutil
from ezdxf.path import make_path
from ezdxf.enums import TextEntityAlignment as Align
root=Path('Cut_005');out=Path('P10_Factory');out.mkdir(exist_ok=True)
ref=out/'01_工艺标注_禁切';cut=out/'02_切割中心线_仅此目录上机'
ref.mkdir(exist_ok=True);cut.mkdir(exist_ok=True)
def num(x):return f'{x:.4f}'
def coords(pts):return ' '.join(f'{num(x)},{num(-y)}' for x,y in pts)
def line(pts,k=1,w=.27):
 m.add_lwpolyline(pts,dxfattribs=at(k))
 svg.append(f'<polyline points="{coords(pts)}" fill="none" stroke="{colors[k]}" stroke-width="{w}"/>')
def label(x,y,t,h=3.4,k=1,center=False):
 m.add_text(t,height=h, dxfattribs=dict(**at(k),style='CN',width=.87)).set_placement((x,y),align=Align.MIDDLE_CENTER if center else Align.MIDDLE_LEFT)
 svg.append(f'<text x="{x}" y="{-y}" text-anchor="{"middle" if center else "start"}" dominant-baseline="central" font-size="{h*1.18}" font-weight="{600 if h>4 else 450}" fill="{colors[k]}">{html.escape(t)}</text>')
def leader(x,y,X,Y,k=1):
 line([(x,y),(X,Y)],k)
 a=math.atan2(Y-y,X-x)
 line([(x+2*math.cos(a-.32),y+2*math.sin(a-.32)),(x,y),(x+2*math.cos(a+.32),y+2*math.sin(a+.32))],k,.4)
def ring(x,y):
 m.add_circle((x,y),4,dxfattribs=at(2))
 svg.append(f'<circle cx="{x}" cy="{-y}" r="4" stroke="{colors[2]}" stroke-width=".48" fill="none"/>')
def at(k):return {'layer':['CUT','NOTE_NO_CUT','BORE_REF_NO_CUT','GUIDE_NO_CUT'][k]}
colors=['#162b3a','#136786','#c32341','#526475']
for f in root.glob('*.dxf'):
 al='_AL_' in f.name
 d=ezdxf.readfile(f);m=d.modelspace();src=list(m);shutil.copy(f,cut/f.name.replace("_OFFSET005",""))
 d.styles.add('CN',font='msyh.ttf')
 for k,c in enumerate([7,5,1,8]):d.layers.add(at(k)['layer'],color=c)
 L,T,W,H=(-23,238,410,298) if al else (-205,125,410,274)
 svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1640" height="{H*4}" viewBox="{L} {-T} {W} {H}" style="background:white;font-family:PingFang SC,Microsoft YaHei,sans-serif">']
 for e in src:
  e.dxf.layer='CUT'
  pts=[(v.x,v.y) for v in make_path(e).flattening(.008)]
  svg.append(f'<polyline points="{coords(pts)}" stroke="{colors[0]}" stroke-width=".32" fill="none"/>')
 label(L+8,T-12,'铝合金   /   厚 4 mm   /   共 4 件' if al else '102 透红亚克力   /   厚 8 mm   /   左右各 1 件',6,3)
 label(L+W-66,T-12,'K65   /   P10 HEX     '+('02' if al else '01')+'   ·   mm',3.5,3)
 line([(L+8,T-22),(L+W-8,T-22)],3)
 label(L+8,T-30,'工艺参考图，禁止直接上机。仅切 CUT 层，标注不切、不刻。',3.7,2)
 if al:
  label(0,189,'侧脚 × 2   /   榫槽 12.40 × 4.32',3.6);leader(29,154,29,184)
  label(85,189,'细槽宽 1.65，切透',3.6);leader(136,158,118,184)
  label(156,189,'钩口净宽 6.60',3.6);leader(173,162,178,184)
  label(211,182,'全部为成品目标尺寸，单位 mm',4,3)
  label(211,168,'激光切透，先内后外。清理孔槽熔渣，双面去毛刺。')
  label(211,156,'榫头、榫槽与挂钩配合边保留尺寸，勿过度打磨。')
  label(211,144,'每侧中央 1 个通孔 Ø3.40，底板通孔 Ø3.50，均不攻牙。')
  label(271,119,'中央支脚 × 1',4);leader(252,118,268,119)
  label(271,106,'中央螺母槽 6.72 × 3.00');leader(235,107,268,106)
  label(182,92,'一体底板 × 1',3.6,3,True)
  label(-9,-19,'双榫插深 3.85，宽 12.00');leader(1,21,-1,-14)
  label(145,-19,'中央榫槽 4.32 × 6.40，共 2 处');leader(181.85,20,181.85,-14)
  label(278,-19,'侧锁螺母槽 5.80 × 3.00，共 2 处');leader(350.25,40.15,340,-14)
  label(-9,-42,'试配要求   /   先试切榫槽与螺母槽。侧锁 M3 六角螺母对边 5.50、厚 2.40，平面对准槽壁。',3.7,3)
 else:
  label(0,80,'正面朝上     /     此侧朝键盘     /     左右镜像',4,3,True)
  for e in src:
   if e.dxftype()=='CIRCLE' and e.dxf.radius<2:
    x,y,_=e.dxf.center;ring(x,y)
    a=1 if y>0 else -1
    leader(x,y+4*a,x,63*a,2);label(x,68*a,'A',4.4,2,True)
  label(-190,-85,'A    正面锪平底沉孔    /    每片 4 处，共 8 处',4.8,2)
  label(-190,-99,'先做 Ø3.50 通孔，再同心锪 Ø8.00、深 2.60，剩余厚度 5.40。',3.7)
  label(-190,-111,'红圈仅标示二次加工位置。禁用锥形沉头，禁止将沉孔切穿。',3.7,2)
  label(-190,-126,'其余每片 46 个 Ø8.00 孔均切透。上列数值均为成品尺寸。',3.6,3)
  label(54,-82,'A   剖面示意   /   非等比，勿切',3.7,2)
  for j in [-1,1]:
   line([(112+j*7,-124),(112+j*7,-102.4),(112+j*16,-102.4),(112+j*16,-92),(112+j*40,-92),(112+j*40,-124),(112+j*7,-124)],2,.52)
  label(112,-96,'Ø8',3.2,2,True);label(112,-117,'Ø3.5',3,2,True)
  label(161,-102,'深 2.60',3.4);leader(128,-102.4,158,-102)
  label(112,-134,'托面向上',3.5,3,True)
 svg.append('</svg>')
 name='P10_AL_4mm' if al else 'P10_PMMA_8mm'
 (ref/(name+'.svg')).write_text(''.join(svg))
 d.set_modelspace_vport(height=H+12,center=(L+W/2,T-H/2))
 g=ref/(name+'_REF_ONLY.dxf');d.saveas(g)
 z=ezdxf.readfile(g);assert not z.audit().errors
 def sig(e):return (e.dxftype(),str(e.dxfattribs(drop={'handle','layer','owner'})),str(list(e.control_points)) if e.dxftype()=='SPLINE' else '')
 assert [sig(e) for e in src]==[sig(e) for e in z.modelspace() if e.dxf.layer=='CUT']
 print(name,len(src),len(z.modelspace().query('TEXT')))
for f in root.glob('*'):
 if f.suffix!='.dxf':shutil.copy(f,out)
with zipfile.ZipFile('P10_Factory.zip','w',8) as z:
 for f in out.rglob('*'):
  if f.is_file():z.write(f,f.relative_to(out))
