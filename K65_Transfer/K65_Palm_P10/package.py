import zipfile,base64,glob,struct,json
from pathlib import Path
p=Path('P10_Factory')
s=Path('Palm.html').read_text()
b=Path('K65_with_Palm.glb').read_bytes()
assert base64.b64decode(s.split("atob('")[1].split("'")[0])==b
n=struct.unpack_from('<I',b,12)[0];names=[o['name'] for o in json.loads(b[20:20+n])['nodes']]
print(names[52:])
assert len(names)==58 and len([i for i in names if i.startswith('Hand_')])==2
assert len(list(p.rglob('*.png')))==2
with zipfile.ZipFile('P10_Factory.zip','w',8) as z:
 for f in p.rglob('*'):
  if f.is_file() and not f.name.startswith('.'):
   if f.suffix in ['.txt','.svg','.dxf','.csv']:assert '补偿'.encode() not in f.read_bytes()
   z.write(f,f.relative_to(p))
with zipfile.ZipFile('P10_Factory.zip') as z:print(z.namelist());assert z.testzip()==None
