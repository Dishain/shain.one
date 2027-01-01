"""Small self-contained UI studies for the resource index."""
def art(slug):
    defs = ['<filter id="@s" x="-60%" y="-70%" width="220%" height="260%"><feDropShadow dx="0" dy="7" stdDeviation="7" flood-color="#141223" flood-opacity=".22"/><feDropShadow dx="0" dy="1.5" stdDeviation="1.1" flood-opacity=".16"/></filter>']
    shadow='filter="url(#@s)"'
    W,B='#fff','#101014'
    def g(colors,rad=''):
        i=len(defs)
        tag='radialGradient' if rad else 'linearGradient'
        a=rad or 'x2="0" y2="1"'
        colors=colors.split()
        stops=''.join(f'<stop offset="{n/(len(colors)-1):.3f}" stop-color="#{c}"/>' for n,c in enumerate(colors))
        defs.append(f'<{tag} id="@{i}" {a}>{stops}</{tag}>')
        return f'url(#@{i})'
    def r(x,y,w,h,t,c,a=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{t}" fill="{c}" {a}/>'
    def o(x,y,d,c,a=''):
        return f'<circle cx="{x}" cy="{y}" r="{d}" fill="{c}" {a}/>'
    def p(d,c,w=0,a=''):
        style=f'fill="none" stroke="{c}" stroke-width="{w}"' if w else f'fill="{c}"'
        return f'<path d="{d}" {style} {a}/>'
    def t(x,y,z,c,s,a=''):
        return f'<text x="{x}" y="{y}" font-family="Helvetica Neue,Arial,sans-serif" font-size="{z}" fill="{c}" text-anchor="middle" {a}>{s}</text>'
    def group(body,a='class="lift"'):
        return f'<g {a}>{body}</g>'
    def grid(c):
        defs.append(f'<pattern id="@g" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0V22" stroke="{c}" fill="none"/></pattern>')
        return r(0,0,360,200,0,'url(#@g)')
    def star(x,y,z,c):
        return p(f'M{x} {y-z}q0 {z} {z} {z}q-{z} 0 -{z} {z}q0 -{z} -{z} -{z}q{z} 0 {z} -{z}',c)
    center='cx=".5" cy=".46" r=".65"'
    if slug=='shadcn-ui':
        bg=g('313135 121214 08080a',center)
        edge='stroke="#49494b"'
        ui=grid('#353537')
        f=g('303032 171719')
        tile=r(73,45,95,67,16,f,edge)+r(176,45,111,67,16,f,edge)+r(73,120,214,36,13,f,edge)
        ui+=group(tile,shadow)+p('M104 93l30-30M119 94l16-16',W,5)
        ui+=r(193,66,43,25,14,W)+o(223,78.5,9,B,'class="slide"')
        ui+=r(246,68,21,21,5,W)+p('M251 78l4 4 7-8',B,2.4)
        ui+=p('M92 138H267','#48484b',5)+p('M92 138H212',W,5)+o(212,138,8,W,'class="slide"')
    elif slug=='lovable':
        bg=g('fff5db ffe1ea f0e6ff d1dbff')
        d='M121 158V74a35 35 0 0 1 70 0v13h14a35.5 35.5 0 0 1 0 71Z'
        f=g('ffac20 ff7900 ff383e ee5ec4 a568fa 4075ff','cx=".73" cy=".08" r="1.04"')
        ui=group(p(d,'#5e4ce6',0,'transform="translate(0 4)" '+shadow)+p(d,f)+p('M126 85V74A30 30 0 0 1 173 49',W,2,'opacity=".36"'))
    elif slug=='v0':
        bg='#030303'
        ui=''.join(p(f'M{x} 200L{x+200} 0','#161616',1) for x in range(-200,360,22))
        ui+=group(p('M107 80h20l34 34V80h13v47q0 15-12 8ZM194 67h38q16 0 16 16v39h-13V90l-33 33h33v13h-39q-15 0-15-16V80h13v32l32-32h-32Z',W))
    elif slug=='uiverse':
        bg=g('512170 251236 0d0915',center)
        ui=group(o(180,100,60,g('706188 151220'))+o(180,100,58,'#101019')+o(180,100,53,g('493b63 211d2b 332644')),shadow)
        glow=p('M162 81a26 26 0 1 0 36 0M180 69v29','#d6b7ff',6)
        defs.append('<filter id="@b" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="6"/></filter>')
        ui+=group(group(glow,'filter="url(#@b)"')+glow)
    elif slug=='aceternity-ui':
        bg='#06071a'
        f=g('0b102b 4643c1 63e8ff e546de 131126')
        ui=group(''.join(p(f'M-10 {73+i*3}C122 {220-i*2} 236 {-98+i*6} 372 {109+i*2}',f,1.3,'opacity=".76"') for i in range(23)))
        ui+=r(116,76,128,48,25,B,'stroke="#b8b2f3" '+shadow)+star(143,100,12,W)+p('M166 100h47m-8-8 8 8-8 8',W,2.8)
    elif slug=='halaska-ui':
        bg='#efece5'
        ui=r(57,61,246,78,23,W,shadow)+star(87,100,15,B)
        ui+=group(''.join(p(f'M{117+i*6} {100-h}v{h*2}',B,3) for i,h in enumerate([2,4,8,7,18,11,15,4,6,12,22,12,6,3,7,15,9,3,5,2])))
        ui+=o(268,100,19,B)+r(261,93,14,14,4,W)
    elif slug=='beui':
        bg=g('ffdbef ffbcae eb7168')
        ui=group(r(76,49,208,102,29,g('fff5f0 ffe1e6'),'stroke="white"'),shadow)
        ui+=p('M104 78h152','#edc8cb',4)+p('M104 78h53','#da4456',4)+o(157,78,6,'#da4456','class="slide"')
        ui+=group(p('M171 99h6v24h-6ZM183 99h6v24h-6ZM142 102v18l-13-9ZM128 102v18h-3v-18ZM218 102v18l13-9ZM232 102v18h3v-18Z',B))
    elif slug=='rare-ui':
        bg=g('414951 1a1e22 101113',center)
        ui=r(91,26,178,148,30,B,shadow)+r(102,80,156,40,12,'#333339')
        for x,v in [(144,7),(216,33)]:
            ui+=group(''.join(t(x,110+34*j,28,W if j==0 else '#686870',f'{v+j:02}') for j in [-1,0,1]))
        ui+=o(180,96,2,W)+o(180,106,2,W)
    elif slug=='lightswind-ui':
        bg=g('dbf1ff 97bef6')
        ui=r(75,35,210,130,19,W,shadow)+t(126,72,23,B,'+28%','font-weight="600"')
        ui+=p('M240 67l8-8 6 6 12-12M257 53h9v9','#4f54df',2.6)
        ui+=group(''.join(r(94+13*i,146-h,9,h,4,'#5861eb' if i in (8,9,10) else '#c6d2fb') for i,h in enumerate([17,32,28,40,24,34,41,46,54,60,49,29,44,55])))
    elif slug=='cursify':
        bg='#c5fb63'
        ui=''
        d='M-26-33 31-4 9 2 22 24 11 31-2 8-17 26Z'
        for i,c in enumerate(['#a1ce6b','#81ae66','#4e774f','#29432c',B]):
            ui+=group(p(d,c,0,('stroke="white" stroke-width="3" '+shadow) if i==4 else ''),f'transform="translate({111+i*34} {126-i*i*3}) rotate({-21+i*6})"')
        ui=grid('#aee755')+group(ui,'class="slide"')
    elif slug=='google-stitch':
        bg='#ecf1f8'
        ui=''
        for x,a,c in [(124,-13,'#c8d8ff'),(236,13,'#bdebd9'),(180,0,'#ffdea6')]:
            phone=r(-36,-67,72,134,14,W,shadow)+r(-31,-61,62,70,10,c)+r(-10,-58,20,4,2,B)+star(0,-24,18,W)+r(-28,17,45,5,2,B)+r(-28,28,55,3,1,'#cacdd0')+r(-28,39,56,17,8,B)
            ui+=group(phone,f'transform="translate({x} 102) rotate({a})"')
        ui=group(ui)
    elif slug=='relume':
        bg='#edeaf9'
        ui=grid('#ded9ee')+p('M180 69v46M88 115v-19q0-5 5-5h174q5 0 5 5v19','#8075b1',1.8)
        for x,y,c in [(145,30,'#282337'),(53,115,W),(145,115,W),(237,115,W)]:
            ui+=group(r(x,y,70,46,7,c,shadow)+r(x+8,y+9,33,5,2,'#ac8cfb')+r(x+8,y+21,54,16,3,'#e1d7ed' if y>50 else '#54476a'))
    elif slug=='figr':
        bg='#182044'
        ui=grid('#26315b')+p('M54 100h64M175 100c54 0 14-50 74-50M175 100c54 0 14 50 74 50','#858fff',3)
        ui+=o(54,100,10,W)+group(r(116,70,60,60,12,'#7985ff',shadow)+star(146,100,21,W))
        ui+=o(265,50,21,'#92f3c1')+o(265,150,21,'#ffbe99')+p('M256 49l7 7 11-13M258 143l14 14m0-14-14 14',B,3)
    elif slug=='impeccable':
        bg='#f6f1e7'
        ui=t(167,128,93,B,'Aa','style="font-family:Georgia,serif"')
        ui+=p('M80 66h184M80 128h184M101 47v104M233 47v104','#ea6a54',1,'stroke-dasharray="4 3"')
        ui+=group(o(240,131,19,'#ff5031',shadow)+p('M232 131l6 6 10-12',W,3))
    elif slug=='krea':
        bg=g('191c25 050509')
        f=g('ffbd9d de699d 9160ef 4ba9fd 98fdee')
        ui=group(''.join(f'<ellipse cx="180" cy="90" rx="86" ry="38" fill="none" stroke="{f}" stroke-width="2.4" transform="rotate({i*4} 180 100)"/>' for i in range(40)),'class="spin"')
    elif slug=='midjourney':
        bg=g('7666a2 ee8990 ffd6ae')
        ui=o(180,100,65,'#ffe9c3')
        ui+=p('M0 128q54-24 109 1t99 1 152-10v80H0Z','#7b6178')+p('M0 148q63 24 176 7t184 1v44H0Z','#443c5a')
        ui+=group(p('M129 130h108l-14 11h-78ZM180 42l-44 80h44ZM186 50v72h39Z',B)+p('M182 40v93',B,2))
        ui+=p('M128 149h85m-67 9h52m-55 10h71m-55 11h30','#f6a287',2.4)
    else:
        return None
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round"><defs>'+''.join(defs)+'</defs>'+r(0,0,360,200,0,bg)+ui+'</svg>').replace('@','res-'+slug+'-')
