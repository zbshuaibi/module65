from pathlib import Path
import shutil,os,base64,json,re,glob,hashlib
w=Path.cwd()
r=w/'K65_Transfer'
h=r/'History'
a=h/'Images';a.mkdir(exist_ok=True)
for n in ['K65_R4','K65_Palm_P10']:
 shutil.copytree(n,r/n,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.*','__pycache__','*Hex_Order.zip','finalcheck.py'))
t=r/'K65_Palm_P10'
for n in ['8-30-1铝.dxf','8-30.dxf']:
 assert (r/'K65_R4/Source'/n).read_bytes()==(Path.home()/'Downloads'/n).read_bytes()
def link(m):
 title,v=m[1],m[2].strip()
 if not v.startswith('/'):return m[0]
 p=Path(v);q=None
 if p.is_relative_to(w) and (r/p.relative_to(w)).is_file():q=r/p.relative_to(w)
 elif p.is_relative_to(w) and p.suffix.lower() in ['.png','.jpg','.jpeg','.webp'] and p.is_file():
  q=a/(p.parent.name.strip('.')+'_'+p.name);shutil.copy2(p,q)
 elif p.name in ['8-30.dxf','8-30-1铝.dxf']:q=r/'K65_R4/Source'/p.name
 if q:return title+'('+os.path.relpath(q,h).replace(' ','%20')+')'
 return title.strip('![]')+'〔历史引用 '+p.parent.name+'/'+p.name+'〕'
lines=['# K65 对话存档','截至用户提出换电脑迁移。时间按 UTC+8。旧方案及旧链接仅作历史参考，当前工程见上级目录 START.md。已整理附件、提问回复格式和路径。']
count={};n=0;end=False
for fn in sorted(Path.home().glob('.codex/sessions/*/*/*/*01a2ab17-5906-7ef2-9b78-6920060766f7*.jsonl')):
 for l in open(fn):
  z=json.loads(l);p=z['payload'];role=p.get('role')
  if p.get('type')!='message' or role not in ('user','assistant'):continue
  if role=='assistant' and p.get('phase') not in ('commentary','final_answer'):continue
  v=p['content'][0].get('text','').strip()
  if v.startswith('<environment_context>'):continue
  if role=='user':
   name='用户'
   if '## My request:' in v:
    dx='8-30.dxf' in v;v=v.split('## My request:',1)[1].strip()
    if dx:v+='\n\n附件 [8-30.dxf](../K65_R4/Source/8-30.dxf) · [8-30-1铝.dxf](../K65_R4/Source/8-30-1铝.dxf)'
   if v.startswith('<send_user_message_question_reply>'):
    v='\n\n'.join('**Codex 提问** '+x['question']+'\n\n**用户选择** '+str(x['answer']) for x in json.loads(v.split('>',1)[1].split('</')[0]))
   for x in p['content']:
    if x['type']=='input_image':
     n+=1;fmt,data=x['image_url'].split(',',1);target=a/('User_%02d.'%n+('png' if 'png' in fmt else 'jpg'));target.write_bytes(base64.b64decode(data));v+=f'\n\n![附件 {n}](Images/{target.name})'
  else:name='Codex' if p['phase']=='final_answer' else 'Codex 进度'
  import datetime as dt
  time=dt.datetime.fromisoformat(z['timestamp'].replace('Z','+00:00')).astimezone(dt.timezone(dt.timedelta(hours=8)))
  v=re.sub(r'(!?\[[^\]\n]*\])\(([^)\n]+)\)',link,v)
  v=v.replace(str(w)+'/','').replace('/Users/Apple/','~/')
  count[name]=count.get(name,0)+1
  lines.extend([f'## {name} · {time:%Y-%m-%d %H:%M}',v])
  if role=='user' and '我现在要使用另外一台电脑' in v:end=True;break
 if end:break
assert end and n==7
(h/'Conversation.md').write_text('\n\n'.join(lines))
print(count,len(list(a.iterdir())))
# remove cross-version dependencies in the copy
s=(t/'Palm.html').read_text();i=s.index("atob('")+6
(t/'viewer.template').write_text(s[:i]+'__BINARY__'+s[s.index("'",i):])
(t/'finish.py').write_text("""from pathlib import Path
import base64,shutil
r=Path(__file__).resolve().parent
src=r/'FactoryNotes'
dest=r/'Cut_005'
dest.mkdir(exist_ok=True)
for f in src.iterdir():
 if f.is_file():shutil.copyfile(f,dest/f.name)
shutil.copyfile(r/'Pads_finished.step',dest/'沉孔参考_成品尺寸.step')
s=(r/'viewer.template').read_text().replace('__BINARY__',base64.b64encode((r/'K65_with_Palm.glb').read_bytes()).decode())
(r/'Palm.html').write_text(s)
""")
(t/'FactoryNotes').mkdir(exist_ok=True)
for f in (t/'P10_Factory').iterdir():
 if f.suffix in ['.csv','.txt']:shutil.copy(f,t/'FactoryNotes')
for n in ['Order','Cut_005']:(t/n).mkdir(exist_ok=True)
(t/'export_png.cjs').write_text("""const {chromium}=require('playwright');
(async()=>{const browser=await chromium.launch({headless:true});try{
 const page=await browser.newPage({viewport:{width:1640,height:1192},deviceScaleFactor:3});
 for(const mat of ['AL_4mm','PMMA_8mm']){
 const file=require('path').join(__dirname,'P10_Factory','01_工艺标注_禁切','P10_'+mat);
 await page.goto(require('url').pathToFileURL(file+'.svg').href);
 await page.locator('svg').screenshot({path:file+'.png'});
 }
}finally{await browser.close()}})();
""")
