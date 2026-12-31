"""Rebuild from the two original 8-30 DXFs. Units mm, +Y rear and +Z up."""
from pathlib import Path
import math,json,base64,csv,struct
import numpy as np
import ezdxf,cadquery as cq
from functools import lru_cache
ROOT=Path(__file__).parent.resolve()
docs=[ezdxf.readfile(ROOT/'Source'/n) for n in ('8-30.dxf','8-30-1铝.dxf')]
assert all(d.units==4 for d in docs)
def ent(i):return docs[i//1000].modelspace()[i%1000]
@lru_cache(None)
def wire(i):
    e=ent(i)
    if e.dxftype()=='SPLINE':
        assert e.dxf.degree==3 and not len(e.weights)
        edges=[]
        for a,b,c,d in np.array(e.control_points).reshape(-1,4,3):
            if np.array_equal(a,b) and np.array_equal(c,d):
                if not np.array_equal(a,d):edges.append(cq.Edge.makeLine(tuple(a),tuple(d)))
            else:edges.append(cq.Edge.makeBezier([cq.Vector(*v) for v in (a,b,c,d)]))
        w=cq.Wire.assembleEdges(edges)
    elif e.dxftype()=='LWPOLYLINE':
        assert e.closed and not e.has_arc
        w=cq.Wire.makePolygon([cq.Vector(*v) for v in e.vertices()],close=True)
    else:
        assert e.dxftype()=='ELLIPSE'
        r=e.dxf.major_axis.magnitude
        w=cq.Wire.makeEllipse(r,r*e.dxf.ratio,tuple(e.dxf.center),(0,0,1),tuple(e.dxf.major_axis))
    assert w.IsClosed() and w.isValid(),i
    return w
def center(i):
    b=wire(i).BoundingBox()
    return np.array([(b.xmin+b.xmax)/2,(b.ymin+b.ymax)/2])
def mid(a,b):return (center(a)+center(b))*.5
def seq(a,b):return list(range(a,b+1))
holes={0:seq(1,34),35:[],36:[],37:[],38:[],156:seq(138,155)+[157,158],
       161:[159,160,162,163,164,165],166:seq(167,204),205:seq(206,230),
       1000:seq(1001,1034),1035:[],1036:[],1037:[]}
for k in (39,42,45,231,234,237): holes[k]=[k+1,k+2]
for k in (54,64):holes[k]=seq(k-6,k-1)+seq(k+1,k+3)
for k in (72,80):holes[k]=seq(k-4,k-1)+seq(k+1,k+3)
for k in (85,87,89):holes[k]=[k-1]
for k in (90,92,94):holes[k]=[k+1]
for k in (240,245,250):holes[k]=seq(k+1,k+4)
assert sorted([x for k in holes for x in [k]+holes[k]])==seq(0,95)+seq(138,254)+seq(1000,1037)
def thick(i):return 8 if i in (161,166,205) else 4
@lru_cache(None)
def raw(i):
    w=wire(i);ws=[wire(j) for j in holes[i]]
    solid=cq.Solid.extrudeLinear(w,ws,(0,0,thick(i)))
    assert solid.isValid() and solid.Volume()>0 and len(solid.Solids())==1,i
    return solid
def color(t):return cq.Color(.83,.015,.07,.63) if t==8 else cq.Color(.69,.72,.76)
def save(items,filename):
    a=cq.Assembly(name='K65_'+filename)
    for n,s,t in items:a.add(s,name=n,color=color(t))
    a.save(str(ROOT/(filename+'.step')))
def layout():
    for k in sorted(holes):
        s=raw(k);b=s.BoundingBox()
        print(k,round(b.xlen,4),round(b.ylen,4),round(s.Volume(),3),flush=True)
    save([('DXF_%03d'%i,raw(i),thick(i)) for i in sorted(holes) if i<1000],'Original_layout')
    save([('AL_%03d'%(i-1000),raw(i),4) for i in sorted(holes) if i>=1000],'Al_layout')
if __name__=='__main__':layout()
