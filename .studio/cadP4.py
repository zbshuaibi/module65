from pathlib import Path
p=Path('K65_Palm_P4/palm.py')
s=Path('K65_Palm_P3/palm.py').read_text().replace('Palm P3','Palm P4').replace('Fasteners outside of plate model.', 'Includes pad fasteners with simplified sockets and unthreaded shanks.')
s=s.replace('# Paired mirror pads. Both sides of the clear through-cut blank can be used.', '# P4: reflected laser blanks, finish counterbores from the top on each pad.')
motifs=Path('.studio/p4motifs.py').read_text().split('def aviation():')[1].split('def pulse():')[0]
motifs=motifs.replace('142,37,7.7','139.6,38.0,7.2').replace('151,42,4.3','149,42,4.3').replace('x=63+j*8.45','x=63+j*8.05').replace('38.15+2.2','38.45+1.7').replace('7+13*math','7.4+11.5*math').replace('x=56+12.6*j','x=57+12.4*j').replace('y=36.8-4*math','y=37.1-3.9*math').replace('x=62.3+12.6*j','x=63.2+12.4*j')
s=s[:s.index('# The rear vents')]+ 'def aviation():'+motifs+"""
def finish(blank):
    # Top face at local z=8. Leave 5.4 mm of acrylic beneath the flat seat.
    tool=cq.Compound.makeCompound([cq.Solid.makeCylinder(4.,3.,(x,y,5.4)) for x,y in mounts])
    part=blank.cut(tool).Solids()[0]
    assert part.isValid() and abs(blank.Volume()-part.Volume()-4*math.pi*(4**2-1.75**2)*2.6)<1e-4
    return part
def pair(blank):
    right=finish(blank)
    return right,right.mirror('YZ')
def holes(vents_back):return fix(1)+vents(1)+[nut]+vents_back
crest=aviation()
blank=plate('A_Pad','流线托面（另加工平底沉孔）',8,pad,holes(crest),2)
a,left=pair(blank)
def alternate(fn):
    return pair(cq.Solid.extrudeLinear(pad,holes(fn()),(0,0,8)))
def extra_pads():
    result=[]
    for label,fn in [('Dots',dots),('Fan',fan)]:
        right,l=alternate(fn)
        for sign,side,part in [(1,'R',right),(-1,'L',l)]:
            result.append(('ALT_'+label+'_'+side,deck(part,-8),8,(sign*16,0,57)))
    return result
"""+s[s.index('# The bridge uses'):]
s=s.replace('def common(p,q):','''# Reference low-profile M3x14, head dia 5.8 / height 1.7, compressed stack not assumed.
def cyl(r,z,h):return cq.Solid.makeCylinder(r,h,(0,0,z))
def hexagon(af,z,h):return wp().polygon(6,af/math.cos(math.pi/6)).extrude(h).val().translate((0,0,z))
bolt=cyl(1.5,-16.1,14).fuse(cyl(2.9,-2.1,1.7)).cut(hexagon(2,-1.48,1.2)).Solids()[0]
washer=cyl(3.5,-2.6,.5).cut(cyl(1.6,-2.7,.7)).Solids()[0]
hexnut=hexagon(5.5,-14.4,2.4).cut(cyl(1.51,-14.5,2.6)).Solids()[0]
assert all(q.isValid() for q in [bolt,washer,hexnut])
plateparts=parts[:]
for sign,tag in [(1,'R'),(-1,'L')]:
    for j,(x,y) in enumerate(mounts):
        for code,q,off in [('Screw',bolt,(sign*16,-4.5,87)),('Flat',washer,(sign*16,-1,65)),('Nut',hexnut,(sign*27,3,-17))]:
            parts.append((f'{code}_{tag}{j+1}',deck(q.translate((x*sign,y,0)),0),0,off))
def common(p,q):''')
s=s.replace("for j,(name,p,_,_) in enumerate(parts):","for j,(name,p,_,_) in enumerate(parts):").replace("    save(parts,'Palm')","    save(parts,'Palm')\n    save([parts[0],parts[6]],'Pads_finished')")
p.write_text(s)
