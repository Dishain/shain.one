"""Miniature studies for the AI, prompt and skill directories."""
from math import cos,sin,pi

# Each miniature has its own palette, information hierarchy and motion detail.
studies = {
    'ui-skills': ('tray','252257 594ed1 a3facc','UI'),
    'frontend-design': ('poster','f5ebd6 f2a072 6b2823','Aa'),
    'stitch-skills': ('link','dcefff 81b4fa 305cd8','✦'),
    'figma-console-mcp': ('tokens','2e1931 704fbd f7a1ee','16'),
    'ui-ux-pro-max': ('swatches','fad8ea 9f91ee 553295','Aa'),
    'designer-skills': ('pages','144b41 4b9571 ccfcab','UX'),
    'design-engineering-skills': ('curve','101116 383840 f1f0ff','ease'),
    'taste-skill': ('poster','121917 35534c bcf171','Ag'),
    'brand-guidelines': ('swatches','f8d1bd f88162 532314','Ag'),
    'playwright-mcp': ('browser','123025 23755d 74e696','✓'),
    'maestro-mcp': ('phone','ffe185 ff987d e0403d','✓'),
    'video-use': ('edit','171525 4b4973 edff67','✂'),
    'diagram-design': ('map','fffaed c8d9f9 324289','A'),
    'motionsites-skill': ('curve','491238 ce286e ffe2a6','scroll'),
    'lottie-skill': ('ribbon','081b29 068687 73ffdb','S'),
    'agency-design': ('map','18132f 6757c5 ffc2a6','✦'),
    'frontend-aesthetics': ('browser','45100c c05a3b ffe5aa','Aa'),
    'awesome-design-md': ('pages','14233a 49497c c5d1ff','.md'),
    'youmind-prompts': ('scene','143478 ffa66e fff97a','✦'),
    'motionsites': ('scene','271156 bf5cc5 ffe99f','▶'),
    'typeui': ('poster','112048 3b66ef d0f5ff','Tt'),
    'getdesign-md': ('tokens','0c1c22 265357 adffae','8'),
    'designmd': ('pages','24273a 219ae4 c0fffb','Aa'),
    'leonardo-ai': ('scene','481232 fb6d65 fff299','◉'),
    'google-ai-studio': ('ribbon','111123 1756ae 87dafa','8'),
    'google-flow': ('scene','122b4e 53afaf fffece','▶'),
    'kling-ai': ('reel','041a2d 177468 9bffcc','▶'),
    'heygen': ('voice','372184 8666ee ffbcac','EN'),
    'hailuo-ai': ('reel','401438 b42d57 ffd7a6','▶'),
    'remotion': ('edit','071942 1472c3 85edff','{ }'),
    'ux-pilot': ('phone','e2e8ff a5c4ff 3154e1','＋'),
    'kimi': ('voice','111944 2a4cba 93d1ff','✦'),
    'deepseek': ('chat','b7dafa 7da4f9 2341bf','?'),
    'emergent': ('browser','151520 4d4a7b d2b6fa','‹/›'),
    'magicpath': ('curve','291955 834dff ffa1ee','path'),
    'open-design': ('tray','0a322d 19766c ffdd72','✦'),
    'notebooklm': ('pages','141621 767287 f0e8ff','[1]'),
    'magnific-ai': ('ribbon','301071 f44068 ffdc7c','O'),
    'ddd-design': ('map','21384e 118faa 91ffff','D'),
    'design-spec-framework': ('pages','331f0b 996733 ffe2a0','01'),
    'figmosha': ('link','fbcbda b494f9 4730ad','Aa'),
    'brag': ('reel','1e1342 6731e9 ff95ee','▶'),
    'hyperbrowser-design-md': ('tokens','1a1618 854125 ffad56','24'),
    'lafys': ('browser','252221 884330 ff7547','✧'),
    'pen-dev': ('link','e5efd9 95d8aa 026956','✎'),
    'kite-video': ('edit','0b3249 4680c2 ffab73','●'),
    'neuform': ('chat','ffce98 f77c66 69192d','Aa'),
}

