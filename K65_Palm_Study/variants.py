"""Design studies, measured in mm. Reuse P4 mounting geometry; no tooling release."""
import sys,math,json
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'K65_Palm_P4'))
import palm as p
from output import glb
from palm import cq,trace,circle,fix,box,deck,wp,common
def support(d):
    # One profile per pair. Move the blind end of the nut-channel clear of hole nine.
    shoulder=[(-6.1,37),(-6.1,40,-4,41,0,41),(17,41,26,37.5,41,37.5),
        (134,37.5),(147,37.5,150,42,158,42)] + p.edge_top[6:-1]+[(163.0,1.75)]
    bottom=[(7.9,37),(7.9,39.6,10,40.5,13,40),(24,38,31,37.5,41,37.5)]+shoulder[3:]
    path=p.upper(.9)+shoulder[1:]+p.reverse([tuple(n*(-1 if k%2 else 1) for k,n in enumerate(row)) for row in bottom])+p.turn(p.reverse(p.upper(-.9)))[1:]
    outer=trace(path[0],path[1:])
    cuts=fix(1)+[box(0,31.5,4.32,6.4),circle(0,21.5,3.5),circle(7.5,-10,7.5),circle(-20.65,3,5.2)]
    grid=[circle(x,y,d) for x,y in p.positions()]
    beam=cq.Solid.extrudeLinear(outer,cuts+grid,(0,0,4))
    assert beam.isValid()
    # In-plane bridges from each optical port to perimeter, its neighbours and seat bores.
    gap=min([13.2-d]+[v.distance(q) for v in grid for q in [outer]+cuts])
    assert gap>2.8,gap
    return beam,gap
def model(key):
    if key=='A':
        # A: two matched grids, optical clearance .6 mm per side at normal incidence.
        profile=p.pad
        ports=p.crest
        beam,gap=support(9.2)
    elif key=='B':
        # B: smooth unbroken bearing field. Mirror the rhythm beneath the acrylic.
        profile=trace((56,50),[(146,50),(166,50,177.5,42,177.5,26),(177.5,-25),
             (177.5,-42,164,-50,143,-50),(56,-50),
             (37,-50,26,-46,26,-38),(26,-30,36,-23,36,0),
             (36,23,26,30,26,38),(26,46,37,50,56,50)])
        ports=[]
        beam,gap=support(8)
    elif key=='C':
        # C: two rows on free edges. No aluminum changes.
        profile=trace((58,51),[(144,51),(161,51,177.5,46,177.5,25),(177.5,-24),
           (177.5,-42,166,-50,148,-50),(65,-50),
           (46,-50,32,-44,32,-33),(32,-20,39,-14,39,0),
           (39,14,32,20,32,33),(32,44,41,51,58,51)])
        ports=[circle(62.8+13.2*j,y,8) for j in range(7) for y in [-34.5,34.5]]
        beam=p.b
        gap=None
        assert all(cq.Solid.extrudeLinear(pt,[],(0,0,4)).distance(beam)>1.5 for pt in ports)
    else: raise ValueError(key)
    allw=ports+[p.nut]+[circle(x,y,8) for x,y in p.mounts]
    rim=min(v.distance(profile) for v in allw)
    web=min(v.distance(w) for j,v in enumerate(allw) for w in allw[:j])
    print(key,'PMMA rim',rim,'web',web,'AL gap',gap,flush=True)
    assert rim>=5.09 and web>=5.19
    blank=cq.Solid.extrudeLinear(profile,fix(1)+[p.nut]+ports,(0,0,8))
    assert blank.isValid()
    pad,mate=p.pair(blank)
    other=beam.rotate((0,0,0),(0,0,1),180)
    repl={0:deck(pad,-8),1:deck(beam,-12),6:deck(mate,-8),8:deck(other,-12)}
    items=[(name,repl.get(i,q),t,off) for i,(name,q,t,off) in enumerate(p.parts)]
    for i,q in repl.items():
        assert q.isValid()
        for j,(_,w,_,_) in enumerate(items):
            if i!=j:assert common(q,w)<1e-5,(i,j)
        for j,(n,w,*_) in enumerate(kb):assert common(q,w)<1e-5,(i,j)
    for sign in [1,-1]:
        tool=deck(cq.Solid.makeCylinder(1.5,16,(sign*166,0,-10),(sign,0,0)),0)
        assert not common(tool,repl[1 if sign>0 else 8])
    if key!='A':
        patch=cq.Solid.makeBox(96,48,8,(52,-24,0))
        assert abs(patch.intersect(pad).Volume()-patch.Volume())<.002
    stats=dict(code=key,top_count=len(ports)+1,visible_web_mm=round(web,3),border_mm=round(rim,3),
           bridge_grid_ligament_mm=round(gap,3) if gap else None,
           acrylic_cm3=round(pad.Volume()/500,1),pair_bridges_cm3=round(beam.Volume()/500,1))
    folder=root/key;folder.mkdir(exist_ok=True)
    (folder/'checks.json').write_text(json.dumps(stats,indent=2))
    (folder/'Palm.glb').write_bytes(glb(items))
    assy=cq.Assembly(name='K65_Study_'+key)
    for n,q,t,off in items:
        assy.add(q,name=n,color=cq.Color(.83,.015,.07,.63) if t==8 else cq.Color(.25,.28,.32) if n=='B_Link_Left' else cq.Color(.69,.72,.76))
    file=folder/'Study.step'
    assy.save(str(file))
    r=cq.importers.importStep(str(file)).val()
    assert r.isValid() and len(r.Solids())==33
    print(key,'33 solids verified',flush=True)
if __name__=='__main__':
    kb=p.keyboard()
    for k in sys.argv[1:] or ['A','B','C']:model(k)
