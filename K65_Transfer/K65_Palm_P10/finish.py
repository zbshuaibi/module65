from pathlib import Path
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
