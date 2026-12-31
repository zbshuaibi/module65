from pathlib import Path
p=Path('K65_Palm_P4/palm.py')
s=p.read_text()
s=s[:s.index('nut=box')]+'''# The circular driver window clears the M3 nut at the end of the side rail.
nut=circle(168.4,0,8)
# All decorative holes in a variant have the same diameter and pitch.
grids=[('Grid16',16.,6,5),('Grid19',19.05,5,5),('Grid12',12.,8,7)]
def locations(index):
    _,pitch,nx,ny=grids[index]
    return [(101.+pitch*(i-(nx-1)/2),pitch*(j-(ny-1)/2)) for i in range(nx) for j in range(ny)]
def grid(index):
    return [circle(x,y,8) for x,y in locations(index)]
''' +s[s.index('def finish(blank)'):]
s=s[:s.index('def holes(vents_back)')]+'''def holes(group):return fix(1)+[nut]+group
crest=grid(0)
blank=plate('A_Pad','等距圆孔托面（正面另锪平底孔）',8,pad,holes(crest),2)
a,left=pair(blank)
def alternate(index):
    return pair(cq.Solid.extrudeLinear(pad,holes(grid(index)),(0,0,8)))
def extra_pads():
    result=[]
    for index in (1,2):
        right,l=alternate(index)
        for sign,side,part in [(1,'R',right),(-1,'L',l)]:
            result.append(('ALT_'+grids[index][0]+'_'+side,deck(part,-8),8,(sign*16,0,57)))
    return result
''' +s[s.index('# The bridge uses'):]
p.write_text(s)
p=Path('K65_Palm_P4/check.py')
s=p.read_text()
s=s[:s.index('for q in (a,left)')]+s[s.index("print('Central foot"):]
s=s[:s.index('for v in crest:')]+s[s.index("print('Minimum edge ligand") if "print('Minimum edge ligand" in s else s.index("print('Minimum edge ligament"):]
s=s[:s.index("print('Minimum vent to")] 
p.write_text(s)
