from pathlib import Path
import shutil
out=Path('K65_Palm_P4')
s=Path('K65_Palm_P3/viewer.template').read_text().replace('P3','P4').replace('双片托面 · 28 个后缘透孔<br>每侧连续承托区 96 × 48 mm','单侧 42 个 Ø8 孔 · 孔距 13.2 mm<br>平底沉孔深 2.6 mm · 螺丝低于托面 0.4 mm').replace('5 种板件　/　9 件，含两枚轴套','9 件板件　/　含 8 组托面五金').replace('单独手托　/　轴套留在键盘上','两翼各 42 孔　/　螺丝头下沉 0.4 mm')
s=s.replace("mode===5&&[18,24].includes(o.id)","mode===5&&[18,24].includes(o.id)||mode===7&&(o.id===18||o.id===19||o.id>=27&&o.id<=29)")
s=s.replace("if(mode===3){let origin","if(mode===7){let origin=[158,-109.8,29.0];xs=[dot(R,origin)-21,dot(R,origin)+21];ys=[dot(U,origin)-15,dot(U,origin)+15]}\n if(mode===3){let origin")
s=s.replace("支脚从下方锁接'][mode]","支脚从下方锁接','Ø8 × 2.6 平底沉孔　/　M3 × 14，头高 1.7 mm'][mode]")
s=s.replace('if(i===0&&mode===6)', 'if(i===0&&mode===7){yaw=-.35;pitch=.88}if(i===0&&mode===6)').replace('mode===6?0:mode>=4','(mode===6||mode===7)?0:mode>=4').replace("'托面','双钩']","'托面','双钩','沉孔']").replace('id="linkbox"','id="linkbox"').replace('<aside><article','<aside><p style="margin-top:0"><a href="Mounting.png">查看沉孔剖面与固定点 ↗</a></p><article')
s=s.replace('@media(max-width:460px){#modes button{padding:7px 4px;font-size:11px}', '@media(max-width:460px){#modes button{padding:7px 3px;font-size:10px}')
(out/'viewer.template').write_text(s)
s=Path('K65_Palm_P3/publish.py').read_text().replace('P3','P4')
s=s[:s.index('for x in [-100,100]')]+'''for i in [-1,1]:
    for x,y in mounts:plan+=f'<circle cx="{x*i}" cy="{-y}" r="4" stroke="#ffcbbc" stroke-width=".6" fill="#284448"/><circle cx="{x*i}" cy="{-y}" r="1.75" fill="white"/>'
'''+s[s.index("plan+='</svg>'"):]
s=s.replace('掌根支撑区','正面沉孔定位').replace('虚线内保持平整无孔，靠键盘的边缘每侧有 11 道斜槽和 3 个圆孔。','深色圆环为固定点。Ø3.5 通孔正面另锪 Ø8 平底孔，深 2.6 mm。每侧 42 个 Ø8 通孔，中心距 13.2 mm。')
s=s[:s.index('<h2>掠翼托面')]+'''<h2>正面沉孔与均布孔阵</h2><p>每侧 7、9、10、9、7 共 42 个 Ø8 通孔，横竖中心距 13.2 mm。中排最外端兼作装配窗口。孔间留料 5.2 mm，中央内弧留料 6.6 mm，最小外边距 5.1 mm。部分孔底可见铝桥。请用样件核对掌根接触和清洁维护。</p><img src="Mounting.png" alt="固定孔剖面及要求"><p>仅 8 个 Ø3.5 固定通孔需从正面另锪 Ø8、深 2.6 mm 的平底沉孔。孔下余厚 5.4 mm。先在同料试做一孔，检查平底深度和实际五金高度。</p><img src="Screw.png" alt="沉孔装配特写">'''+s[s.index('<h2>与键盘组合'):]
s=s[:s.index('<li>A 图为右片')]+'''<li>A 是右片的切穿图，左片镜像切割。请先按内凹侧相对、窄端靠中央的方向摆好，确认左右和正面，再从两片的上表面各锪四个平底沉孔。使用 8 组 M3×14 低头螺丝、Ø3.2×7×0.5 垫圈及 M3 螺母。选头高不超过 1.7 mm 的平底螺钉，贴合即可。所有接触孔口去毛刺，前缘试样磨圆，图中为直切断面。</li>'''+s[s.index('<li>将铝桥两端'):]
s=s.replace('五金为选配规格，未建实体。','侧面紧固件未建模。').replace('演示省略键盘内件、紧固件和桌面保护垫。','托面已含 8 组简化五金，省略螺纹。演示省略键盘内件、其余紧固件和桌面保护垫。').replace('check.py、output.py','check.py、verify_pads.py、output.py')
(out/'publish.py').write_text(s)
shutil.copy('K65_Palm_P4_Cut/Mounting.png',out/'Mounting.png')
