import ezdxf,csv
exec(open('verify.py').read().split('D={n:')[0])
dest=root/'DXF'
dest.mkdir(exist_ok=True)
rows=[]
for n,(q,count) in sorted(profiles.items()):
 faces=[f for f in q.Faces() if abs(bounds(f)[2])<.0001 and abs(bounds(f)[5])<.0001]
 assert len(faces)==1,(n,len(faces))
 f=faces[0]
 b=bounds(q);t=round(b[5]); assert abs(f.Area()*t-q.Volume())<.01
 path=dest/(n+'_x'+str(count)+'.dxf')
 cq.exporters.export(wp().newObject([f]),str(path),exportType='DXF')
 doc=ezdxf.readfile(path)
 re=cq.importers.importDXF(str(path),tol=1e-5)
 print(n,count,b,len(f.Wires()),len(re.vals()),f.Area()-re.val().Area(),flush=True)
 assert doc.units==4 and not doc.audit().errors and len(re.vals())==1 and re.val().isValid() and len(f.Wires())==len(re.val().Wires()) and abs(f.Area()-re.val().Area())<.01
 rows.append([path.name,'PMMA' if t==8 else 'AL',t,count,round(b[3]-b[0],3),round(b[4]-b[1],3),len(f.Wires())-1])
with open(root/'Parts.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file);w.writerow(['文件','材质','厚度 mm','数量','外接宽','外接高','内轮廓数']);w.writerows(rows)
print('deck edge',min(outline.distance(circle(x,y,6.2)) for x,y in mounts),'hole',min(h.distance(circle(x,y,6.2)) for x,y in mounts for h in holes))
print('travel',yz(52,3.5)[1]-rot(yz(52,3.5),a)[1])
