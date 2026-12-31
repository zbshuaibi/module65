from pathlib import Path
s=Path("K65_Palm_P4/palm.py").read_text().replace('P4','P5').replace('Five cut','Four cut')
s=s[:s.index('pad=trace')]+'''pad=trace((32,52),[(154,52),(169,52,177.5,43,177.5,30),(177.5,-25),
    (177.5,-44,154,-52,105,-52),(62,-52,36,-47,22,-39),
    (14,-34.43,11,-28,11,-19),(11,31),(11,44,19,52,32,52)])
mounts=[(161,30),(161,-30),(28,30),(28,-26)]
'''+s[s.index('def fix'):]
s=s[:s.index('def vents')]+'''nut=circle(168.4,0,8)
pitch=13.2
def positions():return [(42+pitch*i,pitch*j) for j in range(-2,3) for i in range(9)]
'''+s[s.index('def finish'):]
s=s[:s.index('# The bridge uses')]+'''# One flat base with hook tabs and captive nut slots at both ends.
half=[(0,33),(22,33,27,41,52,41),(157,41),(170,41,178,36,178,29),
(178,28),(181.85,28),(181.85,16),(178,16),(178,1.75),(169.9,1.75),(169.9,3.36),(166.9,3.36),(166.9,1.75),(159.8,1.75),
(159.8,-1.75),(166.9,-1.75),(166.9,-3.36),(169.9,-3.36),(169.9,-1.75),(178,-1.75),
(178,-16),(181.85,-16),(181.85,-28),(178,-28),(178,-29),
(178,-37,160,-43,107,-43),(51,-43,30,-33,0,-33)]
frame=sym(half)
b=plate('B_Base','一体铝底板',4,frame,fix(1)+fix(-1))
''' +s[s.index('# Planar hook'):]
s=s.replace("('B_Link_Right',deck(b,-12),4,(27,0,17))","('B_Base',deck(b,-12),4,(0,0,0))")
s=s[:s.index('parts.extend')]+"""parts.append(('A_Left',deck(left,-8),8,(-16,0,57)))
"""+s[s.index('# Reference low'):]
s=s.replace('sign*27,3,-17','0,3,-17').replace('if __name__==\'__main__\':',"""if __name__=='__main__':
    print('Base edge',min(v.distance(frame) for v in fix(1)))
    ports=crest+[nut]+[circle(x,y,8) for x,y in mounts]
    print('border',min(v.distance(pad) for v in ports),'web',min(v.distance(u) for i,v in enumerate(ports) for u in ports[:i]))
""")
Path('K65_Palm_P5/palm.py').write_text(s)
s=Path('K65_Palm_P4/check.py').read_text().split('for u in [-21.5')[0]
Path('K65_Palm_P5/check.py').write_text(s)
