import ezdxf
out=['''<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#f6f4ef}svg{width:100%}text{font:500 6.2px system-ui;fill:#303236}.num{font:bold 6px system-ui;fill:#ad1b36}</style><svg viewBox="0 0 399 294"><defs><linearGradient id="r" x2="0.3" y2="1"><stop stop-color="#f13a52"/><stop offset="1" stop-color="#b00b35"/></linearGradient></defs>''']
for i,path in enumerate(['../K65_P14_2/','']):
 c=[e.dxf.center for e in ezdxf.readfile(path+'DXF/01_PMMA8_x1.dxf').modelspace().query('CIRCLE') if abs(e.dxf.radius-4)<.01]
 print(len(c))
 assert len(c)==[88,44][i]
 y=84+141*i
 out.append(f'<text x="22" y="{y-60}" class="num">P14.{i+2}</text><text x="46" y="{y-60}">'+['等距满排','对称环排'][i]+f'</text><text text-anchor="end" x="377" y="{y-60}">{len(c)} × Ø8</text><g transform="translate(199.5 {y})"><path fill="url(#r)" d="M0 -38C28 -38 31 -52 65 -52H153C166.53 -52 177.5 -41.53 177.5 -28V28C177.5 41.53 166.53 52 153 52H65C31 52 28 38 0 38C-28 38 -31 52 -65 52H-153C-166.53 52 -177.5 41.53 -177.5 28V-28C-177.5 -41.53 -166.53 -52 -153 -52H-65C-31 -52 -28 -38 0 -38Z"/>')
 for v in c:out.append(f'<circle cx="{v.x}" cy="{v.y}" r="4" fill="#f6f4ef" stroke="#890627" stroke-width=".22"/>')
 for x in (-159.5,159.5):
  for t in (-29.5,29.5):out.append(f'<circle cx="{x}" cy="{t}" r="3.1" fill="#303236"/><circle cx="{x}" cy="{t}" r="1" fill="#9b9fa2"/>')
 out.append('</g>')
open('compare.html','w').write(''.join(out)+'</svg>')
