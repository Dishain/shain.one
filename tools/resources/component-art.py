"""Original interface details for the second batch of component libraries."""
def art(slug):
    defs=['<filter id="@s" x="-60%" y="-70%" width="220%" height="260%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#141223" flood-opacity=".22"/><feDropShadow dx="0" dy="1.5" stdDeviation="1.1" flood-opacity=".14"/></filter>']
    sh='filter="url(#@s)"'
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
    center='cx=".5" cy=".46" r=".65"'
    if slug=='uimaxxing':
        bg=g('484c52 1d2022 08090a',center)
        mat=r(57,56,246,88,17,'#151616','stroke="#5c5b5c" '+sh)+r(63,62,234,76,13,'#050706')
        defs.append('<pattern id="@m" x="0" y="0" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="2.66" fill="#221d1a"/></pattern>')
        dots=''
        for k,rows in enumerate([(14,17,19,21,25,17,14),(14,17,17,14,17,17,14),(14,17,1,2,4,8,31),(14,17,1,6,1,17,14)]):
            for j,row in enumerate(rows):
                for i in range(5):
                    if row & (16>>i): dots+=o(84+48*k+24*(k>=2)+8*i,76+8*j,2.7,'#ff9945')
        ui=mat+r(65,65,230,70,10,'url(#@m)')+dots+group(o(180,92,3,'#ff9945')+o(180,108,3,'#ff9945'))
    elif slug=='orbkit':
        bg=g('6a4589 27104b 08061b 050515',center)
        body=o(180,100,65,g('9cb6ff 3376ff 2c147c 170540 703ac9','cx=".38" cy=".16" r=".88"'),sh)
        defs.append('<clipPath id="@c"><circle cx="180" cy="100" r="65"/></clipPath><filter id="@blur"><feGaussianBlur stdDeviation="6"/></filter>')
        waves=''
        for i,c in enumerate(['#ff8fd1','#67e8ff','#bbabff']):
            d=f'M100 {92+i*12}C151 {15+i*19} 192 {218-i*15} 254 {71-i*12}'
            waves+=p(d,c,13,'filter="url(#@blur)"')+p(d,W,1.3,'opacity=".68"')
        ui=body+group(group(waves,'class="spin"'),'clip-path="url(#@c)"')+o(180,100,64.5,'none','stroke="#d8bdff" stroke-opacity=".53"')
    elif slug=='bencho':
        bg=g('fff5d8 f1e6cd d3c6b0',center)
        ui=r(90,22,180,156,22,g('f5efe3 d7cebf'),'stroke="white" '+sh)
        for i in range(-13,14):
            ui+=p('M180 44v'+('9' if i%3==0 else '5'),'#322e2a',1.8,f'transform="rotate({i*10} 180 106)"')
        ui+=o(180,106,46,'#3a352f',sh)+o(180,103,43,g('474743 181a19'))
        ui+=group(o(180,103,35,'#242622')+p('M180 103m23-22 8-8','#ff6217',5),'class="spin"')
        ui+=o(110,40,4,'#ff6616')+p('M117 147h8m109 0h8m-4-4v8',B,2)
    elif slug=='libraries-dev':
        bg='#10141d'
        defs.append('<filter id="@glow" x="-.5" y="-.8" width="2" height="2.6"><feGaussianBlur stdDeviation="8"/></filter>')
        rim=g('dfc9ff 7488ff 353958 252b39 97e7fd')
        ui=r(76,66,208,68,34,rim,'filter="url(#@glow)"')+r(76,66,208,68,34,rim)+r(78,68,204,64,32,g('232938 0c0f17'))
        ui+=group(''.join(p(f'M{112+8*i} {100-h}v{2*h}','#d0d6ff',4) for i,h in enumerate([2,4,3,7,14,8,3,6,17,21,13,9,5,12,8,4,3,2])))
        ui+=group(p('M105 67h58',W,2,'opacity=".9"'),'class="slide"')
    elif slug=='beautiful-ui':
        bg='#efeee9'
        ui=r(75,36,210,128,20,W,sh)
        ui+=r(92,54,30,30,9,'#eff0ff')+p('M107 59q0 10 10 10-10 0-10 10 0-10-10-10 10 0 10-10','#5344c6')
        ui+=r(133,60,106,7,4,B)+r(133,74,78,5,2,'#b1b1b9')+p('M92 101h176','#ececed',1)
        ui+=r(92,115,82,33,10,'#f3f2f1')+p('M128 126l10 10m0-10-10 10','#58595b',2.4)
        ui+=group(r(181,115,87,33,10,B)+p('M217 131l5 5 10-10',W,2.6))
    elif slug=='kobra':
        bg=g('21272b 111213')
        ui=''
        for i,n in enumerate('748'):
            x=68+i*58
            ui+=r(x,68,50,64,11,'#272b2f','stroke="#404247" '+sh)+t(x+25,110,30,W,n)
        ui+=r(242,68,50,64,11,'#1c2921','stroke="#a6ff7f" stroke-width="2"')+group(p('M267 88v24','#b2ff86',2))
        ui+=p('M69 150h222','#414443',3)+p('M69 150h155','#b2ff86',3)
    elif slug=='motion-primitives':
        bg=g('f2e7fa d5cdff')
        ui=t(116,119,57,B,'M','font-weight="600"')+t(226,119,57,B,'tion','font-weight="600" letter-spacing="-2"')
        defs.append('<clipPath id="@c"><rect x="141" y="41" width="44" height="118"/></clipPath>')
        wheel=t(161,117,56,'#6650ea','o','font-weight="600"')+t(161,72,48,'#806ee9','e','opacity=".32"')+t(161,162,48,'#806ee9','a','opacity=".32"')
        ui+=group(group(wheel),'clip-path="url(#@c)"')+p('M143 79h36M143 124h36','#8562ff',1,'stroke-dasharray="2 3"')
    elif slug=='uiable':
        bg=g('d1edff 9fc5fc')
        ui=r(66,32,228,136,18,W,sh)+r(75,41,43,118,11,'#202958')+o(96,60,7,'#acbeff')
        ui+=p('M86 81h21M86 93h21M86 105h21M86 117h13','#909dc9',3.3)
        ui+=r(132,49,60,7,4,'#30365e')+r(253,45,24,14,7,'#5375f6')
        ui+=group(p('M134 96q17-14 32-6t32-9 30 3 48-15','#5178fb',3))
        for i,c in enumerate(['#ffb788','#b9ceff','#80eab1']):
            y=113+i*16
            ui+=o(138,y,5,c)+r(151,y-2,58,4,2,'#c7cfe2')+r(247,y-3,28,6,3,c)
    elif slug=='microkit-ui':
        bg=g('f9e6ff f0d1ff c4acfe',center)
        ui=r(83,68,194,71,35,'#9066db',sh)+r(83,65,194,67,34,g('be90fc 8352e1'),'stroke="#ebcfff"')
        ui+=t(153,105,19,W,'Send','font-weight="600"')
        ui+=group(o(242,98,25,W)+p('M227 95l29-10-9 27-9-10-11-7Z','#8752d9')+p('M238 102l13-12',W,1.6),'class="slide"')
    else:
        return None
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="360" viewBox="0 0 360 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round"><defs>'+''.join(defs)+'</defs>'+r(0,0,360,200,0,bg)+ui+'</svg>').replace('@','res-'+slug+'-')
