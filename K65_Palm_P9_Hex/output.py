from palm import *
def meshes(items):
    for name,q,t,direction in items:
        v,f=q.tessellate(.012,.13)
        v=np.array([p.toTuple() for p in v]); f=np.array(f)
        normal=np.zeros_like(v)
        a,b,c=v[f].transpose(1,0,2)
        fn=np.cross(b-a,c-a)
        for j in range(3):np.add.at(normal,f[:,j],fn)
        normal/=np.maximum(1e-12,np.linalg.norm(normal,axis=1)[:,None])
        yield name,name,2 if name=="B_Link_Left" else int(t==8),v,normal,f,direction
def glb(items):
    buf=bytearray()
    g=dict(asset=dict(version='2.0',generator='K65 / CadQuery'),scene=0,scenes=[dict(nodes=list(range(len(items))))],nodes=[],meshes=[],bufferViews=[],accessors=[],materials=[
        dict(name='Aluminium',pbrMetallicRoughness=dict(baseColorFactor=[.72,.75,.79,1],metallicFactor=.65,roughnessFactor=.32)),
        dict(name='Ruby PMMA',alphaMode='BLEND',doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[.88,.004,.032,.59],metallicFactor=0,roughnessFactor=.16)),dict(name="Smoke anodized aluminium",pbrMetallicRoughness=dict(baseColorFactor=[.16,.19,.23,1],metallicFactor=.62,roughnessFactor=.35))])
    def add(arr,idx=False):
        d=np.array(arr,dtype='<u4' if idx else '<f4')
        n=len(g['accessors'])
        g['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=d.nbytes,target=34963 if idx else 34962))
        g['accessors'].append(dict(bufferView=n,componentType=5125 if idx else 5126,count=len(d),type='SCALAR' if idx else 'VEC3',min=d.min(0).reshape(-1).tolist(),max=d.max(0).reshape(-1).tolist()))
        buf.extend(d.tobytes())
        return n
    def yUp(v):return v[:,[0,2,1]]*[1,1,-1]
    for name,title,mat,v,n,f,direction in meshes(items):
        g['nodes'].append(dict(mesh=len(g['nodes']),name=name,extras=dict(title=title,explode=direction)))
        g['meshes'].append(dict(name=name,primitives=[dict(attributes=dict(POSITION=add(yUp(v)/1000),NORMAL=add(yUp(n))),indices=add(f.flatten(),True),material=mat)]))
    g['buffers']=[dict(byteLength=len(buf))]
    j=json.dumps(g,separators=(',',':')).encode()
    j+=b' '*(-len(j)%4)
    data=struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(buf),len(j),0x4e4f534a)+j+struct.pack('<II',len(buf),0x004E4942)+buf
    return data
if __name__=='__main__':
    (root/'Palm.glb').write_bytes(glb([v for v in parts if not v[0].startswith('GB834')]))
    print('Palm GLB',flush=True)
    combined=keyboard()+parts+neighbors
    (root/'K65_with_Palm.glb').write_bytes(glb(combined))
    print('Combined GLB',flush=True)
