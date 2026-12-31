import sys
sys.path.insert(0,'../K65_P5')
import palm as p
for n,q,*_ in p.keyboard():
 print(n,[(round(e.radius(),2),*[round(t,2) for t in e.arcCenter().toTuple()]) for e in q.Edges() if e.geomType()=='CIRCLE' and e.radius()<4 and e.Length()>5.9*e.radius()][:22])
print(p.parts[5][0],p.parts[5][1].BoundingBox().__dict__)
