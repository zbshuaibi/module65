from model import *
# All offsets are part placements, source curves are not edited.
ANGLE=math.degrees(math.atan2(3.3838,31.7717))
C=math.cos(math.radians(ANGLE));S=math.sin(math.radians(ANGLE))
U0=-7.54
Z_SLOPE=-11.66155-(23.638125-U0)*S/C
U_CENTER=-.315625
def translate(s,xy,z=0):return s.translate((float(xy[0]),float(xy[1]),z))
def flat(i,ref,z):return translate(raw(i),-ref,z)
def tilt(s):
    return s.translate((0,U0-U_CENTER,-Z_SLOPE)).rotate((0,0,0),(1,0,0),ANGLE).translate((0,0,10))
def upright(i,datum,x):
    # drawing +X points towards the front; board thickness toward -X
    s=flat(i,datum,0).rotate((0,0,0),(1,1,1),120).rotate((0,0,0),(0,0,1),180)
    return tilt(s.translate((x,U_CENTER,.12 if i in (240,245) else 0)))
def rail(i,y,z,reverse=False):
    s=flat(i,center(i),0)
    if reverse:s=s.rotate((0,0,0),(0,0,1),180)
    return tilt(s.rotate((0,0,0),(1,0,0),90).translate((0,y+2,z)))
parts=[];catalog=[];sources=[]
def add(code,title,instances):
    i=instances[0][0];t=thick(i);m='PMMA' if t==8 else 'AL'
    bb=raw(i).BoundingBox()
    catalog.append([code,title,m,t,len(instances),round(bb.xlen,4),round(bb.ylen,4),len(holes[i])])
    for i,tag,s,off in instances:
        parts.append((code+tag,title,m,s,off));sources.append(i)
def single(code,name,i,s,off):add(code,name,[(i,'',s,off)])
def side(code,name,ids,refs,x,delta,z=0):
    add(code,name,[(i,tag,upright(i,ref,x+4 if k==1 else -x),(delta*k,0,z)) for i,ref,tag,k in zip(ids,refs,['_L','_R'],[-1,1])])
# Flat base, brace, and centre detail share the same 2D reference from the hole pattern.
ref=center(156)
baseRef=ref+np.mean([center(j)-center(i) for j,i in zip(range(221,231),seq(138,145)+[157,158])],axis=0)
bowRef=ref+mid(159,160)-mid(157,158)
single('01_Base','蝶形底板',205,flat(205,baseRef,0),(0,0,-66))
single('02_X','X 形底撑',156,flat(156,ref,8),(0,0,-26))
single('03_Center','中央盖片',161,flat(161,bowRef,12),(0,0,4))
single('04_Rear','后格栅梁',1000,rail(1000,56.50,11.170-14.196),(0,54,10))
single('05_Front','前弧面梁',1035,rail(1035,-56.48,11.170-9.762,True),(0,-54,10))
single('06_InnerRear','后内梁',1036,rail(1036,50.8035,3.6587),(0,21,15))
single('07_InnerFront','前内梁',1037,rail(1037,-50.8035,3.6587),(0,-21,15))
side('08_Nut','六角孔端板',[231,234],[mid(232,233),mid(235,236)],153.2,14)
side('09_End','开槽端板',[39,42],[mid(40,41),mid(43,44)],157.2,32)
a,b=mid(73,74),mid(81,82)
side('10_Web','斜槽侧板',[72,80],[a,b],165.218,50)
side('11_Double','整条双钩侧板',[240,245],[mid(243,244),mid(248,249)],169.25,74)
side('14_Cover','三横槽外翼板',[54,64],[mid(56,57),mid(66,67)],173.25,98)
single('15_Top','透红上框',166,tilt(flat(166,center(166),11.20)),(0,0,72))
# Keep R3 component numbers. 12 and 13 are unused outlines in the original DXF.
assert len(catalog)==13 and len(parts)==18
assert not set(sources).intersection({85,87,89,90,92,94})
assert sum(m=='AL' for _,_,m,_,_ in parts)==15
def vol(s,t):
    b,c=s.BoundingBox(),t.BoundingBox()
    if any(getattr(b,d+'max') <= getattr(c,d+'min')+1e-6 or getattr(b,d+'min') >= getattr(c,d+'max')-1e-6 for d in 'xyz'):return 0.
    return s.intersect(t).Volume()
def check():
    results=[]
    for j,(n,_,_,s,_) in enumerate(parts):
        for m,_,_,t,_ in parts[:j]:
            v=vol(s,t)
            if v>1e-5:
                print(n,m,round(v,5),flush=True);results.append([n,m,round(v,6)])
    with open(ROOT/'Contacts.csv','w',encoding='utf-8-sig') as f:csv.writer(f).writerows([['板件 A','板件 B','名义相交体积 mm³']]+results)
    print('hole set',np.array([center(j)-baseRef-center(i)+ref for j,i in zip(range(221,231),seq(138,145)+[157,158])]))
    bb=cq.Compound.makeCompound([s for n,_,_,s,_ in parts]).BoundingBox()
    print('assembly',len(parts),bb.xlen,bb.ylen,bb.zlen,'angle',ANGLE,'u',U0)
if __name__=='__main__':check()
