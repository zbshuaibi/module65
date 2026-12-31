from pathlib import Path
import csv,base64,zipfile,shutil,re,cadquery as cq
p=Path('Order')
old=Path('../K65_Palm_P6/P6_M3')
s=(old/'下单说明.txt').read_text().split('键盘挂轴沿用')[0].replace('P6','P7').replace('轴套另购，不切环。','无轴套。')
s+='''
原机两侧各用靠空格键的 GB834 M3×30 一颗。保留原孔与原螺丝。按 R4 侧板外宽 354.5、挂钩内宽 356 设计。钩口成品净宽 3.60，建议控制在 3.55 至 3.70 mm，清除切边毛刺。以桌面为基准，落位槽圆心高 23.057。键盘与手托须在同一平面，未加入脚垫高度差。
安装时让螺丝底座贴板面与键盘外侧板之间留约 5 mm 净空，挂钩走直径 3 mm 螺杆。两侧同步靠近，钩尖距螺杆中心约 3.8 mm 时抬起 4 mm，向键盘推入 14 mm，再下落 4 mm。落桌后复位螺丝至轻贴，勿强行把左右各 0.75 mm 的装配间隙压没。拆卸时反向操作。
本版按原机螺丝长度足够处理，仅核对外部挂接几何。实际装配前先核对左右高度和间距。未实物验证。
'''
(p/'下单说明.txt').write_text(s)
rows=list(csv.reader(open(old/'五金采购清单.csv',encoding='utf-8-sig')))[:6]
rows.append(['键盘挂接','原装 GB834 M3×30','2','0','左右各复用一颗，不配轴套'])
with open(p/'五金采购清单.csv','w',encoding='utf-8-sig') as out:csv.writer(out).writerows(rows)
shutil.copy('Pads_finished.step',p)
with zipfile.ZipFile('P7_Order.zip','w',8) as z:
 for f in p.iterdir():z.write(f,f.name)
s=(old.parent/'Palm.html').read_text()
i=s.index("atob('")+6
s=s[:i]+base64.b64encode(Path('K65_with_Palm.glb').read_bytes()).decode()+s[s.index("'",i):]
face=cq.importers.importDXF('DXF/C_Hook_AL_4mm_x2.dxf',tol=1e-5).val()
path=''
for w in face.Wires():
 pts=w.sample(.012)[0]
 path+='M'+' '.join('%.3f,%.3f'%(v.x,-v.y) for v in pts)+'Z'
i=s.index(' d="M',s.index('id="arm"'))+4
s=s[:i]+path+s[s.index('" fill-rule',i):]
s=re.sub('    <circle [^>]*r="1.35"[^>]*>','',s)
s=s.replace('r="2.5" fill="#c61b42"','r="1.5" fill="#c61b42"').replace('P6','P7').replace('红色圆环是装在键盘上的轴套。拖动滑块可正放或倒放装卸过程。','红点表示 M3 螺杆截面。原装手拧螺丝底座退至距侧板 5 mm，左右同步挂入。3D 显示螺丝外露部分。').replace('轴套','螺杆').replace('8 件板件','6 件板件').replace('o.id>=18&&o.id!==22','o.id>=18&&o.id<52&&o.id!==22').replace('mode===2&&o.id>=18','mode===2&&o.id>=18&&o.id<52').replace('[16,21,23]','[16,21,23,53]').replace('o.id===23?2','(o.id===23||o.id===53)?2').replace('select(6);','select(3);').replace('弧形双翼　/　一体底板','原装 M3 直挂　/　3.6 mm 钩槽').replace('平拉会被钩口挡住。拆卸时先抬起，再向外拉。','落桌后底座轻贴挂钩。拆卸时先松开螺丝，再抬起外拉。')
Path('Palm.html').write_text(s)
