import os, pickle,numpy as np
if not os.path.exists('ents.pkl'):
 import ezdxf
 es=[]
 for f in ['8-30','8-30-1铝']:
  doc=ezdxf.readfile('/Users/Apple/Downloads/'+f+'.dxf')
  es.append([np.array(e.control_points)[:,:2] if e.dxftype()=='SPLINE' else np.array([]) for e in doc.modelspace()])
 pickle.dump(es,open('ents.pkl','wb'))
E,A=pickle.load(open('ents.pkl','rb'))
p=pickle.load(open('out.pkl','rb'))
def ctr(i):return (p[i].min(0)+p[i].max(0))*.5
def origin(k):
 for ix,axis in [([39,231],[40,41]),([54],[56,57]),([72],[73,74]),([240],[243,244]),([85],[84,84]),([90],[91,91])]:
  if k in ix:return np.mean([ctr(i) for i in axis],axis=0)-(np.array([0,27.96]) if k==231 else 0)
 return ctr(k)
def show(i):
 a=E[i]-origin(i)
 print(i,len(a),':',' '.join('%g,%g'%tuple(q.round(2)) for q in a[::4]))
if __name__=='__main__':
 for i in [0,35,36,37,39,231,54,72,240,85,90,156,166]:show(i)
 for i in (0,35,36,37):
  for j in (0,35,36,37,38):
   if len(E[j])==len(A[i]):print('match',i,j,np.abs((A[i]-E[j])-(A[i]-E[j])[0]).max())
 print(E[35][:12])
