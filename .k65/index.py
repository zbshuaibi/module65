from pathlib import Path
import re,json,hashlib,os
os.chdir(Path(__file__).resolve().parent.parent)
titles=['挂钩手托原型','双翼连接桥','中央双钩咬合','均布圆孔托面','双翼底板','中央支撑','中央支脚','侧脚连接','双螺丝连接','单手拧螺丝']
main=['初版结构','铰接与回弹','悬挂底架','分层装配','中央嵌接','避震器布局','液压杆造型','中央摇臂','对称夹持','双侧夹持定版','沉头托面','一体式底架','托面孔阵对比','渐变长孔','随形开窗','加宽窗边','等距内收','避震器外露','独立安装座','双榫侧锁','六角螺母侧锁']
notes=[
'左右侧锁沿用 M3 六角螺母，对边 5.5 mm，厚 2.4 mm。|仅调整 02 底架的螺母槽，保留 29 mm 双榫中心距和 M3×14 侧锁螺丝。|满压时螺母与托面名义间隙约 1.18 mm。先试切接头，检查装配间隙和防松。将模型校核与实物测试分开记录。',
'插榫宽度由 8 增至 9 mm，中心距由 24 增至 29 mm。|配 M3×14 侧锁螺丝和方螺母，螺杆末端预留 1 mm。02 与 06 配套更新。',
'双侧夹持保留，固定长支架拆为中央共用座和四片短座。|每侧留出 7 mm 观察口。02、07、09 配套使用，短座防转待实测。',
'调整中央避震器和摇臂间距，增加缸筒可见范围。','长边与托面内收 13 mm，开窗边缘也保留 13 mm。','左右开窗调整为 69.5 × 64 mm，长边留料 12 mm。','底架沿托面轮廓内收，左右各保留一处圆角开窗。','恢复 88 个托面通孔，底架左右各五道圆端长孔。','托面改为 44 个 Ø8 mm 装饰孔，保留四个沉头安装孔。','底架合并为一块铝板，取消拼接压条与超低头螺丝。','亚克力托面四角追加沉头，铝件只做贯穿切割。','左右镜像摇臂，中央避震器采用双侧夹持。保留定版与复核资料。']
def signature(p):
 data=p.read_bytes()
 if b'ENTITIES' not in data:return None
 lines=data.split(b'ENTITIES',1)[1].split(b'ENDSEC')[0].strip().splitlines()
 pairs=[(a.strip().decode('latin1'),b.strip().decode('latin1')) for a,b in zip(lines[::2],lines[1::2]) if a.strip() not in [b'5',b'330']]
 return hashlib.sha256(str(pairs).encode()).hexdigest()
def natural(p):return [int(s) if s.isdigit() else s for s in re.split(r'(\d+)',str(p))]
out=[]
for folder in sorted(Path('.').glob('K65_*'),key=natural,reverse=True):
 m=re.fullmatch(r'K65_(Palm(?:_P\d+(?:_Hex)?|_Study)?|P\d+(?:_\d+)?|R\d+)',folder.name)
 if not m or not folder.is_dir(): continue
 k=m[1]; g=1 if k.startswith('Palm') else 2 if k.startswith('R') else 0
 num=k.replace('Palm_','').replace('Palm','P1').replace('_','.')
 n=int(re.search(r'\d+',num)[0]) if num!='Study' else 0
 title=num; note=''
 if g==0:
  idx=n-5+(int(k.split('_')[1]) if '_' in k else 0)
  if 0<=idx<len(main) and n<=14:title=main[idx]
  if 9<=idx<len(main) and n==14:note=notes[20-idx]
 elif g==1:title='概念对比' if not n else '六角螺母试配' if 'Hex' in k else titles[n-1] if n<=10 else num
 else:title={'R2':'外壳装配','R3':'外壳修订','R4':'外壳配合基准'}.get(k,k)
 paths=[p for p in folder.rglob('*') if p.is_file() and p.suffix.lower() in '.dxf .step .stp .zip .html .txt .csv .glb .md .png .jpg .jpeg .webp .stl .pdf'.split() and not p.name.startswith(('.','log','verify','check','center','frame')) and 'Factory 2/' not in str(p)]
 if k in ['Palm_P3','Palm_P4']:paths+=list(Path(str(folder)+'_Cut').glob('*.*'))
 if k=='P14':paths+=[Path('P14_Review/P14-checklist.md'),Path('P14_Review/P14-section.png'),Path('P14_Freeze/P14-clearance.png'),Path('P14-Frozen.zip'),Path('P14-review.zip')]
 paths+=[Path(s+'.zip') for s in [folder.name,k,k+'_Test',k+'-Preview',k+'-PNG',k+'-Centered',folder.name+'_Cut','K65_Palm_P1' if k=='Palm' else ''] if Path(s+'.zip').is_file()]
 paths=sorted(set(p for p in paths if p.is_file()),key=lambda p:(len(p.parts),str(p)))
 imgs=[p for p in paths if p.suffix.lower() in ('.png','.jpg','.jpeg','.webp')]
 rank='Hero Preview Palm Assembly View_0 SymUnder Together Overhead Mounted Under Side Exploded Joint Inside Pair Angle Frame'.split()
 imgs.sort(key=lambda p:rank.index(p.stem) if p.stem in rank else 100)
 imgs=[p for p in [Path('.k65/previews/'+k+'-'+i+'.jpg') for i in ['Top','Hero','Back']] if p.exists()]+imgs
 files=[]
 for p in paths:
  if p in imgs:continue
  a=p.suffix.lower()
  t='试切' if 'Test' in str(p) else '压缩包' if a=='.zip' else '图纸' if a=='.dxf' else '模型' if a in ['.step','.glb','.stl','.stp','.html'] else '资料'
  files.append(dict(path=str(p),size=p.stat().st_size,type=t,sig=signature(p) if a=='.dxf' and p.parent.name=='DXF' else None))
 viewer=next((str(folder/(i+'.html')) for i in [k,'K65','Palm','Studio','render','Guide'] if (folder/(i+'.html')).exists()),'')
 out.append(dict(id=k,group=g,num=num,title=title,note=note,files=files,imgs=list(map(str,imgs)),viewer=viewer))
out.sort(key=lambda v:(v['group'],-int(re.search(r'\d+',v['num'])[0]) if v['num']!='Study' else 0))
print(len(out),[(o['id'],len(o['imgs'])) for o in out])
Path('index.html').write_text(Path('.k65/page.html').read_text().replace('/*CATALOG*/',json.dumps(out,ensure_ascii=False).replace('<','\\u003c')))
