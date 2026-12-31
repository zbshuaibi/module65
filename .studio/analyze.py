from inspect_dxf import *
import pickle
p=get(0)
pickle.dump(p,open('out.pkl','wb'))
for i,(l,r) in enumerate([(96,138),(39,81),(0,39),(138,166),(231,255),(81,96),(166,206),(205,231)]):
 plot({j:p[j] for j in range(l,r)},'det'+str(i),1450,i!=0)
for i,a in enumerate(p):
 if (i>=39 and i<96) or (i>=138 and i<=165) or (i>=221 and i<255):
  print(i,' '.join('%.3f'%v for v in [*(a.min(0)+a.max(0))/2,*np.ptp(a,axis=0)]))
