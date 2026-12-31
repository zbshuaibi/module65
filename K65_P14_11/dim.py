import sys
sys.path.insert(0,'../K65_P5')
import palm as p
for n,q,*_ in p.keyboard():
 if n in ('R4_00','R4_01','R4_02','R4_16','R4_15'):
  for w in max(q.Faces(),key=lambda f:f.Area()).innerWires():
   b=w.BoundingBox()
   if b.xlen<8 and b.ylen<8:print(n,*(round(i,3) for i in (*b.center.toTuple(),b.xlen,b.ylen,b.zlen)))
