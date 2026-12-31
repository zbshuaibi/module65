from pathlib import Path
from hashlib import sha256
import base64,zipfile
root=Path(__file__).resolve().parent
lines=(root/'SHA256.txt').read_text(encoding='utf8').splitlines()
for s in lines:
 d,name=s.split('  ',1)
 assert sha256((root/name).read_bytes()).hexdigest()==d,name
t=root/'K65_Palm_P10'
b=(t/'K65_with_Palm.glb').read_bytes()
s=(t/'Palm.html').read_text(encoding='utf8')
assert base64.b64decode(s.split("atob('")[1].split("'")[0])==b
assert (t/'viewer.template').read_text(encoding='utf8').replace('__BINARY__',base64.b64encode(b).decode())==s
with zipfile.ZipFile(t/'P10_Factory.zip') as z:
 assert z.testzip()==None
 for n in z.namelist():assert z.read(n)==(t/'P10_Factory'/n).read_bytes(),n
print('OK',len(lines),'files. P10 viewer and factory package verified.')
