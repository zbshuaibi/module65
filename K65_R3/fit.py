"""Optional relief study only. All cuts below are through cuts on the indicated local blanks."""
import assembly as asm
from assembly import *
def tool(l,r,b,t):
    return cq.Solid.makeBox(r-l,t-b,12,cq.Vector(l,b,-2))
def centerTool(u,w,b,t):return tool(u-w*.5,u+w*.5,b,t)
def work(s,tools):
    for cut in tools:s=s.cut(cut)
    s=s.clean()
    assert s.isValid() and len(s.Solids())==1,(s.isValid(),len(s.Solids()))
    return s.Solids()[0]
def edited_side(i,x,datum,dz):
    s=flat(i,datum,0)
    cuts=[]
    if i in (39,42,231,234):
        for u in (-56.815625,56.164375):
            cuts.append(centerTool(u,4.14,2.64,13))
        for u in (-51.119125,50.487875):
            if i in (39,42):cuts.append(centerTool(u,4.12,-10,1.235))
            else:cuts.append(centerTool(u,4.12,-3.91,6.23))
    if i in (72,80,240,245):
        for u in (-51.119125,50.487875):cuts.append(centerTool(u,4.12,-3.91-dz,2.22-dz))
        if i in (72,80):
            slope=S/C
            def channel(a,b):
                zz=lambda u:Z_SLOPE+(u-U0)*slope
                h=2.1/C
                return cq.Workplane('XY',origin=(0,0,-1)).polyline([(a,zz(a)-h),(b,zz(b)-h),(b,zz(b)+h),(a,zz(a)+h)]).close().extrude(6).val()
            cuts.extend([channel(-80,-39.55),channel(7.43,55.55)])
        else:
            cuts.append(tool(-67.59,66.97,10.75,19.145))
            for u,z in [(-71.723325,3.5947),(71.081825,4.8412)]:
                cuts.append(cq.Solid.makeCylinder(1.6,8,(u,z,-2)))
    f=work(s,cuts)
    g=tilt(f.rotate((0,0,0),(1,1,1),120).rotate((0,0,0),(0,0,1),180).translate((x,U_CENTER,dz)))
    return g,f
def replacement(j):
    n,title,m,s,off=parts[j]
    i=sources[j];idx=int(n[:2])
    if idx==3:
        f=work(flat(161,bowRef,0),[tool(-45,45,46.32,58)])
        return f.translate((0,0,12)),f
    if idx in [4,5]:
        q=flat(i,center(i),0)
        if idx==5:q=q.rotate((0,0,0),(0,0,1),180)
        z=11.17-(14.196 if idx==4 else 9.762)
        f=work(q,[tool(153.15,161.29,-20,2.78-z),tool(-161.29,-153.15,-20,2.78-z)])
        y=56.50 if idx==4 else -56.48
        return tilt(f.rotate((0,0,0),(1,0,0),90).translate((0,y+2,z))),f
    if idx in [8,9,10,11]:
        x={8:153.20,9:157.2175,10:165.218,11:169.25}[idx]
        datum=mid(i+1,i+2) if idx in (8,9,10) else mid(i+3,i+4)
        return edited_side(i,-x if n.endswith('_L') else x+4,datum,.12 if idx==11 else 0)
    return s,None
fitted=[];mod={}
for j,(n,title,m,s,off) in enumerate(parts):
    print(n,flush=True)
    rep,f=replacement(j)
    fitted.append((n,title,m,rep,off))
    if f is not None:mod[n]=f
if __name__=='__main__':
    for j,(n,_,_,s,_) in enumerate(fitted):
        for m,_,_,t,_ in fitted[:j]:
            v=vol(s,t)
            if v>1e-6:print(n,m,round(v,6),flush=True)