def art(slug):
    if slug not in studies:return None
    motif,palette,label=studies[slug]
    ix=list(studies).index(slug)
    a,b,c=['#'+v for v in palette.split()]
    white,ink='#fff','#17182a'
    defs=['<filter id="@s" x="-60%" y="-70%" width="220%" height="260%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#080018" flood-opacity=".22"/></filter>']
    def grad(*colors,radial=False):
        i=len(defs)
        stops=''.join(f'<stop offset="{k/(len(colors)-1):.2f}" stop-color="{v}"/>' for k,v in enumerate(colors))
        tag='radialGradient' if radial else 'linearGradient'
        opt='cx=".56" cy=".35" r=".72"' if radial else 'x1=".2" y1="0" x2=".8" y2="1"'
        defs.append(f'<{tag} id="@{i}" {opt}>{stops}</{tag}>')
        return 'url(#@'+str(i)+')'
    def group(body,cls='lift',attrs=''):
        return f'<g class="{cls}" {attrs}>{body}</g>'
    def wrapped(body,angle):
        return f'<g transform="rotate({angle} 180 100)">{body}</g>'
    def rect(x,y,w,h,r,col,extra=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{col}" {extra}/>'
    def dot(x,y,r,col,extra=''):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" {extra}/>'
    def path(d,col,w=0,extra=''):
        style=f'stroke="{col}" stroke-width="{w}" fill="none"' if w else f'fill="{col}"'
        return f'<path d="{d}" {style} {extra}/>'
    def text(x,y,size,col,txt,weight=650,font='Helvetica Neue,Arial,sans-serif'):
        return f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" font-weight="{weight}" font-family="{font}" text-anchor="middle">{txt}</text>'
    def cursor(x,y,col):
        return f'<g transform="translate({x} {y})">'+group(path('M0 0l32 17-15 3-6 15Z',col,0,'stroke="white" stroke-width="2"'),'slide')+'</g>'
    def button(x,y,r):
        return group(dot(x,y,r,white,shadow)+path(f'M{x-r*.22:g} {y-r*.4:g}l{r*.63:g} {r*.4:g} -{r*.63:g} {r*.4:g}Z',ink))
    shadow='filter="url(#@s)"'
    bg=grad(b,a,radial=True)
    hi=grad(white,c,b)
    soft=grad(c,b)
    out=''
    if motif=='tray':
        for k,x in enumerate((92,180,268)):
            y=[93,109,91][k] if ix%2 else [106,85,106][k]
            tile=rect(x-40,y-42,80,84,20,white if k==1 else a,shadow+f' stroke="{b}"')
            if k==1:tile+=text(x,y+13,38,a,label)
            elif k==0:tile+=''.join(rect(x-17+i*20,y-17+j*20,14,14,4,c) for i in range(2) for j in range(2))
            else:tile+=path(f'M{x-17} {y+10}l10-17 11 15 9-22 8 15',c,4)
            out+=wrapped(group(tile,'lift' if k!=1 else 'slide'),(k-1)*9)
        out+=cursor(199,114,b)
    elif motif=='poster':
        out=rect(71,24,218,153,13,a,shadow)+path('M88 46h60M255 46h16',c,4)
        out+=path('M88 64h184M88 146h184M186 61v87',b,1,'stroke-dasharray="3 4"')
        out+=group(text(171,138,104,c,label,500,'Georgia,serif' if ix%2 else 'Arial,sans-serif'))
        out+=dot(267,143,5,c)+path('M88 161h90',b,3)
    elif motif=='link':
        out=path('M108 100C165 176 195 24 253 100',c,2,'stroke-dasharray="5 6"')
        out+=rect(49,44,98,110,15,white,shadow)+path('M64 62h23m-23 74h42',b,5)+rect(62,77,72,43,9,soft)
        out+=group(rect(211,43,97,115,14,ink,shadow)+text(259,115,41,white,label))
        out+=group(dot(179,100,16,c)+path('M172 100h14m-5-5 5 5-5 5',white,2),'slide')+cursor(271,130,c)
    elif motif=='tokens':
        out=rect(69,28,222,144,18,a,shadow)+path('M90 50h58m103 0h18',c,4)
        for k in range(3):
            y=76+k*33
            out+=rect(84,y-10,20,20,[5,10,5][k],[b,white,c][k])+path(f'M119 {y}h{[57,83,70][k]}',white,5,'opacity=".72"')
            out+=rect(221,y-11,49,22,6,b)+text(245,y+4,11,white,[label,'#FFF','4px'][k])
        out+=cursor(239,120,b)
    elif motif=='swatches':
        for k,col in enumerate((c,b,white)):
            tile=rect(129,31,102,140,12,col,shadow)+text(180,103,54,c if k==2 else white,label,500,'Georgia,serif')
            tile+=path('M145 128h63m-63 10h42m-42 10h51',c if k==2 else white,3)
            out+=f'<g transform="rotate({(k-1)*26} 180 169)">'+group(tile)+'</g>'
    elif motif=='pages':
        for k in range(3):
            col=[b,c,white][k]
            tile=rect(120,30,120,143,11,col,shadow)+text(180,95,40,a,label)
            tile+=path('M139 119h77m-77 12h52m-52 12h64',a,4,'opacity=".48"')
            out+=f'<g transform="translate({(k-1)*49} 0) rotate({(k-1)*12} 180 100)">'+group(tile)+'</g>'
        out+=group(dot(251,145,20,b,shadow)+path('M242 145h17m-8-8v16',white,3),'spin')
    elif motif=='curve':
        out=''.join(path(f'M{x} 0v200M0 {x}h360',white,1,'opacity=".09"') for x in range(0,361,24))
        x,y=[(112,8),(180,21),(216,33)][ix%3]
        out+=path(f'M60 156L{x} {y}M299 43L{360-x} {200-y}',c,1.3,'stroke-dasharray="4 3"')
        out+=path(f'M60 156C{x} {y} {360-x} {200-y} 299 43',c,5)
        for X,Y in [(60,156),(299,43),(x,y),(360-x,200-y)]:out+=dot(X,Y,6,white,f'stroke="{a}" stroke-width="2"')
        out+=group(rect(136,77,88,45,13,white,shadow)+text(180,105,17,a,label))
    elif motif=='browser':
        out=rect(60,26,240,148,15,a,shadow+f' stroke="{b}"')
        out+=''.join(dot(78+11*k,42,3,[c,b,white][k]) for k in range(3))
        out+=path('M122 42h113',b,5)+rect(72,57,216,105,10,grad(b,a))
        out+=text(143,123,50,white,label)+group(dot(237,111,32,c,shadow)+path('M226 122l22-22m-20 0h20v20',a,4))
        out+=cursor(248,126,b)
    elif motif=='phone':
        out=rect(111,19,104,161,19,ink,shadow)+rect(116,24,94,151,15,white)+rect(146,28,33,6,4,ink)
        out+=rect(125,45,76,51,9,soft)+path('M129 110h53m-53 11h34',ink,4)+rect(125,136,76,24,12,c)
        out+=group(rect(178,79,100,49,16,white,shadow)+dot(203,103,14,c)+text(203,109,17,white,label)+path('M227 99h32m-32 10h19',ink,4))
    elif motif=='map':
        out=path('M102 100H180V52H246M180 100H246M180 100V148H246',c,2)
        out+=group(rect(53,66,79,69,18,white,shadow)+text(93,112,34,a,label))
        for k in range(3):
            y=52+k*48
            out+=group(rect(211,y-18,96,36,13,c if k==1 else white,shadow)+dot(230,y,6,b)+path(f'M245 {y}h{[45,36,25][k]}',a,4),'slide')
        out+=dot(180,100,6,c)
    elif motif=='edit':
        out=rect(62,25,236,117,18,grad(b,a),shadow)+text(182,98,48,c,label)
        out+=rect(43,122,274,55,14,a,shadow)
        for k in range(7):out+=rect(55+k*36,133,33,22,5,[b,c,soft][(k+ix)%3])
        out+=path('M58 165h239',c,2)+group(path('M191 114v61',white,2)+path('M185 111h12l-6 10Z',white),'slide')
    elif motif=='scene':
        bg=grad(a,b,c)
        x=90+ix*19%171
        out=group(dot(x,86,40,c))+path(f'M0 119L74 {66+ix%3*14}l96 53 89-58 102 35v105H0Z',b)
        out+=path(f'M0 84l90 51 84 17L305 {68+ix%4*7}l55-11v144H0Z',a,0,'opacity=".73"')
        out+=path('M0 151Q80 127 180 161T360 127V201H0Z',a)
        if label=='▶':out+=button(180,104,25)
        else:out+=group(rect(91,124,178,42,21,white,shadow)+text(117,152,20,a,label)+path('M137 145h85',a,4)+dot(247,145,13,b))
    elif motif=='reel':
        for k in range(3):
            x=57+84*k
            tile=rect(x,42,79,116,11,grad([a,b,c][k],[b,c,a][k]),shadow)
            tile+=''.join(path(f'M{x+5} {105+j*4}q24-40 69-26',white,1.3,'opacity=".55"') for j in range(9))
            out+=wrapped(tile,(k-1)*(6 if ix%2 else -9))
        out+=button(180,100,25)
    elif motif=='voice':
        out=rect(47,64,266,72,36,a,shadow)+dot(86,100,27,soft)+text(86,106,17,a,label)
        track=''.join(path(f'M{128+i*6} {100-h}v{h*2}',white if i<17 else b,3) for i in range(25) for h in [4+int(17*abs(sin(i*.69+ix)*cos(i*.1+ix)))])
        out+=group(track,'slide')+dot(288,100,6,c)
    elif motif=='chat':
        out=rect(56,44,164,50,20,c,shadow)+text(87,76,22,white,label)+path('M112 64h77m-77 12h58',white,4)
        out+=group(rect(133,105,166,55,21,white,shadow)+''.join(dot(198+i*17,132,5,c) for i in range(3)))
    elif motif=='ribbon':
        lines=''
        for i in range(26):
            ang=pi*2*i/26
            x=180+37*cos(ang)
            y=100+22*sin(ang*(2 if label=='8' else 1))
            lines+=f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{42+ix%8}" ry="53" transform="rotate({i*11} {x:.2f} {y:.2f})" fill="none" stroke="{hi}" stroke-width="2.5"/>'
        out=group(lines,'spin')
    elif motif=='gem':
        shape='M180 28L202 78 257 84 216 122 227 174 180 146 132 174 143 122 103 84 158 78Z' if label=='✦' else 'M180 26L248 64 248 136 180 174 112 136 112 64Z'
        out=group(''.join(f'<g transform="translate({-j} {j})">'+path(shape,b if j else hi,0,f'stroke="{c}" stroke-width=".8"')+'</g>' for j in range(12,-1,-3))+(path('M112 64l68 39 68-39m-68 39v71',white,3) if label=='S' else ''))
    else: raise ValueError(motif)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="200" viewBox="0 0 360 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round"><defs>'+''.join(defs)+'</defs>'+rect(0,0,360,200,0,bg)+out+'</svg>').replace('@','res-'+slug+'-')
