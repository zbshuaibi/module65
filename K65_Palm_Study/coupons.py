from pathlib import Path
import cadquery as cq
import ezdxf
import math
p=Path(__file__).resolve().parent/'Samples'
p.mkdir(exist_ok=True)
for f,diam in [('PMMA_8mm.dxf',[8,0]),('AL_4mm.dxf',[9.2,8])]:
 job=ezdxf.new('R2013',units=4)
 m=job.modelspace()
 for j,d in enumerate(diam):
    x=50+100*j
    for k in [-1,1]:
        m.add_line((x-39,37.5+26.5*k+6*k),(x+39,37.5+32.5*k))
        m.add_line((x+45*k,11),(x+45*k,64))
    for u,v,a in [(39,26.5,0),(-39,26.5,90),(-39,-26.5,180),(39,-26.5,270)]:
        m.add_arc((x+u,37.5+v),6,a,a+90)
    if d:
        for i in range(-2,3):
            for k in range(-1,2):
                m.add_circle((x+13.2*i,37.5+13.2*k),d/2)
 job.set_modelspace_vport(98,center=(100,37.5))
 job.saveas(p/f)
 faces=sorted(cq.importers.importDXF(str(p/f)).vals(),key=lambda a:a.Center().x)
 assert len(faces)==2 and all(face.isValid() and abs(face.Area()-(90*65-36*(4-math.pi)-15*math.pi*d*d/4))<.001 for face,d in zip(faces,diam))
(p/'试片说明.txt').write_text('''K65 手托接触面试样   /   每片 90 × 65 mm，四角 R6，1∶1 mm
使用手托同批次的透红亚克力和同种表面处理的铝板余料。亚克力用 8 mm，铝板用 4 mm，各两片。去毛刺并修圆接触孔口。
A　把图左的打孔亚克力叠在左边 Ø9.2 孔的铝片上，对齐外缘和孔阵。
B　把图右的整片亚克力叠在右边 Ø8 孔的铝片上，对齐外缘。只验证 B 可以每张图只切右片，也可以直接用相同材质的平整亚克力余料盖在右铝片上。
两种组合均平放。分别看桌面光线下的颜色和孔阵对比度，用掌根轻触并滑动。比较是否有压痕、边缘刮感。C 的掌根中部同样为连续面，前后边缘手感还需整件试样。
样片只用于视觉与接触对比，不包含固定或挂接结构，不能验证高度、强度和装配。不得把样片 DXF 并入正式下料。''',encoding='utf-8-sig')
