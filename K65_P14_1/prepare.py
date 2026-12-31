s=open('../P14_Review/audit.py').read()
s='''import sys,math,itertools
from pathlib import Path
src=Path(__file__).resolve().parent
exec(open('build.py').read().split('for i in [0,.5,1]:')[0])
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
def bounds(q):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(q.wrapped,b,False,False);return b.Get()
'''+s[s.index('D={n:'):].replace("'RCTab110',","").replace('-4.5-4/math.cos(v)+41','-10.5+2/math.cos(v)+42').replace("if n=='Deck' or k in ['RearPin','RearCap','RearPinSpacer0']","if n.startswith('Deck') or k.startswith(('RearPin','RearCap'))").replace("if k in ['C'+s","if k.startswith(('CEnd','CFoot')) or k in ['C'+s").replace("if k in ['CEnd','CRam','CRearEye']","if k.startswith('CEnd') or k in ['CRam','CRearEye']").replace("print('valid',step.isValid(),len(step.Solids()),len(items),max(abs(o.Volume()-k.Volume()) for (n,o,*_),k in zip(items,step.Solids())),flush=True)","print('floor',sorted((bounds(q)[2],n) for n,q in D.items())[:12])")
s=s.replace("  clashes(d,(b,i),skip)","  clashes(d,(b,i),skip)\n  print('gaps',b,i,min((d['Deck'].distance(o),n) for n,o in d.items() if n.startswith(('RBolt','RCTabBolt'))),min((bounds(o)[2],n) for n,o in d.items() if n!='RRail'),flush=True)")
open('verify.py','w').write(s)
