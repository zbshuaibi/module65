from pathlib import Path
import base64,json,re,struct
p=Path(__file__).resolve().parent
master=p.parent/'K65_Palm_P4'
# Keep the same camera across all studies; swap only the four changed plates.
def load(f):
    data=f.read_bytes()
    n=struct.unpack_from('<I',data,12)[0]
    return json.loads(data[20:20+n]),data[n+28:]
g,body=load(master/'K65_with_Palm.glb')
body=bytearray(body)
for letter in 'ABC':
    m,bin0=load(p/letter/'Palm.glb')
    for index in [0,1,6,8]:
        mesh=m['meshes'][index]
        q=mesh['primitives'][0]
        def capture(idx):
            ac=m['accessors'][idx]; view=m['bufferViews'][ac['bufferView']]
            pos=view.get('byteOffset',0)
            view['byteOffset']=len(body)
            body.extend(bin0[pos:pos+view['byteLength']])
            ac['bufferView']=len(g['bufferViews'])
            g['bufferViews'].append(view)
            g['accessors'].append(ac)
            return len(g['accessors'])-1
        q['indices']=capture(q['indices'])
        q['attributes']={k:capture(v) for k,v in q['attributes'].items()}
        node=m['nodes'][index]
        node['mesh']=len(g['meshes'])
        g['nodes'].append(node)
        g['meshes'].append(mesh)
g['buffers'][0]['byteLength']=len(body)
g['scenes'][0]['nodes']=list(range(len(g['nodes'])))
j=json.dumps(g,separators=(',',':')).encode()
j+=b' '*(-len(j)%4)
bundle=struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(body),len(j),0x4e4f534a)+j+struct.pack('<II',len(body),0x004E4942)+body
s=(master/'viewer.template').read_text()
hook=(master/'Palm.html').read_text().split('</small></div><svg viewBox=')[-1].split('</svg>')[0]
assert hook.startswith('"-48')
s=s.replace('__HOOK__','<svg viewBox='+hook+'</svg>').replace('__BINARY__',base64.b64encode(bundle).decode())
s=s.replace("let link=1","let selected=0;const collection=objects.slice(),assign=[18,19,24,26];function change(i){selected=i;objects=collection.slice(0,51);assign.forEach((id,j)=>{objects[id]={...collection[51+i*4+j],id}});document.querySelectorAll('#concepts button').forEach((v,k)=>v.classList.toggle('active',k===i));$('caption').textContent=['保留两片各 42 个开孔。下层铝孔放大至 Ø9.2，消除长槽与圆孔重叠。','把阵列降到铝桥上。手掌接触连贯的透红表面，孔阵从下层透出。','把圆孔分到前后边沿。中央留给手掌，复用原有铝桥。'][i];$('part').href='ABC'[i]+'/Study.step';update()}\nlet link=1")
s=s.replace('new ResizeObserver(draw).observe(canvas);update();',"""new ResizeObserver(draw).observe(canvas);
['A  对孔','B  透底','C  留白'].forEach((name,i)=>btn('concepts',name,()=>change(i)));change(Math.max(0,'ABC'.indexOf(location.hash.substr(1,1))));""")
s=s.replace('双钩手托','手托选型').replace('PALM　/　P4','STUDY　/　01—03').replace('两翼各 42 孔　/　螺丝头下沉 0.4 mm','同一视角切换三案　/　螺丝头低于托面 0.4 mm')
s=s.replace('单侧 42 个 Ø8 孔 · 孔距 13.2 mm','孔阵节距 13.2 mm').replace('<p style="margin-top:0"><a href="Mounting.png">查看沉孔剖面与固定点 ↗</a></p>','''<div id="concepts"></div><p id="caption"></p><p><a href="Review.html">三案比较 ↗</a>　<a id="part" href="A/Study.step">当前 STEP ↗</a></p>''')
s=s.replace('Guide.html','Review.html').replace('查看试装说明及 DXF','返回方案比较').replace('</style>','#concepts button{font-size:14px;padding:10px 9px}#concepts button.active{background:#b01d3d}#caption{font-size:14px;color:#222}</style>')
(p/'Studio.html').write_text(s)
