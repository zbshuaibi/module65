from pathlib import Path
src=Path('K65_Palm_P2/palm.py').read_text()
wing=Path('.studio/p3wing').read_text().replace('50+7.6','56+7.0')
s=src[:src.index('pad=trace')]+wing+Path('.studio/p3center').read_text()+src[src.index('# Planar hook'):]
s=s.replace('Palm P2','Palm P3').replace("('B_Bridge',deck(b,-12),4,(0,0,8))","('B_Link_Right',deck(b,-12),4,(27,0,17))").replace('def common(','''parts.append(('B_Link_Left',deck(mate,-12),4,(-27,0,0)))
def common(''').replace('(.69,.72,.76)','(.25,.28,.32) if name=="B_Link_Left" else cq.Color(.69,.72,.76)')
Path('K65_Palm_P3/palm.py').write_text(s)
