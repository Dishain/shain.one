"""Isolated SVG component demos for the design resources library."""

def art(slug):
    s=slug
    k,w='11121a','fff'
    def paint(c):
        return f'url(#{s}-{c[1:]})' if c.startswith('@') else '#'+c
    def box(x,y,a,b,r,c):
        return f'<rect x="{x}" y="{y}" width="{a}" height="{b}" rx="{r}" fill="{paint(c)}"/>'
    def dot(x,y,r,c):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{paint(c)}"/>'
    def line(d,c,n=2):
        return f'<path d="{d}" fill="none" stroke="{paint(c)}" stroke-width="{n}"/>'
    def label(x,y,t,z=11,c=k):
        return f'<text x="{x}" y="{y}" fill="#{c}" font-size="{z}" letter-spacing="{-z*.04:.1f}">{t}</text>'
    def group(a,m='',shadow=False,tr=''):
        sh=f' filter="url(#{s}-sd)"' if shadow else ''
        return f'<g transform="{tr}"{sh}><g class="{m}">{a}</g></g>'
    def gradient(key,*colors):
        stops=''.join(f'<stop offset="{i/(len(colors)-1):.2f}" stop-color="#{c}"/>' for i,c in enumerate(colors))
        return f'<linearGradient id="{s}-{key}" x2="1" y2="1">{stops}</linearGradient>'
    def cursor(x,y):
        return group('<path fill="#161722" stroke="white" stroke-width="2.5" d="M0 0L6 29L13 21L20 34L27 31L20 17L31 16Z"/>','slide',True,f'translate({x} {y})')
    defs=''
    if s=='arc-ui':
        bg='c3c4ff','7663ff'
        a=group(box(51,21,258,158,21,w)+label(71,49,'Overview',15)+box(239,33,51,21,10,'eeedff')+label(248,47,'Week  ▾',10,'5446c8'),'',True)
        a+=group(''.join(f'<circle r="{r}" fill="none" stroke="#f1effc" stroke-width="10"/><circle r="{r}" fill="none" stroke="#{c}" stroke-dasharray="{n} 400" stroke-width="10"/>' for r,c,n in [(45,'5d37ff',241),(31,'3b9eff',115),(17,'ff784d',39)]),'spin',False,'translate(122 112) rotate(-90)')
        a+=''.join(dot(200,y,5,c)+label(214,y+4,t,12)+label(263,y+4,v,12) for y,c,t,v in [(82,'5d37ff','Web','85%'),(112,'3b9eff','App','59%'),(142,'ff784d','API','37%')])
    elif s=='nyx-ui':
        bg='fffce6','ffd667'
        a=group(box(46,27,268,146,19,'fffcf2')+label(80,98,'Scribble',54)+dot(68,45,3,k)+box(268,44,25,3,2,k)+box(268,50,25,3,2,k),'',True,'rotate(-5 180 100)')
        a+=group(line('M79 127Q137 105 283 102Q134 120 108 136Q151 124 248 122','ff4431',6)+line('M258 53l5 -15m6 22l14 -9','ff4431',4),'slide')+cursor(243,119)
    elif s=='motion-core':
        bg='052364','13dcef'
        defs=f'<radialGradient id="{s}-orb" cx=".35" cy=".2" r=".79"><stop stop-color="#fff"/><stop offset=".3" stop-color="#a1fff1"/><stop offset=".67" stop-color="#008bee"/><stop offset=".95" stop-color="#001f6b"/><stop offset="1" stop-color="#35fff9"/></radialGradient>'+gradient('rim','e0ffff','0674cb','061668','8bfff6')
        rings=''.join(f'<ellipse cx="180" cy="122" rx="{n}" ry="{n*.30:.1f}" fill="none" stroke="{paint("@rim")}" stroke-width="{th}"/>' for n,th in [(27,3),(50,6),(72,3),(105,7),(143,3),(182,5),(232,4)])
        a=group(rings,'slide',False,'rotate(-10 180 122)')+group(dot(181,74,45,'@orb')+dot(230,33,10,'@orb')+dot(126,65,6,'@orb'),'lift',True)
    elif s=='microinteractions':
        bg='ff9865','f84d39'
        a=group(box(84,42,192,60,30,k)+box(98,53,38,38,19,'f95f3c')+line('M109 72L115 78L125 66',w,3)+label(148,78,'Confirmed',19,w),'lift',True)
        a+=group(box(49,121,262,42,13,w)+box(66,136,4,13,2,k)+box(73,136,4,13,2,k)+box(93,141,149,4,2,'e6e5ec')+box(93,141,96,4,2,k)+label(258,147,'0.5×',13),'',True)
        a+=group(dot(189,143,8,k)+dot(189,143,4,w),'slide')
    elif s=='wayglim':
        bg='130838','050117'
        defs=gradient('ribbon','203bdc','ac38ff','ff78c4','fff4d4','ac6bff','132def')
        beam=''.join(f'<path d="M-25 {172+i}C104 {124-i*2.7:.1f} 144 {225-i} 239 {69+i}S355 {35+i*2} 390 {-80+i}" fill="none" stroke="{paint("@ribbon")}" stroke-width="2" opacity="{max(.08,1-abs(i-12)/17):.2f}"/>' for i in range(31))
        a=group(beam,'slide')+group(box(107,146,146,36,18,'282243')+dot(126,164,9,'@ribbon')+box(147,162,88,4,2,'514873')+box(147,162,49,4,2,'ffaeed')+dot(196,164,6,w),'lift',True)
    elif s=='shadcn-ui-kit':
        bg='cdece6','7cb7b3'
        a=group(box(41,20,252,159,16,k)+label(61,49,'Revenue',13,w)+label(60,79,'$24,680',28,w)+box(61,143,206,1,0,'464751')+
          ''.join(box(62+15*i,143-h,10,h,2,'7fecbc' if i in (4,11) else '464a53') for i,h in enumerate([20,34,26,38,51,32,28,30,42,28,47,63,38,54]))+label(61,162,'Jan',10,'a1a0a9')+label(246,162,'Dec',10,'a1a0a9'),'',True)
        a+=group(box(189,49,136,52,12,w)+dot(211,75,13,'adf7d0')+line('M206 80l10-10m-9 0h9v9',k,2)+label(233,79,'+18.40%',18),'lift',True)
    elif s=='designbookmark-motion':
        bg='a7e6ff','3f72e7'
        doc=box(124,19,112,97,9,w)+label(138,48,'Draft.pdf',16)+box(138,60,84,5,2,'d9dce9')+box(138,72,48,5,2,'d9dce9')
        a=group(box(87,82,186,47,15,'22253c')+box(100,92,160,8,4,'050611'),'',True)
        a+=group(doc,'lift',False,'translate(0 -17)')+box(97,100,166,19,4,'22253c')+dot(252,111,3,'79ffb0')
        a+=group(''.join(box(125+14*i,125,11,h,2,w) for i,h in enumerate([31,54,46,26,38,53,20,36])),'slide',True)+cursor(243,109)
    else:
        return None
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="360" viewBox="0 0 360 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true" font-family="Arial,sans-serif" font-weight="650" stroke-linecap="round" stroke-linejoin="round"><defs>'
            f'{gradient("base",*bg)}{defs}<filter id="{s}-sd" x="-60%" y="-85%" width="220%" height="300%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#141028" flood-opacity=".22"/></filter></defs>'
            f'{box(0,0,360,200,0,"@base")}{a}</svg>')
