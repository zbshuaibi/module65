from pathlib import Path
import csv,base64,zipfile,shutil,re,cadquery as cq
p=Path('Order')
old=Path('../K65_Palm_P6/P6_M3')
s=(old/'下单说明.txt').read_text().split('键盘挂轴沿用')[0].replace('P6','P9').replace('轴套另购，不切环。','无轴套。')
s+='''
原机两侧各用靠空格键的 GB834 M3×30 一颗。保留原孔与原螺丝。按 R4 侧板外宽 354.5、挂钩内宽 356 设计。钩口成品净宽 6.60，建议控制在 6.55 至 6.70 mm，清除切边毛刺。以桌面为基准，落位槽圆心高 23.057。键盘与手托须在同一平面，未加入脚垫高度差。
挂钩跨过 Ø6 底座和 Ø5.2 颈部，由 Ø11 大头在外侧限位。两侧同步靠近，钩尖距螺杆中心约 3.8 mm 时抬起 4 mm，向键盘推入 14 mm，再下落 4 mm。落桌后检查两边均入槽，避免颈部过渡圆角顶住钩板。拆卸时反向操作。
本版按原机螺丝长度足够处理，仅核对外部挂接几何。实际装配前先核对左右高度和间距。未实物验证。
'''
s=s.replace('46 个','47 个').replace('M3×16 配底板 T 槽螺母固定','每侧两颗 GB834 M3×16 手拧螺丝配底板 T 槽六角螺母固定').replace('手托 P9','手托 P9 六角螺母版')
s+='\n每侧六角螺母槽宽 5.80、轴向长 3.00。六角螺母对边 5.5、厚 2.4 mm，将六角螺母相对的两个平面与槽的两侧壁平行，沿板厚方向放入，勿将尖角对着槽壁。先试配。两翼各新增一处装配孔，靠外两孔与六角螺母对齐。不得混用 P8 托面、底板及挂钩。\n'
(p/'下单说明.txt').write_text(s)
rows=list(csv.reader(open(old/'五金采购清单.csv',encoding='utf-8-sig')))[:6]
rows[2]=['高头滚花手拧螺丝','GB834 M3×16，螺距 0.5',4,5,'左右侧脚各两颗，头径 11，高 7，银色']
rows[4][2:]=[13,15,'托面 8，左右侧脚各 2，中央支脚 1。侧脚螺母两平面贴合槽壁']
rows.append(['键盘挂接','原装 GB834 M3×30','2','0','左右各复用一颗，不配轴套'])
with open(p/'五金采购清单.csv','w',encoding='utf-8-sig') as out:csv.writer(out).writerows(rows)
shutil.copy('Pads_finished.step',p)
with zipfile.ZipFile('P9_Hex_Order.zip','w',8) as z:
 for f in p.iterdir():z.write(f,f.name)
s=Path('../K65_Palm_P8/Palm.html').read_text()
i=s.index("atob('")+6
s=s[:i]+base64.b64encode(Path('K65_with_Palm.glb').read_bytes()).decode()+s[s.index("'",i):]
s=s.replace('PALM　/　P8','PALM　/　P9 HEX').replace('o.id<52','o.id<60').replace('16,21,23,53','16,21,23,61').replace('o.id===53','o.id===61').replace('o.id===23||o.id===61)?2','o.id===23||o.id===61)?6')
s=s.replace('if(red==5)',"""if(red==6){float l=.24+.46*f+.26*k+.17*b+.28*strip+.09*sin(12.*r.y);outColor=vec4(vec3(.98,.99,1.)*l,1.);}
else if(red==5)""").replace(':o.mat);uni',':([22,23,52,54,56,58,60,61].includes(o.id)?6:o.mat));uni')
s=s.replace('let list=objects.filter(o=>','let list=objects.filter(o=>mode===8||mode===9&&[19,21,56,57,58,59].includes(o.id)||')
s=s.replace(' if(mode===6){let center',""" if(mode===8||mode===9){let pt=mode===8?[176,-87,19]:[177,-141,16],span=mode===8?106:39;xs=[dot(R,pt)-span,dot(R,pt)+span];ys=[dot(U,pt)-span*.46,dot(U,pt)+span*.46]}
 if(mode===6){let center""")
s=s.replace("['组合','手托','爆炸','挂钩特写','底板','托面','支撑','沉孔']","['组合','手托','爆炸','挂钩特写','底板','托面','支撑','沉孔','侧面','手拧螺丝']").replace("头高 1.7 mm'][mode]","头高 1.7 mm','右侧　/　手托与键盘的两组滚花手拧螺丝','右侧双锁　/　隐藏托面，可转到底部查看六角螺母'][mode]")
s=s.replace('mode===3?2:','mode>=8?0:mode===3?2:').replace('if(i===0&&mode===1)', 'if(i===0&&mode>=8){yaw=mode===8?1.09:.88;pitch=mode===8?.23:.38}if(i===0&&mode===1)').replace('select(3);','select(8);')
s=s.replace('原装 M3 直挂　/　6.6 mm 钩槽','左右双锁　/　GB834').replace('中央间距 22 mm。两翼下方为同一张 4 mm 铝板，无中间拼接或旋转件。中间加一片落地支脚，双榫定位，M3×12 锁紧。','手托每侧两颗 M3×16，中心距 20 mm，与键盘的 M3×30 同用 Ø11 mm 直纹滚花头。点击「手拧螺丝」查看双榫和六角螺母。').replace('1 个装配孔','2 个装配孔').replace('45 孔＋装配孔','45 孔＋双装配孔').replace('含 8 组托面五金','含 4 组侧锁五金')
s=s.replace('#hint{position:absolute;', '#hint{background:#fffffff0;border-radius:5px;padding:4px 8px;position:absolute;')
Path('Palm.html').write_text(s)