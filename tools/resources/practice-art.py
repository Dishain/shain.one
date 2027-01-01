"""Small original UI and editorial studies for practice, testing and systems."""
from math import cos, sin, radians


def art(slug):
    defs = ['<filter id=":sh" x="-60%" width="220%" y="-70%" height="250%">'
            '<feDropShadow dy="6" dx="0" stdDeviation="6" flood-color="#100927" flood-opacity=".21"/>'
            '<feDropShadow dy="1" dx="0" stdDeviation=".65" flood-opacity=".12"/></filter>']
    white, ink = '#fff', '#191921'

    def grad(colors):
        i = len(defs)
        stops = colors.split()
        nodes = ''.join(f'<stop offset="{k/(len(stops)-1):.3f}" stop-color="#{c}"/>' for k,c in enumerate(stops))
        defs.append(f'<linearGradient id=":{i}" x2=".28" y2="1">{nodes}</linearGradient>')
        return f'url(#:{i})'

    def rect(x,y,w,h,r,c):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'

    def dot(x,y,r,c):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'

    def path(d,c,stroke='none',w=1):
        return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{w}"/>'

    def line(d,c,w=2):
        return path(d,'none',c,w)

    def label(x,y,t,z,c=ink,b=600):
        return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" font-weight="{b}" font-size="{z}" letter-spacing="-.04em">{t}</text>'

    def g(a,move='',motion='',shade=False):
        sh = ' filter="url(#:sh)"' if shade else ''
        return f'<g transform="{move}"{sh}><g class="{motion}">{a}</g></g>'

    def cursor(x,y,c=ink):
        return g(path('M0 0L10 34L16 21L31 17Z',c,white,2.4),f'translate({x} {y})','slide',True)

    def lines(x,y,widths,c,gap=10,h=4):
        return ''.join(rect(x,y+i*gap,w,h,h/2,c) for i,w in enumerate(widths))

    def polar(x,y,r,angle):
        a = radians(angle)
        return f'{x+r*cos(a):.2f} {y+r*sin(a):.2f}'

    a = ''
    if slug=='carbon':
        bg=grad('25272d 111113')
        blue='#3874ff'
        a+=rect(43,26,274,148,1,'#38383d')+rect(43,26,274,28,1,'#48484e')
        for x,t in ((94,'Name'),(190,'Status'),(255,'Role')):
            a+=label(x,44,t,10,white)
        a+=rect(43,84,274,30,0,'#1c3465')+rect(43,84,3,30,0,blue)
        for i,col in enumerate(('#4bddaf',blue,'#ffb464','#4bddaf')):
            y=69+i*30
            a+=line(f'M61 {y+15}H298','#ffffff25',1)
            a+=path(f'M57 {y-5}h10v10H57Z',blue if i==1 else 'none',blue if i==1 else '#bbb')
            a+=rect(81,y-2.5,[60,48,37,56][i],5,2,'#dddfe5')+dot(181,y,4,col)
            a+=rect(191,y-2,27,4,2,'#aaaeb6')+rect(246,y-2,33,4,2,'#aaaeb6')
        a+=line('M59 99l2 2 4-5',white,1.5)
        for i,t in enumerate(('⇧','↓')):
            a+=g(rect(0,0,41,43,9,'#94b9ff')+rect(0,0,41,39,9,white)+label(20,27,t,22,'#245bea'),
                 f'translate({224+46*i} {118-4*i}) rotate(-6)','lift',True)
    elif slug=='ant-design':
        bg=grad('9dc9ff daeaff f2f8ff')
        blue='#1677ff'
        for i in range(3):
            a+=g(rect(0,0,170,113,9,white)+lines(14,14,[58,124,134,110], '#dddfe7',22),
                 f'translate({38+i*9} {49+i*9}) rotate(-9)','',True)
        a+=g(rect(0,0,159,137,11,white)+label(49,26,'Filter by',14)
             +line('M16 50H142','#e4e6ed',5)+line('M37 50H109',blue,5)
             +dot(37,50,7,blue)+dot(37,50,4,white)+dot(109,50,7,blue)+dot(109,50,4,white)
             +rect(16,71,13,13,3,blue)+line('M19 77l3 3 5-6',white)
             +lines(37,75,[69],'#acb8cd')+rect(16,97,127,28,6,blue)+label(79,115,'Apply',11,white),
             'translate(152 19) rotate(6)','lift',True)
        a+=cursor(249,83)
    elif slug=='material-ui':
        bg=grad('0055ba 0086fb 59c3ff')
        blue='#0074ed'
        a+=g(rect(54,34,152,59,15,white)+rect(72,59,114,8,4,'#abd8ff')+rect(72,59,61,8,4,blue)
             +g(dot(134,63,19,'#0064ff22')+dot(134,63,12,blue),'','slide')
             +rect(220,34,86,59,15,'#0d2f57')+rect(239,54,48,19,10,'#7fcaff')+dot(275,63,14,white)
             +rect(54,107,86,59,15,'#e3f4ff')+rect(82,121,30,30,6,blue)+line('M89 136l6 6 11-13',white,3)
             +rect(154,107,152,59,15,white)+rect(169,122,122,29,15,'#103e84')+label(222,141,'Next',13,white)
             +line('M248 136h14m-5-5 5 5-5 5',white),'rotate(-5 180 100)','',True)
    elif slug=='tetrisly':
        bg=grad('221347 170d29')
        for i,y in enumerate((134,97,60)):
            c=('#9d6dff','#ff9c6c','#e9d8ff')[i]
            face=path('M-97 0L0 43 97 0V10L0 53-97 10Z',('#6f40d0','#cb5730','#ac79ff')[i])
            face+=path('M-97 0L0-43 97 0 0 43Z',c)+path('M0 43L97 0V10L0 53Z','#0003')
            if i==2:
                for x,col in ((-32,'#7b33fc'),(0,'#ff7444'),(32,'#392668')):
                    face+=g(path('M-14 0L0-7 14 0 0 7Z',col),f'translate({x} {x*.45})')
            a+=g(face,f'translate(180 {y})','lift' if i==2 else '',True)
        a+=line('M261 64h31l13-14h26M101 137H72l-17 16H27','#c791ff',1.4)+dot(261,64,3,white)+dot(101,137,3,white)
    elif slug=='apple-hig':
        bg=grad('d8dfe8 f8fafc bfcad9')
        a+=g(rect(102,10,96,185,23,grad('686e77 adb6c1 656d77'))+rect(104,12,92,181,21,'#111')
             +rect(108,16,84,173,18,grad('1b4e89 83d2ff a6f5c5'))+rect(134,21,32,8,4,ink)
             +rect(131,181,38,3,2,white)+rect(113,64,74,55,12,'#ffffff96')
             +dot(128,79,8,'#458fff')+lines(141,76,[36,22],'#00356b66',6,3)
             +lines(121,95,[55,41],'#00405b77',8),'rotate(-12 150 102)','',True)
        a+=line('M147 147Q179 145 203 112T270 51m-26 0h26v26',ink,3)
        a+=g(''.join(f'<circle cx="205" cy="111" r="{r}" fill="#ffffff38" stroke="#fff" stroke-width="1.5"/>' for r in (16,26,36))
             +dot(205,111,12,white),'','slide',True)
    elif slug=='material-design':
        bg='#f4ecff'
        a+=g(''.join(g(rect(-19,-77,38,82,19,'#6842bb'),f'rotate({i*30})') for i in range(12))
             +dot(0,0,33,'#f1ceff')+dot(0,0,14,'#29104d'),'translate(115 99)','spin')
        a+=rect(205,29,111,67,34,'#c7e9ae')+dot(279,62,24,'#163918')+line('M270 63l6 6 13-14','#c7e9ae',4)
        a+=g(rect(205,107,51,63,25,'#feada3')+path('M266 107H316V170H266Q297 139 266 107Z','#341962'),'','lift')
    elif slug=='laws-ux':
        bg='#f6f2e7'
        for i,(x,y) in enumerate(((83,64),(153,64),(223,64),(83,134),(153,134),(223,134))):
            a+=g(''.join(dot(x+dx,y+dy,11,'#ff5326' if i==2 else ink) for dx in (-14,14) for dy in (-14,14)),
                 '','lift' if i==2 else '')
        a+=g(line('M191 44V31H205M241 31H255V44M191 76V89H205M241 89H255V76','#ff5326',2),'','lift')
        a+=cursor(264,87)
    elif slug=='checklist-design':
        bg=grad('1b987d 56c897 97e1ac')
        strip=path('M-71-75H71V78'+''.join('l-7.1-7-7.1 7' for _ in range(10))+'Z',white)
        strip+=lines(-50,-53,[74],ink,10,8)
        for i,w in enumerate((62,78,43,66)):
            y=-22+i*23
            strip+=rect(-49,y,13,13,4,'#16ae78' if i!=3 else '#d2e7dd')+rect(-27,y+4,w,5,2,'#b3c2bb')
            if i!=3:strip+=line(f'M-46 {y+6}l3 3 5-6',white,1.7)
        a+=g(strip,'translate(166 98) rotate(-8)','',True)
        a+=g(dot(241,124,36,ink)+line('M224 124l11 11 22-23','#61f8b8',6),'','lift',True)
    elif slug=='nng':
        bg='#ff4d47'
        a+=line('M42 100H318M180 11V189','#7c001c',1.6)
        for i,(x,y,angle,c) in enumerate(((69,17,-8,'#ffe491'),(203,30,5,'#fff5ee'),(116,109,4,'#ffb3d2'),(220,103,-10,'#ffc980'))):
            a+=g(rect(0,0,79,66,2,c)+rect(0,0,79,11,2,'#90452412')+lines(10,21,[51,45,31] if i!=2 else [41,58,26],'#561919a6',10)
                 +path('M67 66L79 54H67Z','#ffffff9f'),f'translate({x} {y}) rotate({angle})','lift' if i==3 else '',True)
        a+=cursor(256,126)
    elif slug=='ixdf':
        bg=grad('406dd8 092395')
        book=path('M-114-57Q-52-71 0-47Q52-71 114-57V65Q52 53 0 76Q-52 53-114 65Z','#162256')
        for i in (-1,1):
            leaf=path('M0-51Q45-77 108-65V56Q46 48 0 68Z',grad('fffffb e8e4d7 c3bda9') if i<0 else grad('f2efdc ffffef'))
            book+=g(leaf,f'scale({i} 1)')
        book+=label(-55,18,'Aa',60,'#19285e',550)+lines(18,-29,[59,68,64,38,61,54,66],'#9c9b9d',10,3)
        book+=g(path('M66-68h22v48l-11-8-11 8Z','#ff6854'),'','lift')
        a+=g(book,'translate(180 97) rotate(-6)','',True)
    elif slug=='growth-design':
        bg='#ffcf34'
        defs.append('<pattern id=":dots" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1.3" fill="#14111b" opacity=".23"/></pattern>')
        a+=rect(0,0,360,200,0,'url(#:dots)')
        for i in range(3):
            panel=rect(4,5,83,124,11,ink)+rect(0,0,83,124,11,ink)+rect(3,3,77,118,9,white)
            panel+=rect(11,14,61,44,5,('#89d8ee','#d7c6ff','#ff997a')[i])+lines(12,68,[55,43],'#adaebb',8)
            panel+=rect(11,96,61,16,8,ink)+line('M34 104H49m-5-4 5 4-5 4',white,1.5)
            if i==0:panel+=dot(42,36,13,white)
            if i==1:panel+=path('M28 49L41 22 55 49Z',ink)
            if i==2:panel+=line('M29 36l8 8 16-17',ink,4)
            a+=g(panel,f'translate({35+102*i} {44-8*i}) rotate({-5+i*2})','lift' if i==1 else '')
        a+=cursor(188,144)
    elif slug=='motion-school':
        bg='#181824'
        lime='#dfff69'
        a+=line('M32 135H328M32 157H328','#636371',1)
        for i in range(36):
            x=40+8*i
            a+=line(f'M{x} 157v{12 if i%5==0 else 6}','#c8c8d8',1)
        a+=line('M48 115Q116-40 184 115Q230 17 276 115Q298 72 320 115','#fff9',1.5)
        for x in [48,184,276,320]:
            a+=path(f'M{x} 151l6 6-6 6-6-6Z',lime)
        for i in range(1,7):
            t=i/8
            a+=dot(round(48+136*t),round(115-310*t*(1-t)),17,'#dfff69'+f'{i*21:02x}')
        a+=g(line('M167 24V177',lime,1)+dot(167,81,20,grad('fbff94 c4f62f'))+path('M160 21H174L167 30Z',lime),'','slide')
    elif slug=='measuringu':
        bg=grad('f4efe2 e5dac8')
        for i in range(61):
            angle=146+i*4.1
            a+=line('M'+polar(180,111,75 if i%5==0 else 80,angle)+'L'+polar(180,111,90,angle),
                    '#f05924' if i<=48 else '#b3aaa1',4 if i%5==0 else 2.4)
        a+=label(180,121,'80%',46,ink,560)+label(180,145,'Completed',12)
        a+=g(dot(259,87,11,white)+dot(259,87,7,'#f05924'),'','lift',True)
    elif slug=='lookback':
        bg=grad('ffb4b4 df78ec 8d51f6')
        panel=rect(54,24,252,152,17,'#21192e')+rect(64,34,232,92,10,'#49395e')
        panel+=rect(84,46,141,68,6,white)+lines(97,59,[64,105,82],'#d2cadf',9)
        panel+=rect(97,91,47,12,6,'#a47bec')+dot(260,79,22,'#bb93fb')+path('M254 69V89L270 79Z',white)
        for i in range(56):
            h=round(4+abs(sin(i*.5)*cos(i*.18))*22)
            panel+=rect(70+i*4,146-h/2,2,h,1,'#ffb1d1' if i<32 else '#756992')
        panel+=g(line('M198 124V164','#ff759b')+path('M198 124h13l-4 5 4 5H198Z','#ff759b'),'','slide')
        a+=g(panel,'','',True)+cursor(130,98)
        a+=g(rect(32,44,54,23,11,'#21192e')+dot(44,55,4,'#ff4759')+label(65,59,'REC',10,white),'','lift',True)
    elif slug=='userlytics':
        bg=grad('222049 493aa1')
        a+=line('M138 85L217 60 237 140 138 85Z','#bcafff',2)
        for i,(x,y,r,c,hair) in enumerate(((123,92,53,'#ffbfac','#383137'),(229,56,35,'#9bdeca','#14375b'),(234,145,30,'#dbc5ff','#572332'))):
            face=dot(0,0,51,white)+dot(0,0,47,c)
            face+=path('M-34 32Q0-10 34 32Q0 62-34 32Z',hair)+dot(0,-6,20,('#ffc183','#ad6441','#e4945e')[i])
            face+=path(('M-23 0Q-30-31-3-31Q23-33 24-11Q4-8-7-19Z','M-21-6Q-34-24-20-26Q-11-40 0-30Q26-36 22-4Q10-24-4-16Q-15-22-21-6Z','M-21-3Q-24-32 0-32Q24-32 22-2L14-15H-14Z')[i],hair)
            face+=dot(-7,-5,2,ink)+dot(7,-5,2,ink)+line('M-5 3q5 5 10 0',ink,1.5)
            a+=g(face,f'translate({x} {y}) scale({r/51:.2f})','lift' if i==0 else '',True)
        a+=g(dot(163,128,16,'#3dd79c')+line('M156 128l5 5 9-10',white,3),'','lift')
    elif slug=='lyssna':
        bg=grad('ff9d67 ff616f f54f90')
        a+=g(''.join(line('M'+polar(180,100,77,t)+'L'+polar(180,100,87,t),ink if t%30==0 else '#fff8',2) for t in range(0,360,6)),'','spin')
        a+=path('M65 100Q180-22 295 100Q180 222 65 100Z',white,ink,3)
        a+=g(dot(180,100,49,ink)+label(177,115,'5s',46,white,560)+dot(212,73,6,white),'','slide')
    elif slug=='statcounter':
        bg=grad('102b4c 064377')
        for i in range(0,360,18):
            a+=line(f'M{i} 0v200','#70d6ff21',1)
        for i in range(0,200,18):
            a+=line(f'M0 {i}H360','#70d6ff21',1)
        for i,(x,y,w,h,r,c) in enumerate(((39,26,219,127,7,'#1382ea'),(177,48,96,118,9,'#1cc5ce'),(259,86,52,94,10,'#70e1a3'))):
            screen=rect(x,y,w,h,r,'#101929')+rect(x+4,y+4,w-8,h-8,r-2,c)
            screen+=line(f'M{x+13} {y+13}H{x+w-13}m-4-4 4 4-4 4M{x+17} {y+9}l-4 4 4 4',white,1.4)
            screen+=label(x+(w/2 if i else 73),y+h/2+9,('1440','768','390')[i],(38,25,15)[i],white)
            if i==0:screen+=path('M124 153v12l-15 6h79l-15-6v-12Z','#101929')
            a+=g(screen,'','slide' if i==2 else '',True)
    else:
        return None

    contents=('<defs>'+''.join(defs)+'</defs>'+rect(0,0,360,200,0,bg)+a).replace(':','practice-'+slug+'-')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 200" preserveAspectRatio="xMidYMid slice" '
            'stroke-linecap="round" stroke-linejoin="round">'+contents+'</svg>')
