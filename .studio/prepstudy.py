import numpy as np,struct,json
import sys
glb=open('../K65_Palm_Study/'+sys.argv[1]+'/Palm.glb','rb').read()
n=struct.unpack_from('<I',glb,12)[0]
g=json.loads(glb[20:20+n])
def arr(i):
 a=g['accessors'][i]
 return np.frombuffer(glb,offset=n+28+g['bufferViews'][i]['byteOffset'],count=a['count']*(1 if a['type']=='SCALAR' else 3),dtype=np.uint32 if a['type']=='SCALAR' else np.float32).reshape(-1,3)
with open('tripStudy','wb') as f:
 alltri=np.fromfile('tripP4',dtype='f').reshape(-1,23)
 alltri[alltri[:,-1]<18].tofile(f)
 for index,m in enumerate(g['meshes']):
    p=m['primitives'][0]
    v=arr(p['attributes']['POSITION'])[:,[0,2,1]]*[1000,-1000,1000]
    normal=arr(p['attributes']['NORMAL'])[:,[0,2,1]]*[1,-1,1]
    ix=arr(p['indices'])
    d=g['nodes'][index]['extras']['explode']
    print(m['name'],len(ix))
    np.column_stack((v[ix].reshape(-1,9),normal[ix].reshape(-1,9),np.tile(d+[int(p['material']==1),index+18],(len(ix),1)))).astype('f').tofile(f)
