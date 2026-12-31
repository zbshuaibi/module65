import json,base64,io
from pathlib import Path
from PIL import Image
s=Path('index.html').read_text()
items=json.JSONDecoder().raw_decode(s.split('const catalog=')[1])[0]
imgs=set(p for i in items for p in i['imgs'])
print(len(items),len(imgs),sum(Path(p).stat().st_size for p in imgs),sum(f['size'] for i in items for f in i['files']))
data={}
for p in sorted(imgs):
 im=Image.open(p)
 im.thumbnail((1100,1100))
 b=io.BytesIO()
 im.save(b,'WEBP',quality=80)
 data[p]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
s=s.replace('const catalog=', 'const previews='+json.dumps(data,ensure_ascii=False)+';\nconst catalog=').replace('url=p=>p.split','url=p=>previews[p]||p.split')
Path('.module65/index.html').write_text(s)
