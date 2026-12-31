import ezdxf,numpy as np,glob,collections
from ezdxf import bbox
from PIL import Image,ImageDraw,ImageFont
paths=['/Users/Apple/Downloads/8-30.dxf','/Users/Apple/Downloads/8-30-1铝.dxf']
def pts(e):
 if e.dxftype()=='LWPOLYLINE':return np.array(list(e.vertices()))
 return np.array([(p.x,p.y) for p in e.flattening(.025)])
def get(k):
 d=ezdxf.readfile(paths[k]);return [pts(e) for e in d.modelspace()]
def plot(P,fn,width=1700,labels=True):
 allp=np.vstack(list(P.values()));mn=allp.min(0);mx=allp.max(0)
 sc=width/(mx-mn)[0]; h=int((mx-mn)[1]*sc)
 im=Image.new('RGB',(width+60,h+60),'white');q=ImageDraw.Draw(im)
 for i,a in P.items():
  b=(a-mn)*[sc,-sc]+[30,30+h]
  q.line([tuple(p) for p in b],fill='black',width=2)
  if labels:q.text(tuple(b.min(0)-[0,14]),str(i),font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',14),fill='red')
 im.save(fn+'.png')
if __name__=='__main__':
 for k in range(2):
  p=get(k);plot(dict(enumerate(p)),str(k),1400)
  for i,a in enumerate(p):
   if k==1 or max(np.ptp(a,axis=0))>18: print(i,' '.join('%.3f'%v for v in [*a.min(0),*np.ptp(a,axis=0),np.linalg.norm(a[0]-a[-1])]))
