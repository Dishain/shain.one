"""Self-contained interface studies. Each graphic is scoped to its card."""
from math import sin, cos

def art(slug):
    s = slug
    W,K,G='fff','191922','e5e6ee'
    def rect(x,y,w,h,r=3,c=G):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#{c}"/>'
    def dot(x,y,r,c=W):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#{c}"/>'
    def text(x,y,t,z=11,c=K,b=650):
        return f'<text x="{x}" y="{y}" fill="#{c}" font-size="{z}" font-weight="{b}" letter-spacing="{-z*.045:.2f}">{t}</text>'
    def line(d,c=K,w=2,f='none'):
        return f'<path d="{d}" fill="{f}" stroke="#{c}" stroke-width="{w}"/>'
    def group(a,transform='',motion='',shade=False):
        sh=f' filter="url(#{s}-shadow)"' if shade else ''
        return f'<g transform="{transform}"{sh}><g class="{motion}">{a}</g></g>'
    def card(a='',x=51,y=22,w=258,h=156,c=W,r=16,m='',turn=0):
        return group(rect(x,y,w,h,r,c)+a,f'rotate({turn} {x+w/2} {y+h/2})',m,True)
    def repeat(n,fn):
        return ''.join(fn(i) for i in range(n))
    def grad(id,a,b,x=1,o=1):
        return f'<linearGradient id="{s}-{id}" x2="{x}" y2="1"><stop stop-color="#{a}"/><stop offset="1" stop-color="#{b}" stop-opacity="{o}"/></linearGradient>'
    def fill(id):
        return f'url(#{s}-{id})'
    def bars(x,y,c=G,gap=11):
        return repeat(3,lambda i:rect(x,y+gap*i,(61,42,49)[i],5,2,c))
    def pointer(x,y):
        return group(line('M0 0L7 29L13 21L20 35L27 31L20 18L31 16Z',W,2.4,'#16161e'),f'translate({x} {y})','slide',True)
    def grid():
        return repeat(4,lambda i:rect(70,77+24*i,220,1))
    details=''
    if s=='mixpanel':
        bg='7a40f5','371282'
        v='7951ff'
        details=grad('area','b09aff',v,0,0)
        d='M70 135C87 135 89 107 104 111S120 128 137 105S156 104 167 95S185 65 202 77S220 89 231 75S245 44 259 60S276 57 290 49'
        a=card(grid()+text(69,47,'Retention',12)+text(69,69,'84.2%',21)+
            line(d+'V151H70Z',v,0,fill('area'))+line(d,v,3.8)+
            line('M70 146Q92 142 102 132T137 129T169 118T212 125T253 112T290 93','19bdb4',2.8)+
            rect(247,51,1,98,0,v)+dot(247,54,7,v)+dot(247,54,3.5))
        a+=card(text(222,108,'+32.6%',14,W),210,88,74,30,K,8,'lift')
    elif s=='amplitude':
        bg='0c77ff','002fc8'
        cols=(100,73,55,34)
        a=card(text(70,48,'Conversion',14)+text(250,48,'34%',16,'145afa'))
        for i,k in enumerate(cols):
            x=70+i*59
            if i<3:a+=line(f'M{x+42} {156-k}l17 {k-cols[i+1]}V156h-17Z',W,0,'#daebff')
        a+=group(''.join(rect(70+59*i,156-k,43,k,5,('0e50ff','277aff','299fff','00bdff')[i])+
            text(79+59*i,173-k,str(k)+'%',10,W) for i,k in enumerate(cols)),'','lift')
    elif s=='firebase-analytics':
        bg='fff5cf','ffa94e'
        a=card(''.join(rect(194,64+i*32,10,10,3,c)+rect(212,66+i*32,w,6) for i,(w,c) in
              enumerate([(70,'fa6126'),(48,'ffb71c'),(57,'865ffe')]))+text(95,108,'6.8k',22))
        arcs=''.join(f'<circle r="43" fill="none" stroke="#{c}" stroke-width="19" stroke-dasharray="{w} 280" transform="rotate({ang})"/>' for ang,w,c in [(-90,136,'fa6126'),(101,68,'ffb71c'),(203,43,'865ffe')])
        a+=group(arcs,'translate(118 100)','spin')
    elif s=='fullstory':
        bg='ffbbb0','ef605b'
        a=card(bars(74,54)+bars(74,99)+rect(155,49,131,84,8,'ffe2de')+
            line('M84 56C75 177 249 43 219 123','f25152',3)+
            rect(65,145,230,21,10,K)+rect(93,154,183,3)+rect(93,154,89,3,2,'ff776a')+
            dot(182,155,4)+text(76,159,'Ⅱ',10,W))+dot(219,123,12,'ff7065')+pointer(219,123)
    elif s=='uxcam':
        bg='112655','2378f6'
        details=f'<radialGradient id="{s}-heat"><stop stop-color="#fc1130"/><stop offset=".34" stop-color="#ffac00"/><stop offset=".61" stop-color="#fcfc40" stop-opacity=".85"/><stop offset="1" stop-color="#18e5e9" stop-opacity="0"/></radialGradient>'
        heat=lambda x,y,r:dot(x,y,r).replace('#fff',fill('heat'))
        a=card(repeat(4,lambda i:rect(124,29+54*i,42,42,9,'acbfee')+bars(174,35+54*i,'94a9d8'))+
            group(heat(146,49,44)+heat(194,96,59)+heat(189,144,31)+heat(143,161,22),'','slide')+
            rect(160,10,44,10,5,K),108,-2,144,260,'e4edff',23,turn=12)
    elif s=='navbar-gallery':
        bg='d3e2ff','99aefe'
        a=''
        for i,(x,y,c,f) in enumerate([(48,30,W,K),(26,79,K,W),(60,128,'e2ff79',K)]):
            a+=card(text(x+14,y+26,('Orbit®','✱','Forma')[i],15,f)+
                repeat(3,lambda j:rect(x+79+j*34,y+19,24,4,2,f))+
                rect(x+193,y+8,55,25,14,f)+text(x+204,y+24,'Start ↗',10,c),x,y,264,41,c,[22,10,22][i])
        a+=pointer(243,102)
    elif s=='footer':
        bg='cddaef','a6b0bd'
        a=card(text(54,58,'Contact',11,W)+bars(145,48,'646573',9)+bars(237,48,'646573',9)+
            rect(54,87,252,1,0,'4f5056')+text(50,161,'Studio',74,W)+
            group(line('M275 136L301 110M280 110H301V131','ceff59',4),'','lift'),35,22,290,159,'191a1f',13)
    elif s=='awwwards':
        bg='efff83','acfb22'
        art=repeat(17,lambda i:f'<ellipse rx="101" ry="33" fill="none" stroke="#bdfa48" stroke-width="2.4" transform="rotate({i*7})"/>')
        a=card(text(67,66,'W.',30,W,900)+text(71,158,'SOTD',10,W)+
            group(art,'translate(210 101) scale(.78)','spin'),41,18,278,164,'161713',9,turn=-6)
    elif s=='one-page-love':
        bg='ffcfdf','ff7899'
        details=grad('love','ff436b','b00027')
        heart=line('M0 55C-8 43-59 12-59-19C-59-56-20-64 0-39C20-64 59-56 59-19C59 12 8 43 0 55Z',W,0,fill('love'))
        a=card(text(71,52,'●  Love',10,'e70036')+text(68,95,'All in',37)+text(68,128,'one.',37)+
            rect(70,142,67,16,8,K)+text(78,153,'Explore   →',9,W)+rect(266,45,19,2,1,K)+rect(266,50,19,2,1,K)+
            group(heart+line('M-42-19Q-41-34-27-35','ff91ab',6),'translate(234 104) rotate(12)','lift',True))
    elif s=='landbook':
        bg='cdd8b8','759878'
        def hills(y):
            return ''.join(line(f'M-10 95Q30 {y+i*17} 73 {y+i*17+10}T151 {y+i*17}V145H-10Z',W,0,'#'+c)
                 for i,c in enumerate(('adc6a0','538373','155653')))
        a=card(text(17,85,'Aa',49,'264f4b')+bars(17,101,'95b2a1'),0,31,114,142,'fffddb',10,turn=-9)
        a+=card(dot(287,89,44,'943120')+dot(287,89,29,'ffce8b')+dot(287,89,18,'943120'),242,36,113,139,'ff936a',10,turn=8)
        a+=card(text(109,57,'Terra',28,'175854')+dot(226,66,21,'ffc969')+
            group(hills(38),'translate(110 24)'),90,15,180,167,'f5f4e3',10,'lift')
    elif s=='baymard':
        bg='d3f0ef','6ec6cc'
        a=card(text(80,54,'Your cart',19)+rect(80,66,66,63,10,'ffe8bd')+bars(158,76)+
            rect(81,142,195,22,10,'187668')+text(154,157,'Checkout',11,W)+
            line('M95 115L99 84H126L131 115Z',K,0,'#e47316')+
            line('M106 91V83A7 7 0 0 1 120 83V91','964711',3)+text(241,86,'$48',16))
        a+=group(dot(277,42,23,'137768')+line('M267 42L274 49L287 35',W,4),'','lift',True)
    elif s=='really-good-emails':
        bg='ffe8da','ffa791'
        a=card(dot(80,68,31,'3870fb')+bars(43,119),22,33,117,166,W,8,turn=-10)
        a+=card(text(259,89,'50',52)+text(280,113,'% off',16)+bars(263,131,'8ba337'),221,34,113,166,'cdff56',8,turn=10)
        a+=card(text(123,46,'Fresh',31,W)+text(124,72,'drops.',31,W)+dot(181,133,37,'ffb43d')+
                line('M185 99Q193 77 221 82Q207 105 185 99',K,0,'#204628')+rect(141,178,78,13,9,W),110,14,140,201,'ec3f29',9,'lift')
    elif s=='userbrain':
        bg='f4edff','c6b6ff'
        wave=''.join(rect(97+5*i,102-h/2,3.5,h,2,'6846ed' if i<23 else 'dcd3ff') for i in range(39)
              for h in [round(8+abs(sin(i*.33)*cos(i*.82))*52)])
        a=card(dot(70,102,17,'6443e9')+line('M66 95V109L77 102Z',W,0,'#fff')+group(wave,'','slide'),
            34,60,292,84,W,23)
        a+=card(text(194,47,'0:24',13,W),181,28,52,28,K,10,'lift')
    elif s=='usertesting':
        bg='043080','1672ea'
        a=card(rect(63,47,114,82,9,'ffe4ba')+dot(121,96,23,'ae6b47')+
            line('M98 96Q91 62 121 63Q151 60 144 92L123 78Q118 89 98 96',K,0,'#332438')+
            line('M80 129Q121 91 160 129',K,0,'#574dd9')+rect(185,47,112,82,9,'e4ebff')+
            bars(201,67,'9cb3ed')+rect(201,106,77,12,6,'3264ef')+
            dot(151,153,12,'273650')+dot(209,153,12,'273650')+dot(180,153,12,'f55058')+
            rect(149,146,4,9,2,W)+line('M146 152a5 5 0 0 0 10 0M151 157v3',W,1.3)+
            rect(202,149,9,8,2,W)+line('M212 151l4-2v8l-4-2Z',K,0,'#fff')+
            line('M174 154Q180 149 186 154',W,3),47,27,266,150,'0a1836')
        a+=pointer(246,108)
    elif s=='loop11':
        bg='e5faf3','8bddcc'
        a=card(line('M90 123H126Q142 123 142 105V86Q142 69 159 69H178Q196 69 196 89V107Q196 124 211 124H253','13aa91',5)+
            dot(90,123,12,'112e48')+dot(173,69,12,'14ab89')+dot(173,69,5)+dot(253,124,23,'0cb691')+
            group(line('M243 124L250 131L263 117',W,4),'','lift')+text(72,59,'01 → 03',15))
    elif s=='userfeel':
        bg='ffce55','ff9052'
        def face(i):
            x=82+i*65
            f=dot(x,98,28,['ff845f','ffbe44','c5e575','58dbb0'][i])+dot(x-9,92,3,K)+dot(x+9,92,3,K)
            return group(f+line(f'M{x-9} 106q9 {i*7-8} 18 0',K,3),'','lift' if i==3 else '')
        a=card(repeat(4,face),33,49,294,101,'fffdf6',30)+pointer(284,117)
    else:
        return None
    return (f'<svg viewBox="0 0 360 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" preserveAspectRatio="xMidYMid slice" font-family="Arial,sans-serif" stroke-linecap="round" stroke-linejoin="round">'
            f'<defs>{grad("bg",*bg)}{details}<filter id="{s}-shadow" x="-60%" y="-85%" width="220%" height="300%"><feDropShadow dy="6" dx="0" stdDeviation="7" flood-color="#141028" flood-opacity=".20"/></filter></defs>'
            f'<path fill="{fill("bg")}" d="M0 0H360V200H0Z"/>{a}</svg>')
