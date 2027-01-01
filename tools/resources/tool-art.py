"""Self-contained cover studies for eight additional resources."""
def art(slug):
    from math import sin, cos, pi
    defs=['<filter id="@s" x="-60%" y="-70%" width="220%" height="260%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#171033" flood-opacity=".22"/><feDropShadow dx="0" dy="1.5" stdDeviation=".9" flood-opacity=".12"/></filter>']
    S='filter="url(#@s)"'
    W,B='#fff','#151323'
    def grad(colors,rad=False):
        i=str(len(defs))
        tag='radialGradient' if rad else 'linearGradient'
        pos='cx=".52" cy=".35" r=".7"' if rad else 'x1="0" x2=".2" y1="0" y2="1"'
        cs=colors.split()
        stops=''.join(f'<stop offset="{k/(len(cs)-1):.3f}" stop-color="#{c}"/>' for k,c in enumerate(cs))
        defs.append(f'<{tag} id="@{i}" {pos}>{stops}</{tag}>')
        return 'url(#@'+i+')'
    def r(x,y,w,h,rx,c,a=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {a}/>'
    def o(x,y,d,c,a=''):
        return f'<circle cx="{x}" cy="{y}" r="{d}" fill="{c}" {a}/>'
    def p(d,c,w=0,a=''):
        st=f'fill="none" stroke="{c}" stroke-width="{w}"' if w else f'fill="{c}"'
        return f'<path d="{d}" {st} {a}/>'
    def t(x,y,z,c,s,a=''):
        return f'<text x="{x}" y="{y}" font-family="Helvetica Neue,Arial,sans-serif" font-size="{z}" fill="{c}" text-anchor="middle" {a}>{s}</text>'
    def g(b,cls='lift'):
        return f'<g class="{cls}">{b}</g>'
    def star(x,y,z,c):
        return p(f'M{x} {y-z}q0 {z} {z} {z}q-{z} 0 -{z} {z}q0 -{z} -{z} -{z}q{z} 0 {z} -{z}',c)
    if slug=='solace-ui':
        bg=grad('ffead7 f9c4a4 e78e7c')
        ui=r(59,29,242,142,17,'#fffaf3',S)
        ui+=o(77,44,5,'#fb643a')+p('M88 44h19M264 44h19',B,5)+p('M200 44h16m10 0h16','#aba4a5',3)
        ui+=r(71,58,139,101,12,'#ffefe0')
        ui+=p('M85 80h102M85 93h68',B,8)+p('M83 109h77m-77 7h65','#a38478',2.6)
        ui+=g(r(82,129,64,19,10,'#f95928')+p('M94 139h22m10 0h10m-4-4 4 4-4 4',W,1.8),'slide')
        ui+=r(216,58,73,62,12,grad('ffa36e f8d09d'))+g(o(251,82,16,'#fff7b5'))
        ui+=p('M216 109v-9l15-9 24 11 19-17 15 11v13q0 11-11 11h-51q-11 0-11-11','#9b414b')
        ui+=r(216,126,73,33,12,'#f3ded6')+''.join(o(233+13*i,142,9,c,'stroke="#fff9f3" stroke-width="2"') for i,c in enumerate(['#ff8b38','#915675','#461f36']))+t(276,146,12,B,'+')
    elif slug=='easyui':
        bg=grad('5547cf 28205e 130e25',True)
        ui=''.join(o(x,y,1,'#ffffff','opacity=".19"') for x in range(0,361,18) for y in range(2,201,18))
        ui+=r(75,71,210,61,31,'#151326',S+' stroke="#6b5bbb"')
        ui+=p('M104 108l1-12 8-7 9 7 1 12h-7v-7h-6v7zM241 96a5 5 0 1 0 10 0 5 5 0 1 0-10 0M236 111q1-9 10-9t10 9','#ddd7ff',2.3)
        ui+=p('M135 73q16 0 19-18l52 0q4 18 19 18v41h-90Z','#151326')
        ui+=g(o(180,74,35,'#17142a')+o(180,74,28,grad('eafff8 70e6f4 57affc'))+g(p('M168 74h24m-12-12v24','#251546',4.2),'spin'))
        ui+=o(180,117,3,'#9cebff')+g(p('M197 96l28 15-13 3-5 13Z',W,0,'stroke="#211632" stroke-width="2" '+S),'slide')
    elif slug=='designme-dev':
        bg=grad('ded4ff e3ecff b3c9f8')
        ui=r(90,22,180,118,20,'#ffffff','opacity=".4"')+r(76,29,208,126,19,'#fff','opacity=".56"')
        ui+=r(61,38,238,126,20,W,S)+g(star(89,69,15,'#6553ff')+star(101,58,6,'#a394ff'),'spin')
        ui+=p('M117 62h117',B,7)+p('M116 75h140','#a5abbc',3)
        ui+=r(76,89,208,25,7,'#f4f4fa')+p('M88 97h6l3 2h7v8H88Z','#8473fa')+t(155,105,10,'#515169','/assets/icons')
        ui+=r(76,123,86,28,10,'#eff0f6')+p('M113 131l12 12m0-12-12 12','#616378',2)
        ui+=g(r(169,123,115,28,10,'#6651f6')+p('M217 137l6 6 12-13',W,3))
    elif slug=='paceui':
        bg=grad('284535 111f1c 081211',True)
        ui=r(54,30,252,140,17,'#10231d',S+' stroke="#446251"')
        ui+=t(109,68,25,W,'12,480','font-weight="600"')+r(158,49,53,21,10,'#30472b')+t(184,63,11,'#ccff80','+24%')
        ui+=''.join(p(f'M71 {y}h218','#345244',.9,'stroke-dasharray="3 4"') for y in [86,106,126,146])
        line='M71 141C91 132 95 102 121 116S150 142 175 108S202 111 222 94S235 72 247 78S271 103 289 64'
        ui+=p(line+'V149H71Z',grad('c1ff55 3e7046 12231d'),0,'opacity=".54"')+p(line,'#c6f975',3)
        ui+=g(p('M247 78v70','#e9ffbb',1,'stroke-dasharray="3 4"')+o(247,78,6,'#d1ff71','stroke="#0e2f13" stroke-width="2"')+r(224,43,47,22,7,W)+t(247,58,11,B,'2,403'),'slide')
    elif slug=='prompt-motion':
        bg='#21152e'
        ui=''.join(p(f'M{x} 0v200','#32203c',1) for x in range(0,361,24))
        ui+=r(60,29,240,127,18,grad('703bda ef4883 ff983d'),S)
        ui+=g(''.join(f'<ellipse cx="180" cy="85" rx="{70-i*3}" ry="31" transform="rotate({-18+5*i} 180 85)" fill="none" stroke="#ffe0ab" stroke-width="1.1"/>' for i in range(15)),'spin')
        ui+=o(180,85,23,W,S)+p('M175 75l15 10-15 10Z',B)
        ui+=g(r(80,129,200,41,13,'#fff7f0',S)+star(102,149,10,'#e84b46')+p('M121 145h81m-81 9h52','#624964',3)+o(259,149,12,B)+p('M259 155v-12m-5 5 5-5 5 5',W,1.8))
    elif slug=='scrolltide':
        bg=grad('0e3c56 569aa4 ffcc8d')
        ui=g(o(187,84,43,'#fff0c1'))+p('M0 64l60 40 22-13 63 48 73-25 46-58 36 34 60-58v170H0Z','#327580')
        ui+=p('M0 76l33 13 40 36 58 16 81-12 39-19 42-1 67-46v138H0Z','#135268')
        ui+=p('M0 150l120-10h100l140 6v54H0Z',grad('88d5c9 104558'))
        ui+=g(''.join(p(f'M{159+(i*19)%32} {143+5*i}h{14+3*i}','#ffe8af',1.8) for i in range(10)),'slide')
        ui+=p('M0 90l49 35 33 12 57 16-75 18L0 199ZM360 68l-72 72-40 11 112 22Z','#082e41')
        ui+=r(273,40,29,75,15,'#0e2939','opacity=".67"')+g(p('M287 57v37m-7-7 7 7 7-7',W,2))
    elif slug=='ascii-magic':
        bg=grad('45213c 170e21 0e0914',True)
        lines=''
        for i in range(22):
            arr=[]
            for j in range(39):
                x,y=(j-19)/15,(10-i)/8.1
                v=(x*x+y*y-1)**3-x*x*y**3
                arr.append(' .:+*%#'[int((i+j*3)%4)+3] if v<0 else ' ')
            lines+=t(180,32+i*7,8,['#ffe0ad','#ffab7b','#ff7089','#ff4383','#fc3a9d','#c530bc'][i//4],''.join(arr),'style="font-family:monospace;white-space:pre" xml:space="preserve" font-weight="700"')
        ui=g(lines)+p('M67 64V38h25m174 0h25v26M67 136v26h25m174 0h25v-26','#c471a0',1.6)
        ui+=g(p('M60 106H300','#ffa4da',1.3,'opacity=".65"')+o(300,106,3,'#ffeee9'),'slide')
    elif slug=='backgrounds-supply':
        bg=grad('241e8c 7f4dfb ff92ad ffd889')
        ui=g(''.join(p(f'M-10 {47+i*3} C78 {151+i*2} 138 {222-i*6} 204 {111-i*2} S314 {10+i*3} 376 {72+i*4}',c,5.5) for i,c in enumerate(('#988aff','#ae99ff','#d7bdff','#fae0fe','#ffe4f2','#fff0e3','#ffeabb','#ffd68a','#ffb278','#ff8a7f','#ff6a8a','#f453aa','#dd49bb','#b940cf','#9d3be0','#8042e1','#7445e1','#6147ee'))),'slide')
        ui+=g(r(101,135,158,43,22,W,S)+''.join(o(124+28*i,156.5,11,c) for i,c in enumerate(['#251c83','#8b49f3','#ff5382','#ffd478','#ffdfee']))+p('M174 156l4 4 7-8',W,2))
    else:
        return None
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="200" viewBox="0 0 360 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round"><defs>'+''.join(defs)+'</defs>'+r(0,0,360,200,0,bg)+ui+'</svg>').replace('@','res-'+slug+'-')
