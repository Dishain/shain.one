"""Tools for preparing a prototype and exporting its assets."""
from art import svg,grad

def art(s):
    if s not in {'storybook','supernova','drawio','mindmeister','framer','tiny-png','iloveimg','ezgif','canva-bg','snazzy-maps'}:
        return None
    def box(x,y,w,h,r,c,extra=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {extra}/>'
    def line(d,c,width=2):
        return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
    def circle(x,y,r,c):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
    def text(x,y,t,z,c):
        return f'<text x="{x}" y="{y}" font-family="Helvetica Neue,Arial,sans-serif" font-weight="550" font-size="{z}" fill="{c}" text-anchor="middle" letter-spacing="-.04em">{t}</text>'
    def layer(body,tr='',action='lift'):
        return f'<g transform="{tr}"><g class="{action}">{body}</g></g>'
    def shade(key,*clrs):
        name=s+'-'+key
        defs.append(grad(name,clrs))
        return f'url(#{name})'
    def scene(bg,body):
        return svg(bg,'<defs>'+''.join(defs)+'</defs>'+body)
    def photo(x,y,w,h,sky,sun,forest):
        return box(x,y,w,h,5,sky)+circle(x+w*.65,y+h*.32,h*.16,sun)+f'<path fill="{forest}" d="M{x} {y+h}v{-h*.35}l{w*.38} {-h*.31} {w*.23} {h*.28} {w*.12} {-h*.1} {w*.27} {h*.16}V{y+h}Z"/>'
    defs=[]
    white,black='#fff','#191927'
    grid=''.join(circle(10+20*i,10+20*j,1.3,'#dcdbe7') for i in range(18) for j in range(10))
    if s=='storybook':
        pink=shade('cover','#ff619b','#ed085f')
        stack=''.join(box(x,36,101,135,10,white,'stroke="#e9b9cf"') for x in range(119,134,3))
        cover=box(136,31,104,144,11,pink)+line('M149 34v137','#ec2167')+'<path d="M204 31v36l10-8 10 8V31" fill="white"/>'
        cover+=box(166,88,53,28,14,'#900042')+circle(205,102,11,white)
        return scene('#ffe0ed',layer(stack+cover,'rotate(-9 180 100)')+layer(box(214,124,68,31,9,black)+text(248,145,'Hover',14,white),'rotate(7 248 140)','slide')+layer(box(64,58,65,28,8,white)+text(96,76,'Focus',13,black),'rotate(8 95 70)'))
    if s=='supernova':
        out=''
        for i,(name,code,c) in enumerate([('100','E4D9FF','#e4d9ff'),('400','9261FF','#9261ff'),('800','382475','#382475')]):
            tx=white if i else '#372476'
            out+=layer(box(0,0,85,124,14,c,'stroke="#ffffff45"')+text(42,32,name,21,tx)+text(42,107,'#'+code,12,tx),f'translate({56+82*i} {44-8*i}) rotate({-14+i*14} 42 60)')
        return scene('#1e163b',out)
    if s in ('drawio','mindmeister'):
        blue,pink,green='#2e67fc','#fe6091','#15b49d'
        if s=='drawio':
            track=line('M78 100H138M222 100H244V53H275M244 100V147H275','#6f6483',2.5)
            decision='<path fill="#f88328" d="M180 57l43 43-43 43-43-43Z"/>'+text(180,108,'?',24,white)
            nodes=box(39,81,73,38,19,black)+text(76,105,'Start',15,white)+layer(decision)
            nodes+=circle(283,53,19,green)+line('M275 52l6 6 11-11',white,3)+circle(283,147,19,pink)+line('M277 141l12 12m0-12-12 12',white,3)
            return scene('#f8f7fd',grid+track+nodes)
        out=''
        for x,y,c in [(68,38,pink),(50,116,blue),(130,166,green),(260,41,'#8e4de9'),(293,98,'#ffc035'),(259,157,'#fc7b38')]:
            out+=line(f'M180 99C{x} 100 180 {y} {x} {y}',c,5)+layer(box(x-33,y-12,66,24,12,c)+line(f'M{x-17} {y}h34',white,3))
        return scene('#f6f7fc',out+box(134,78,92,42,19,black)+text(180,105,'Ideas',17,white))
    if s=='framer':
        out=''
        for i,(x,y,w,h,c) in enumerate([(31,44,173,110,'#62b4ff'),(187,66,89,101,'#fedb5d'),(262,81,56,95,'#fb89cb')]):
            ui=box(x,y,w,h,9,black,'stroke="#65657b"')+circle(x+10,y+9,3,c)+line(f'M{x+w-17} {y+8}h9m-9 4h9','#ccc',1)
            ui+=box(x+6,y+19,w-12,h-25,5,shade(str(i),c,'#6a51fb'))+text(x+w/2,y+h/2+19,'Aa',[57,38,24][i],white)
            out+=layer(ui)
        return scene('#e5e8ff',out)
    if s in ('tiny-png','iloveimg'):
        sky=shade('sky','#7164ed','#ffc79e')
        if s=='tiny-png':
            pic=photo(0,0,112,86,sky,'#ffecb3','#443793')
            arr=line('M159 93h37m-10-10 10 10-10 10','#022f20',4)
            return scene('#c7f5de',layer(pic,'translate(32 50)')+layer(pic,'translate(214 50)')+text(88,158,'1.2 MB',14,black)+text(270,158,'216 KB',14,black)+layer(arr,'','slide'))
        stack=''
        for i,c in enumerate([sky,'#fa898c','#2e75cb']):
            obj=box(-6,-6,124,104,10,white,'class="key"')+photo(0,0,112,92,c,'#fff2ca',['#582e93','#ce3457','#103f98'][i])
            stack+=layer(obj,f'translate({42+i*80} {45+i*9}) rotate({-13+13*i} 55 46)')
        return scene('#ffe4da',stack+layer(circle(264,148,25,black)+line('M254 158l20-20m-11 0h11v11m-20-2v11h10',white,2.7),'','slide'))
    if s=='ezgif':
        strip=box(-30,34,420,130,6,black)
        for i in range(25):
            for y in (41,150):strip+=box(i*16,y,8,7,2,'#bfc4d6')
        for i,c in enumerate(['#c088fe','#f9695d','#ffcb50','#61dfb9','#6284f6']):
            x=i*93-45
            strip+=box(x,55,80,89,5,c)+circle(x+40,[99,80,120,105,78][i],19,white)
        return scene('#dee4fe',layer(strip,'rotate(-9 180 100)','slide'))
    if s=='canva-bg':
        board=''.join(box(180+i*15,j*15,15,15,0,'#edecf4' if (i+j)%2 else white) for i in range(12) for j in range(14))
        color=shade('petal','#ffec80','#ff6f56','#ae258d')
        petals=''.join(f'<ellipse cx="180" cy="58" rx="28" ry="43" fill="{color}" transform="rotate({i*45} 180 100)"/>' for i in range(8))
        return scene('#663ee8',board+layer(petals+circle(180,100,24,'#feea87'),'','spin')+line('M180 0v200',white)+circle(180,102,16,black)+line('M176 98l-4 4 4 4m8-8 4 4-4 4',white))
    if s=='snazzy-maps':
        paths=line('M-25 172Q94 116 188 160T401 45','#8fc8fe',36)
        paths+=line('M-40 24L291 110 390 99M120 -32L78 240M212 0L175 230M235 -36L378 122M-3 101L28 42M0 126L260 189M9 85L376 170M35 0L16 200',white,6)
        paths+=line('M-33 113L87 130Q96 133 102 104L110 62 180 80','#1e62d8',5)
        pin='<path d="M180 89Q147 60 147 40a33 33 0 0166 0q0 18-33 49" fill="#ec3e55"/>'+circle(180,39,12,white)
        return scene('#e1edd5',paths+layer(pin,'translate(0 10)'))
