for f in ['build.py','verify.py']:
 s=open(f).read().replace('13.6','12.4').replace('11.65,5.1','11.65,3.9').replace('5.1,11.65','3.9,11.65').replace('(-4,-4.4),(2,-5.4)','(-4,-5.6),(2,-6.6)').replace('(2,-5.4) if B else (-4,-4.4)','(2,-6.6) if B else (-4,-5.6)').replace('-10.5+2/math.cos(v)','-14.5+6/math.cos(v)')
 if f=='build.py':
  s=s.replace('(30,-12),(32,-8.6)','(32,-12),(34,-8.6)').replace('-16.1','-15.7').replace('(27,-22),(1,-22)','(27,-22.45),(1,-22.45)').replace('5.35,2.45','5.62,2.45')
  s=s.replace('circle(40,-10.5,3.3)','circle(40,-10.5,2.3)').replace('circle(*H,3.3)','circle(*H,2.3)').replace('shaft(157.5,H,1.5,26).fuse(shaft(183.5,H,2.8,1.6))','shaft(152,H,1,30).fuse(shaft(182,H,2,1.6))').replace('shaft(155,H,2.75,2.5).cut(shaft(155,H,1.55,2.5))','shaft(155.9,H,2,1.6).cut(shaft(155.9,H,1.05,1.6))').replace('shaft(161.5,H,1.65,16)','shaft(161.5,H,1.15,16)').replace("'RearCap',155","'RearCap',153.5").replace("'FootCap',175","'FootCap',174.5").replace('shaft(x,pt,1.95,1.6).cut(shaft(x,pt,1.05,1.6))','shaft(155.9 if tag=="RearPin" else 176.4,pt,1.95,1.6).cut(shaft(x,pt,1.05,5))')
  s=s.replace('sp=axis(x,z,2.1,4.2,1.65).cut(axis(x,z,2,4.3,1.1))','sp=axis(x,z,2.1,4.2 if tag=="Foot" else 9.1,1.5).cut(axis(x,z,2,9.2,1.1))').replace('pts[i],6)','pts[i],6.4)').replace("print('min length',length,'gap',orient(body,186.5).distance(orient(body,196.5)),","print('min length',length,")
  s=s.replace("(root/'Palm.glb')","(root/'data.json').write_text(json.dumps([H,U,F,L,a,yz(52,3.5)]))\n(root/'Palm.glb')")
 open(f,'w').write(s)
