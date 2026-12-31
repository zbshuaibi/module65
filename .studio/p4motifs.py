def plume():
    # Paired unequal-radius ends, circular edges and tangent transitions.
    def quill(x0,y0,x1,y1,r0,r1,bow):
        gap=x1-x0
        return trace((x0,y0+r0),[(x0+.31*gap,y0+r0,x1-.38*gap,y1+r1+bow,x1,y1+r1),
             (x1+r1,y1,x1,y1-r1),(x1-.38*gap,y1-r1+bow,x0+.31*gap,y0-r0,x0,y0-r0),
             (x0-r0,y0,x0,y0+r0)])
    return [circle(31,42,7.6),circle(42,42.6,6.3),circle(51,43,4.5),
        quill(61,43,122,44,2.4,1.65,0),quill(62,33,107,37,3.4,1.6,0),
        circle(137.5,38,13.5),circle(121,34,9),circle(111,30,5.5)]
def wave():
    vs=[]
    for j in range(11):
        x=57+8.9*j
        y=38-4.2*math.sin(2*math.pi*j/13)
        vs.append(circle(x,y,4.2+3.9*math.sin(math.pi*j/10)**2))
    for j in range(8):
        x=61+8.9*j
        y=43.3+1.4*math.sin(2*math.pi*(j-3)/11)
        vs.append(circle(x,y,3.6+1.4*math.sin(math.pi*j/7)))
    return vs
def fins():
    vs=[circle(29,42,6.4),circle(39.2,42.6,5.0),circle(48,43,3.8)]
    for j in range(9):
        x=60+j*8.55
        p=j/8
        vs.append(slot(x,37.3+1.8*math.cos(math.pi*p), 9+10*math.sin(math.pi*p)**1.1,4.0,47+78*p))
    return vs+[circle(139,38,7.2),circle(148,41,4.4)]
def comet():
    vs=[circle(29,42,6.4),circle(39.2,42.6,5.0),circle(48,43,3.8)]
    for j in range(7):
        t=j/6
        vs.append(slot(60+8.2*j,37.5+1.2*math.cos(math.pi*t),8.0+11*math.sin(math.pi*t),4.1,53+t*22))
    return vs+[circle(137,37,14.8),circle(121.8,35,9.6),circle(111,33,5.8),slot(116,44,19,3.0,5)]
def aviation():
    def quill(x0,y0,x1,y1,r0,r1,bow):
        gap=x1-x0
        return trace((x0,y0+r0),[(x0+.31*gap,y0+r0,x1-.28*gap,y1+r1+bow,x1,y1+r1),
             (x1+r1,y1,x1,y1-r1),(x1-.28*gap,y1-r1+bow,x0+.31*gap,y0-r0,x0,y0-r0),
             (x0-r0,y0,x0,y0+r0)])
    return [circle(30,41.8,7.8),circle(41.8,42.7,6.2),circle(51.6,43.2,4.6),
        quill(61,43.25,119.7,44,2.25,1.65,0),quill(62,32.5,103,37,3.9,1.65,0),
        circle(137.5,37.8,15),circle(120.8,33.5,10),circle(108,30.9,6.3)]
def dots():
    vs=[circle(30,42,7.5),circle(41.0,42.4,5.4)]
    for j in range(8):
        x=56+12.6*j
        y=36.8-4*math.sin(math.pi*(j-.6)/7)
        vs.append(circle(x,y,6.5+3.25*math.sin(math.pi*j/7)))
    for j in range(7):
        x=62.3+12.6*j
        y=44.4-1.8*math.sin(math.pi*(j)/6)
        vs.append(circle(x,y,3.5+2.7*math.sin(math.pi*j/6)))
    return vs
def fan():
    vs=[circle(30,42,7.9),circle(42.3,42.6,5.8),circle(52,43,4)]
    for j in range(9):
        x=63+j*8.45
        p=j/8
        vs.append(slot(x,38.15+2.2*math.cos(math.pi*p), 7+13*math.sin(math.pi*p)**1.3,3.9,48+79*p))
    return vs+[circle(142,37,7.7),circle(151,42,4.3)]
def pulse():
    vs=[circle(30,42,7.5),circle(42,42.6,6.0),circle(52,43,4.3)]
    for j in range(7):
        t=j/6
        vs.append(slot(61+7.9*j,37.8+2.2*math.cos(math.pi*t),7.0+12*math.sin(math.pi*t),4.0,47+t*46))
    return vs+[circle(139,37,14.4),circle(123,34,9.3),slot(117.7,44,18,3.2,0)]
