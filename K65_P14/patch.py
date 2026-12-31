s=open('../K65_P13/build.py').read()
s=s[:s.index('fork=p.trace')]+'''fork=p.trace((62,22),[(62,26,64,27,70,27),(100,27,122,34,154,34),(171,34),(178,31),(178,28),(181.85,28),(181.85,16),(178,16),(178,-16),(181.85,-16),(181.85,-28),(178,-28),(178,-31),(171,-34),(122,-34,100,-27,70,-27),(64,-27,62,-26,62,-22)])
''' +s[s.index('window='):]
s=s.replace('circle(55,u','circle(73,u').replace('[-14.5,14.5]','[-20.5,20.5]')
s=s[:s.index('def key')]+'''core=p.sym([(0,15),(20,15,24,27,48,27),(57,27),(61.8,27,61.8,25,61.8,22),(61.8,-22),(61.8,-25,61.8,-27,57,-27),(48,-27),(24,-27,20,-15,0,-15)])
bridge=sheet(core,[slot(0,0,11,4)]+[circle(x,u,3.4) for x in [-51,51] for u in [-20.5,20.5]])
''' +s[s.index('for u in [-20.5,20.5]:\n def sink'):]
s=s.replace('sink(55)','sink(73)').replace('[-30,30]','[-51,51]').replace('42.5,u,35,10','62,u,34,10').replace('[30,55]','[51,73]')
s=s[:s.index('for sign in [-1,1]:')]+'''for sign in [-1,1]:
 for u in [-5.8,5.8]:
  for x in [11,31]:bridge=bridge.cut(sheet(box(sign*x,u,6.3,4.3)))
 opening=rounded([(32,8.9),(46,8.9),(46,-8.9),(32,-8.9),(32,-13.6),(57.6,-13.6),(57.6,13.6),(32,13.6)],.8)
 bridge=bridge.cut(sheet(opening) if sign==1 else sheet(opening).mirror('YZ'))
''' +s[s.index("add('Bridge'"):]
s=s.replace('(44,-16.5),(17,-16.5)','(44,-16.05),(17,-16.05)').replace("emit('Bracket',support)","emit('Bracket0',support);emit('Bracket1',support.mirror('XZ'))").replace("emit('Tab'+str(x),sheet(box(x,-5.8,6,4)).translate((0,0,-12)))","for j,u in enumerate([-5.8,5.8]):emit('Tab'+str(x)+str(j),sheet(box(x,u,6,4)).translate((0,0,-12)))")
s=s.replace('(50.65,-7.5)','(51.65,-8.5)').replace('[(42,-10.4),(49,-8.65),(43,-17.15)],1.25','[(42.4,-10.5),(48,-10),(43,-16.9)],1.15').replace('(40,-13.6)]:rocker','(40,-13.6),(51.65,-8.5)]:rocker')
s=s.replace("rocker=face(rocker,6.5)","rocker=face(rocker,11.2)").replace("emit('Rocker',rocker,2)","""emit('Rocker0',rocker,2);emit('Rocker1',rocker.mirror('XZ'),2)
 roller=axis(51.65,-8.5,-2,2,4).cut(axis(51.65,-8.5,-2,2,1.1))
 emit('Roller',roller)
 for j in [-1,1]:
  spacer=axis(51.65,-8.5,2.1,9.1,1.75).cut(axis(51.65,-8.5,2,9.2,1.1))
  emit('Spacer'+str(int(j>0)),spacer if j>0 else spacer.mirror('XZ'))""")
s=s.replace("-7.8,2,'Foot'","-7.8,7.8,'Foot'").replace("-7.8,8.5,'Pivot'","-13.2,13.2,'Pivot'").replace("-2,8.5,'End'","-13.2,13.2,'End'),(51.65,-8.5,-13.2,13.2,'Contact'")
s=s.replace('-3.5-4/math.cos(v)+47.5','-4.5-4/math.cos(v)+41').replace('10.65,6.1','11.65,5.1').replace('6.1,10.65','5.1,11.65')
s=s.replace("ar=rocker.rotate","ar=cq.Compound.makeCompound([rocker,rocker.mirror('XZ'),roller,axis(51.65,-8.5,-13.2,13.2,1)]).rotate")
s+='''asm=cq.Assembly(name='P14')
for n,q,t,_ in items:asm.add(q,name=n,color=cq.Color(.83,.03,.1,.62 if t==8 else 1) if t!=4 else cq.Color(.28,.32,.38) if n=='Bridge' or 'Body' in n or 'Bracket' in n else cq.Color(.72,.75,.78))
asm.save(str(root/'P14-A.step'))
print('STEP',cq.importers.importStep(str(root/'P14-A.step')).val().isValid())
'''
open('build.py','w').write(s)
