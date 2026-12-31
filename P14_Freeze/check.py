from pathlib import Path
import sys
src=Path('../K65_P14').resolve()
sys.path.insert(0,str(src))
exec((src/'build.py').read_text().split('for i in [0,.5,1]:')[0])
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
def bounds(q):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(q.wrapped,b,False,False);return b.Get()
step=cq.importers.importStep(str(src/'P14-A.step')).val()
print(len(items),len(step.Solids()),bounds(step),flush=True)
for n,q,*_ in items:
 b=bounds(q)
 if b[2]<5 and not n.startswith('L'):print(n,*(round(x,4) for x in b))
 if n.endswith('Rail'):
  for f in q.Faces():
   bb=bounds(f)
   if bb[5]<1e-5:print(n,'contact',bb,f.Area())
kb=p.keyboard()
for n,k,*_ in kb:
 print(n,tuple(round(x,3) for x in bounds(k)))
 for m,q,*_ in items:
  b=bounds(q)
  if b[4]>-95:
   vol=common(k,q)
   if vol>1e-6: print('CLASH',n,m,vol)
for f in kb[0][1].Faces():
 if bounds(f)[5]<1.e-5:print('kb contact',bounds(f),f.Area())
print('hook',p.rad-p.pin/2,flush=True)
