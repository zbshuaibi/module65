from pathlib import Path
import zipfile,base64,ezdxf
for f in Path('Order').glob('*.dxf'):
 def geom(fn):
  return [(e.dxftype(),e.dxfattribs(drop={'handle','owner'}),list(e.control_points) if e.dxftype()=='SPLINE' else None) for e in ezdxf.readfile(fn).modelspace()]
 assert str(geom(f))==str(geom(Path('../K65_Palm_P10')/f))
 print(f,'same profiles')
s=Path('Palm.html').read_text()
assert base64.b64decode(s.split("atob('")[1].split("'")[0])==Path('K65_with_Palm.glb').read_bytes()
assert '方螺母' not in s and '六角螺母' in s
with zipfile.ZipFile('P10_Hex_Order.zip') as z:
 assert not z.testzip() and len(z.namelist())==5
 print(z.read('五金采购清单.csv').decode('utf-8-sig'))
