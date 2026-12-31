from fit import *
def write_step(group,filename,exploded=False):
    items=[(name,s.translate(off) if exploded else s,8 if mat=='PMMA' else 4) for name,_,mat,s,off in group]
    save(items,filename)
    solid=cq.importers.importStep(str(ROOT/(filename+'.step'))).val()
    print(filename,len(solid.Solids()),solid.isValid(),flush=True)
    assert len(solid.Solids())==len(items) and solid.isValid()
def report():
    with (ROOT/'BOM.csv').open('w',encoding='utf-8-sig') as file:
        csv.writer(file).writerows([['编号','名称','材质','厚度 mm','装配数量','原图宽 mm','原图高 mm','内轮廓数','文件和外轮廓句柄']]+[r+[' / '.join(str(docs[i//1000].filename).split('/')[-1]+' #'+ent(i).dxf.handle for j,i in enumerate(sources) if parts[j][0].startswith(r[0]))] for r in catalog])
    with (ROOT/'Fit_changes.csv').open('w',encoding='utf-8-sig') as file:
        csv.writer(file).writerows([['零件','试配版减去的板面面积 mm²']]+[[n,round((s.Volume()-fitted[j][3].Volume())/thick(sources[j]),5)] for j,(n,_,_,s,_) in enumerate(parts) if n in mod])
    for j,(n,_,_,s,_) in enumerate(fitted):
        assert s.isValid() and len(s.Solids())==1
        for m,_,_,t,_ in fitted[:j]:
            v=vol(s,t)
            if v>1e-6:raise RuntimeError((m,n,v))
    print('Fit pairwise check passed',flush=True)
# Compact glTF 2.0, right handed Y up, metres; keep individual named nodes.
def meshes():
    for name,title,mat,shape,direction in parts:
        v,f=shape.tessellate(.015,.13)
        v=np.array([p.toTuple() for p in v]); f=np.array(f)
        normal=np.zeros_like(v)
        a,b,c=v[f].transpose(1,0,2)
        fn=np.cross(b-a,c-a)
        for j in range(3):np.add.at(normal,f[:,j],fn)
        normal/=np.maximum(1e-12,np.linalg.norm(normal,axis=1)[:,None])
        yield name,title,int(mat=='PMMA'),v,normal,f,direction
def glb():
    buf=bytearray()
    g=dict(asset=dict(version='2.0',generator='K65 / CadQuery'),scene=0,scenes=[dict(nodes=list(range(len(parts))))],nodes=[],meshes=[],bufferViews=[],accessors=[],materials=[
        dict(name='Aluminium',pbrMetallicRoughness=dict(baseColorFactor=[.72,.75,.79,1],metallicFactor=.65,roughnessFactor=.32)),
        dict(name='Ruby PMMA',alphaMode='BLEND',doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[.88,.004,.032,.59],metallicFactor=0,roughnessFactor=.16))])
    def add(arr,idx=False):
        d=np.array(arr,dtype='<u4' if idx else '<f4')
        n=len(g['accessors'])
        g['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=d.nbytes,target=34963 if idx else 34962))
        g['accessors'].append(dict(bufferView=n,componentType=5125 if idx else 5126,count=len(d),type='SCALAR' if idx else 'VEC3',min=d.min(0).reshape(-1).tolist(),max=d.max(0).reshape(-1).tolist()))
        buf.extend(d.tobytes())
        return n
    def yUp(v):return v[:,[0,2,1]]*[1,1,-1]
    for name,title,mat,v,n,f,direction in meshes():
        g['nodes'].append(dict(mesh=len(g['nodes']),name=name,extras=dict(title=title,explode=direction)))
        g['meshes'].append(dict(name=name,primitives=[dict(attributes=dict(POSITION=add(yUp(v)/1000),NORMAL=add(yUp(n))),indices=add(f.flatten(),True),material=mat)]))
    g['buffers']=[dict(byteLength=len(buf))]
    j=json.dumps(g,separators=(',',':')).encode()
    j+=b' '*(-len(j)%4)
    data=struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(buf),len(j),0x4e4f534a)+j+struct.pack('<II',len(buf),0x004E4942)+buf
    (ROOT/'K65.glb').write_bytes(data)
    template=ROOT/'viewer.template'
    if template.exists():
        (ROOT/'K65.html').write_text(template.read_text().replace('__BINARY__',base64.b64encode(data).decode()).replace('__CATALOG__',json.dumps(catalog,ensure_ascii=False)))
if __name__=='__main__':
    report()
    glb()
    write_step(parts,'K65_DXF')
    write_step(parts,'K65_exploded',True)
    write_step(fitted,'K65_fit')
