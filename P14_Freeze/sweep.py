exec(open('check.py').read().split("print(len(items)")[0])
import csv
z=lambda q:bounds(q)[2]
st=sorted((z(o),n) for n,o,*_ in items if n not in ['RRail','LRail'])
print(st[:13],flush=True)
for fname in ['K65_DXF','K65_fit']:
 kb=cq.importers.importStep('../K65_R4/'+fname+'.step').val().Solids()
 print(fname,len(kb),min(map(z,kb)),flush=True)
 for n,o,*_ in items:
  if bounds(o)[4]<-90.5:continue
  for j,k in enumerate(kb):
   ov=common(o,k)
   if ov>1e-6:print('conflict',n,j,ov)
dic={n:o for n,o,*_ in items}
print('rail feet',[(bounds(f),f.Area()) for f in dic['RRail'].Faces() if bounds(f)[5]<1e-5],flush=True)
def move(q,ang):return q.rotate((40,0,-13.6),(40,1,-13.6),-math.degrees(ang))
with open('clearance.csv','w',encoding='utf-8-sig') as f:
 out=csv.writer(f);out.writerow(['行程比例','后缘下压mm','前摇臂净空mm','A档销轴净空mm','B档销轴净空mm','A档中央弹簧眼最低点mm','B档中央弹簧眼最低点mm'])
 for i in range(101):
  v=a*i/100
  theta=math.asin((-4.5-4/math.cos(v)+41*math.tan(v)+13.6)/math.hypot(11.65,5.1))-math.atan2(5.1,11.65)
  ar=move(rocker.mirror('XZ'),theta)
  b=rot(yz(52,3.5),v)
  row=[i/100,yz(52,3.5)[1]-b[1],z(place(ar))]
  for x,t in [(36,-18),(42,-19)]:
   q=axis(x,t,-13.2,13.2,1).fuse(axis(x,t,-14.2,-13.2,1.8))
   row.append(z(place(move(q,theta))))
  for x,t in [(36,-18),(42,-19)]:
   row.append(z(place(move(axis(x,t,-2,2,3),theta))))
  out.writerow([round(x,5) for x in row])
print('done')
