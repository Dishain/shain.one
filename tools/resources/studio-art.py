"""Small self-contained material, type and illustration studies."""
from math import cos, sin, pi


def art(slug):
    defs = ['<filter id="@s" x="-60%" y="-70%" width="220%" height="260%">'
            '<feDropShadow dx="0" dy="7" stdDeviation="7" flood-color="#141127" flood-opacity=".22"/>'
            '<feDropShadow dx="0" dy="1.5" stdDeviation=".9" flood-opacity=".12"/></filter>']
    sh = 'filter="url(#@s)"'
    W, K = '#fff', '#191923'

    def grad(colors, radial=False, x='.28', y='1'):
        i = len(defs)
        cs = colors.split()
        nodes = ''.join(f'<stop offset="{k/(len(cs)-1):.2f}" stop-color="#{c}"/>' for k, c in enumerate(cs))
        tag = 'radialGradient' if radial else 'linearGradient'
        pos = 'cx=".28" cy=".21" r=".83"' if radial else f'x2="{x}" y2="{y}"'
        defs.append(f'<{tag} id="@{i}" {pos}>{nodes}</{tag}>')
        return f'url(#@{i})'

    def r(x, y, w, h, radius, c, a=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{c}" {a}/>'

    def o(x, y, radius, c, a=''):
        return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{c}" {a}/>'

    def p(d, c, w=0, a=''):
        attrs = f'fill="none" stroke="{c}" stroke-width="{w}"' if w else f'fill="{c}"'
        return f'<path d="{d}" {attrs} {a}/>'

    def text(x, y, s, size, c, weight=600, font='Arial,sans-serif', spacing=-2):
        return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" letter-spacing="{spacing}" font-weight="{weight}" fill="{c}">{s}</text>'

    def g(body, transform):
        return f'<g transform="{transform}">{body}</g>'

    def move(body, effect='lift'):
        return f'<g class="{effect}">{body}</g>'

    def rep(n, f):
        return ''.join(f(i) for i in range(n))

    def cursor(x, y):
        return g(move(p('M0 0l32 14-13 4-6 14Z', K, 0, 'stroke="white" stroke-width="2.1" '+sh), 'slide'),
                 f'translate({x} {y})')

    def shine(x, y, scale):
        return g(move(p('M0-12Q1-1 12 0Q1 1 0 12Q-1 1-12 0Q-1-1 0-12', W), 'spin'),
                 f'translate({x} {y}) scale({scale})')

    def ball(x, y, size, c):
        return g(o(0,0,50,c)+p('M-34-18q7-14 23-19', W, 5, 'opacity=".54"'),
                 f'translate({x} {y}) scale({size/50:.2f})')

    if slug == 'unicorn-studio':
        bg = grad('1d125b 6a2af9 ec3ea8 fe9a72')
        ink = grad('50e6ff 4423ed 7426e7 ed44af fe907b fff8bd')
        ui = rep(56, lambda i: p(f'M{i*7-50} -10q{90-i*3} 91 0 110T{i*7+25} 216', ink, 10))
        ui += move(rep(30, lambda i: p(f'M-20 {35+i*2}C{214-i*4} 184 218 -14 385 {109+i*3}', '#ffe9f9', 1, 'opacity=".48"')), 'slide')
        ui += o(190,89,29,'none','stroke="white" stroke-opacity=".8"')+cursor(188,89)
    elif slug == 'spline':
        bg = grad('5b2a84 2a154d 100d27', True)
        ui = p(''.join(f'M{x} 200l130-65M{x} 200l-130-65' for x in range(-60,440,48)), '#593a88', .7)
        tube = grad('fff7da ffa9aa f751a5 8a0dd2 2b22ba', True)
        loop = ''
        for i in range(72):
            t = i*pi/36
            x, y = 180+74*sin(t), 99+49*sin(2*t)
            loop += o(round(x,1),round(y,1),round(21+5*cos(t),1),tube)
        ui += move(g(loop, 'rotate(-13 180 100)'))+shine(249,36,1.1)+shine(110,162,.7)
    elif slug == 'vectary':
        bg = grad('e7f3ff a7bfe3')
        steel = grad('d8eef7 ffffff 889ebb 36445f aab8d4', False, '1','.35')
        blue = grad('6988b5 3c567c 182340 080f20',True)
        phones = p('M119 118V92a61 61 0 1 1 122 0v26', '#363f51', 17)
        phones += p('M119 118V94a61 61 0 1 1 122 0v24', steel, 11)
        for x,angle in [(125,-13),(235,13)]:
            phones += g(r(-22,-29,42,60,18,steel,sh)+r(-4,-33,24,66,12,blue)+p('M2-22v39','#aeceec',1.8),
                        f'translate({x} 122) rotate({angle}) scale({1 if x==125 else -1} 1)')
        ui = move(phones)+r(142,162,76,23,12,W,sh)
        ui += rep(3,lambda i:o(157+23*i,173.5,8,['#496085','#ffa177','#5dccaa'][i]))+p('M153 173l3 3 5-6',W,1.7)
    elif slug == 'womp':
        bg = grad('ffe5f8 f7b7ef cf94df')
        pink = grad('fffadf ffa58c ff6273 e82480 9a26a5',True)
        violet = grad('effcff 91baff 7462ff 6a1ac1',True)
        ui = '<ellipse cx="176" cy="170" rx="79" ry="9" fill="#822b95" opacity=".19"/>'
        ui += move(ball(190,76,56,violet)+ball(247,102,33,pink)+ball(133,111,50,pink)+ball(205,128,40,pink))
        ui += move(ball(86,49,17,violet)+ball(273,53,11,pink),'slide')+shine(235,31,.85)+shine(83,126,1.1)
    elif slug == '3dicons':
        bg = grad('2149b6 382681 210f53')
        star = 'M0-67Q9-68 29-28L62-24Q81-21 62-2L43 17 47 51Q48 69 31 60L0 44-31 60Q-48 69-47 51L-43 17-62-2Q-81-21-62-24L-29-28Q-9-68 0-67Z'
        body = rep(12,lambda i:g(p(star,'#dc6618'),f'translate({12-i} {12-i})'))
        body += p(star,grad('ffffc9 ffea71 ffb21b ff8022',True),0,'stroke="#ffe681" stroke-width="2"')
        body += p('M-18-32l12-21M-55-15l23-3',W,5)+o(-11,2,5,K)+o(13,2,5,K)+p('M-6 15q7 8 14 0',K,3)
        ui = g(move(body,'pop'), 'translate(177 95) rotate(-13)')+shine(77,81,1.3)+shine(267,46,1)+shine(282,129,.65)
    elif slug == 'shapefest':
        bg = grad('eefbd2 b2dfb6')
        mint = grad('faffd6 c0ff71 76cd68 328b59',True)
        a = 'M-48 50L-4-48Q0-56 4-48L48 50M-31 16H31'
        ui = move(ball(237,102,57,mint))
        letter = rep(14,lambda i:g(p(a,'#993e66',29),f'translate({13-i} {13-i})'))+p(a,grad('ffd1a7 fe8377 ef445c'),29)
        ui += g(move(letter),'translate(139 93) rotate(-8)')+ball(245,141,29,grad('ffffff 99def4 4b8af0 5950bc', True))
    elif slug == 'turbosquid':
        bg = grad('333b45 101a27')
        ui = ''
        for j in range(6):
            t, u = j*pi/3, (j+1)*pi/3
            def pos(a, radius):
                return f'{180+radius*cos(a):.1f} {100+radius*sin(a):.1f}'
            a,b,c,d = pos(t,90),pos(u,90),pos(t+.51,53),pos(u+.51,53)
            face = ['#fa7f54','#de5430','#ff9040','#fff3ba','#ffbd5f','#ed6129'][j]
            ui += p(f'M{a}L{b} {c}Z',face)+p(f'M{c}L{b} {d}Z',face,0,'opacity=".68"')+p(f'M{c}L{d} 171 87Z', face)
            ui += p(f'M{a}L{b} {c} {a}M{c}L{d} 171 87Z', W, .85, 'opacity=".72"')
        ui = move(ui,'spin')+p('M59 60V33h27M274 33h27v27M59 140v27h27M274 167h27v-27', '#8198ad', 2)
    elif slug == 'iconscout':
        bg = grad('ebf2ff b0d1ff')
        ui = ''
        for x,c,k,path in [(93,'#634afa',-12,'M-19-11h38v25h-38zM-18-10L0 3l18-13'),
                           (267,'#21b694',12,'M-19 0l11 11 26-25'),(180,'#ff815a',0,'M0 19L-17 2a11 11 0 0 1 17-14 11 11 0 0 1 17 14Z')]:
            ui += g(move(r(-41,-41,82,82,25,W,sh)+o(0,0,30,c)+move(p(path,W,3.8),'pop')),f'translate({x} {87 if not k else 105}) rotate({k})')
    elif slug == 'manypixels':
        bg = '#fff2db'
        ui = o(181,99,81,'#f9d192')+r(89,42,182,117,12,W,sh)
        ui += r(100,53,160,95,8,'#fff6ed')+o(210,81,17,'#ffb937')
        ui += p('M100 140l42-51 26 28 20-10 42 41H108q-8 0-8-8','#ed7345')
        ui += p('M144 148l81-48 35 21v19q0 8-8 8Z','#593c86')
        ui += move(r(127,133,109,35,18,W,sh)+rep(4,lambda i:o(146+i*23,151,9,['#ffb937','#ed7345','#593c86','#94cdb8'][i])))+cursor(204,147)
    elif slug == 'getillustrations':
        bg = grad('92c4ff e2eeff')
        ui = o(232,78,50,'#ffd168')+p('M48 154q28-68 67-30t-34 25q-23-8 9-30t96-9', K,1.8,'stroke-dasharray="4 5"')
        plane = p('M100 70l159-29-83 103-19-43Z',W,0,'stroke="#20245f" stroke-width="3"')
        plane += p('M157 101l102-60-89 74-15 24Z','#706ee8',0,'stroke="#20245f" stroke-width="3"')
        ui += move(plane,'slide')+shine(101,51,1)+shine(250,142,1.3)
    elif slug == 'shutterstock':
        bg = grad('48367f dc6d7f ffd381')
        ui = move(o(241,86,39,'#ffeba0'))+p('M0 63L77 102 125 71 206 123 287 98 360 63V200H0Z','#853963')
        ui += p('M0 90l102 40 77-28 43 23 138-25v100H0Z','#4c3066')
        ui += p('M0 109L85 146 159 131 212 162 290 140 360 113V200H0Z','#231c43')
        ui += p('M120 16v168M240 16v168M21 67H339M21 133H339',W,1,'opacity=".45"')
        ui += move(p('M32 46V27h20M308 27h20v19M32 154v19h20M308 173h20v-19',W,2))
    elif slug == 'getty-images':
        bg = grad('a2aeae eef3ef')
        ui = p('M0 200L210 12 360 89V200Z','#eae9e2')+p('M210 12v188h150V89Z','#293337')
        ui += rep(14,lambda i:p(f'M{210-i*15} {13+i*13.4:.1f}v185','#727d79',3))
        ui += rep(9,lambda i:p(f'M{220+i*17} {20+i*8.7:.1f}v181','#131b1c',9))
        ui += move(o(91,61,24,'#fb6344'))+r(40,22,280,156,0,'none','stroke="white" stroke-width="2"')
    elif slug == 'inter':
        bg = '#f0f1f3'
        ui = p('M0 51h360M0 150h360M0 98h360M60 0v200M300 0v200','#acb4c6',1,'stroke-dasharray="3 4"')
        ui += move(text(58,125,'0123',97,K,640,'Inter,Arial,sans-serif',-3))
        ui += r(60,139,142,23,5,'#2c62ff')+text(71,155,'Tabular figures',14,W,550,'Inter,Arial,sans-serif',.1)
    elif slug == 'fontsinuse':
        bg = grad('fad9b8 eeb287')
        ui = g(r(83,49,196,118,3,'#212530',sh)+text(92,131,'form',65,'#ffd448',700,'Georgia,serif'),'rotate(8 181 110)')
        front = r(102,34,142,135,3,'#f2443c',sh)+p('M111 34v135','#9e2826',2)
        front += text(119,103,'R',77,'#ffe9c9',700,'Georgia,serif')+text(171,148,'g',89,'#ffe9c9',700,'Georgia,serif')
        front += p('M124 147h39M124 153h25M195 51h35','#fce0bd',2)
        ui += g(move(front),'rotate(-12 173 101)')
    elif slug == 'typewolf':
        bg = '#e9e3ce'
        ui = text(49,134,'Ag',106,'#293527',400,'Georgia,serif',-9)+p('M184 38v124','#777663',1)
        ui += text(201,83,'Ag',52,'#d0482a',800,'Arial,sans-serif',-4)
        ui += move(text(201,145,'Ag',52,'#272d21',500,'Courier,monospace',-4))
    elif slug == 'rotato':
        bg = grad('3d245e 100d20')
        ui = rep(3,lambda i:f'<ellipse cx="180" cy="103" rx="{131+8*i}" ry="{35+6*i}" transform="rotate(-17 180 103)" fill="none" stroke="#984584"/>')
        phone = r(138,19,84,163,15,'#9979a3',sh)+r(141,16,84,163,15,K)
        phone += r(145,20,76,155,12,grad('3647ac d3449e ff6b34 ffbc59'))
        phone += r(169,25,26,6,3,K)+p('M168 169h30',W,2)
        phone += move(o(183,97,19,'#35192d')+p('M179 89l12 8-12 8Z',W),'pop')
        ui += g(move(phone),'rotate(26 180 100)')+shine(250,51,1.3)+shine(109,127,.77)
    elif slug == 'mockup-world':
        bg = grad('f9f3dd cbc1a3')
        box = p('M84 67L172 24 273 56 185 103Z','#f4e3bf')+p('M84 67L185 103V182L84 141Z','#dbb47e')
        box += p('M185 103L273 56V133L185 182Z','#a77951')
        box += p('M120 49l28-13 103 33v39l-29 16V84Z','#de5931')
        box += p('M101 99l57 21m-57-10 40 15',K,6)+p('M101 123l24 9',K,2.4)
        ui = move(box)
    elif slug == 'shots':
        bg = grad('9c8fff 5640df 2c1e98')
        ui = r(73,30,214,133,10,K,sh)+r(79,36,202,121,5,W)
        ui += p('M95 50h20M218 50h15m10 0h19',K,3)+p('M96 80h75M96 93h52', K,8)
        ui += r(92,116,43,17,9,K)+p('M104 124h19',W,2)
        ui += move(ball(227,103,37,grad('ffeab0 fe7e8f c433a4 7047cd',True)))
        ui += r(46,160,268,9,4,grad('f4f4f6 a1a6bd 656481'),sh)+r(160,160,40,4,2,'#84859b')
    else:
        return None

    return ('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="200" viewBox="0 0 360 200" '
            'aria-hidden="true" stroke-linecap="round" stroke-linejoin="round"><defs>'+
            ''.join(defs)+'</defs>'+r(0,0,360,200,0,bg)+ui+'</svg>').replace('@', 'res-'+slug+'-')
