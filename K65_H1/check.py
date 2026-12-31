import numpy as np,json,struct,pathlib
f=(pathlib.Path(__file__).resolve().parents[1]/'K65_R4/K65.glb').read_bytes()
l=struct.unpack_from('<I',f,12)[0];g=json.loads(f[20:20+l])
for m in g['meshes']:
 a=g['accessors'][m['primitives'][0]['attributes']['POSITION']]
 x,z,y=np.frombuffer(f,'<f',a['count']*3,28+l+g['bufferViews'][a['bufferView']]['byteOffset']).reshape(-1,3).T*1000
 t=np.arctan(3.3838/31.7717);c=np.cos(t);s=np.sin(t)
 v=-y*c+z*s;w=z*c+y*s
 print(m['name'],np.round([x.min(),x.max(),v.min(),v.max(),w.min(),w.max()],1))
