"""Small interactive samples for resource cards, rendered locally without third-party scripts."""
import math
from html import escape
icons={
'sort':'M7 4v16m-4-4 4 4 4-4M17 20V4m-4 4 4-4 4 4',
'check':'m5 12 4 4L19 6',
'grid':'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',
'saved':'M5 5a2 2 0 012-2h10a2 2 0 012 2v16l-7-4.5L5 21Z',
'icons':'M4 4h6v6H4zM14 7a3 3 0 106 0 3 3 0 00-6 0ZM3 20l4-7 4 7zM14 17h7m-3.5-3.5v7',
'components':'M3 7l9-5 9 5-9 5zM3 12l9 5 9-5M3 17l9 5 9-5',
'motion':'M8 5a2 2 0 013-1l10 6.3a2 2 0 010 3.4L11 20a2 2 0 01-3-1.7ZM3 6v12',
'references':'M4 4h16q1 0 1 1v14q0 1-1 1H4q-1 0-1-1V5q0-1 1-1zM4 17l5-5 5 5 3-3 4 4M14.5 9a1.5 1.5 0 103 0 1.5 1.5 0 00-3 0Z',
'skills':'M4 5h5a3 3 0 116 0h5v5a3 3 0 110 6v4h-5a3 3 0 10-6 0H4v-5a3 3 0 100-6z',
'prompts':'M3 5q0-2 2-2h14q2 0 2 2v12q0 2-2 2H9l-5 3v-3q-1 0-1-2zM7 8l3 3-3 3m6 0h4',
'tools':'M3 8h18v11H3zM8 8V5q0-1 1-1h6q1 0 1 1v3M3 12h18m-10 0v2h2v-2',
'3d':'M3 7l9-5 9 5v10l-9 5-9-5zM3 7l9 5 9-5m-9 5v10',
'guides':'M12 6Q8 3 2 5v14q6-2 10 1 4-3 10-1V5q-5-2-10 1v14',
'mockups':'M8 16H3V4h16v3M6 20h4M8 16v4M14 10h7v11h-7zM17 18h1',
'analytics':'M4 4v15q0 1 1 1h16M8 15v-4m5 4V5m5 10V8',
'research':'M17 7a4 4 0 11-8 0 4 4 0 018 0ZM6 20q0-6 7-6t7 6M2 7h3m-1.5-1.5v3',
'ai':'M10 3Q9 12 2 13q7 1 8 9 1-8 9-9-8-1-9-10ZM18 2v6m-3-3h6',
'assets':'M5 20 3 13 14 2l8 8-11 11zM5 20l7-7m0-2a1.5 1.5 0 103 0 1.5 1.5 0 00-3 0M11 5l8 8',
'typography':'M3 19 9 4l6 15M5 14h8m2-7h6m-3 0v12m-2 0h4',
'left':'M20 12H4m7-7-7 7 7 7','arrow':'M6 18 18 6M6 6h12v12',
'search':'M18 10.5a7.5 7.5 0 11-15 0 7.5 7.5 0 0115 0zM16 16l5 5',
'download':'M12 3v12m-5-5 5 5 5-5M3 15v4a2 2 0 002 2h14a2 2 0 002-2v-4',
'list':'M4 6h1m4 0h11M4 12h1m4 0h11M4 18h1m4 0h11',
'down':'m7 10 5 5 5-5','filter':'M3 7h4m4 0h10M3 17h10m4 0h4M7 7a2 2 0 104 0 2 2 0 00-4 0m6 10a2 2 0 104 0 2 2 0 00-4 0',
'close':'m6 6 12 12M18 6 6 18','menu':'M3 5h18v14H3zM10 5v14',
'star':'m12 2 3 6.5 7 1-5 5 .9 7-5.9-3.4L6 21.5l1-7-5-5 7-1Z',
'heart':'M12 21 3.8 13A5.6 5.6 0 0112 5.3 5.6 5.6 0 0120.2 13z',
'bolt':'M14 2 3 14h8l-1 8 11-13h-8z',
'eye':'M2 12Q12-4 22 12 12 28 2 12zm7 0a3 3 0 106 0 3 3 0 00-6 0',
'cube':'M3 7l9-5 9 5v10l-9 5-9-5zM3 7l9 5 9-5m-9 5v10',
'mail':'M3 5h18v14H3zM3 6l9 7 9-7',
'moon':'M21 13A9 9 0 1111 3a7 7 0 0010 10Z',
'smile':'M22 12a10 10 0 11-20 0 10 10 0 0120 0ZM8 10v.4m8-.4v.4M8 15q4 4 8 0',
'cloud':'M6 18a4 4 0 010-8 6 6 0 0112-1 4.5 4.5 0 010 9z',
'bell':'M6 10a6 6 0 0112 0q0 4 2 7H4q2-3 2-7m4 10q2 2 4 0',
'sun':'M17 12a5 5 0 11-10 0 5 5 0 0110 0ZM12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5m13 13L20 20M4 20l1.5-1.5m13-13L20 4',
'camera':'M4 7h3l2-3h6l2 3h3q2 0 2 2v9q0 2-2 2H4q-2 0-2-2V9q0-2 2-2zm4 6a4 4 0 108 0 4 4 0 00-8 0',
}
def icon(k):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="{icons[k]}"/></svg>'
def svg(bg,body):
    return f'<svg viewBox="0 0 360 200" preserveAspectRatio="xMidYMid slice"><rect width="360" height="200" fill="{bg}"/>{body}</svg>'
def grad(id,colors):
    return f'<linearGradient id="{id}" x2=".95" y2="1">'+''.join(f'<stop offset="{i/(len(colors)-1):.2f}" stop-color="{color}"/>' for i,color in enumerate(colors))+'</linearGradient>'
def art(slug):
    s=slug
    if s=='diivo':
        return '<div class="diivo-demo">'+''.join(f'<img loading="lazy" src="/diivo/afterglow/{n}.webp" alt="">' for n in ('09','12','04'))+'<img src="/diivo/favicon-192.png" alt=""></div>'
    if s=='mobbin':
        return '<div class="phones">'+''.join(f'<div class="phone"><i></i><img alt="" loading="lazy" src="/diivo/afterglow/{num}.webp"><b>{title}</b><em>→</em></div>' for num,title in [('06','Sound'),('13','Mood'),('09','Fluid')])+'</div>'
    if s in ('unsplash','pexels','pixabay'):
        idx=('unsplash','pexels','pixabay').index(s)
        image=['12','13','04'][idx]
        return f'<img class="stock" loading="lazy" alt="" src="/diivo/afterglow/{image}.webp"><div class="visor">{icon(["camera","motion","references"][idx])}</div>'
    sym=['sun','smile','cloud','bell','heart','mail','moon','camera','star','cube','bolt','components','eye','saved','ai']
    if s in ['lucide','tabler-icons','heroicons','hugeicons','feather','material-symbols','phosphor-icons','flaticon','lordicon']:
        index=['lucide','tabler-icons','heroicons','hugeicons','feather','material-symbols','phosphor-icons','flaticon','lordicon'].index(s)
        bg,col=[('#fff0e8','#f35936'),('#dbedff','#005dd0'),('#e5deff','#643bdc'),('#def5f8','#11556a'),('#e4e6f0','#282f46'),('#ffebdb','#24345a'),('#ddffa7','#21361f'),('#d9f9e9','#148659'),('#ebddff','#5b24bc')][index]
        if s in ('phosphor-icons','lordicon','heroicons'):
            k=['heart','bell','star'][('phosphor-icons','lordicon','heroicons').index(s)]
            return svg(bg,''.join(f'<g transform="translate({61+x*92} 73) scale(2.2)"><path class="lift" style="transition-delay:{x*40}ms" d="{icons[k]}" fill="{col if x else "none"}" fill-opacity="{1 if x==2 else .2}" stroke="{col}" stroke-width="1.7" stroke-linejoin="round"/></g>' for x in range(3)))
        out=''
        for i in range(15):
            key=sym[(i+2+index*3)%len(sym)]
            x,y=180+(i%5-2)*72,100+(i//5-1)*72
            active=i==7
            out+=f'<g transform="translate({x} {y})"><g class="lift" style="transition-delay:{abs(i-7)*13}ms"><rect x="-31" y="-31" width="62" height="62" rx="17" fill="{col if active else "#fff"}" class="key"/><path d="{icons[key]}" transform="translate(-15 -15) scale(1.25)" stroke="{"white" if active else col}" stroke-width="{1.65 if index!=4 else 1.3}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>'
        return svg(bg,f'<g transform="rotate({-11 if index%2==0 else 8} 180 100)">{out}</g>')
    if s in ('bnbicons','isocons'):
        light,mid,deep=('#ffcbdc','#ff5382','#9b2655') if s=='bnbicons' else ('#a7ffee','#18cbb1','#066d83')
        cubes=''
        for x,y,dy in [(180,75,0),(134,101,70),(226,101,70),(180,126,150),(180,56,180)]:
            cubes+=f'<g transform="translate({x} {y})"><g class="lift" style="transition-delay:{dy}ms"><path d="M-42 0v41l42 23V23Z" fill="{mid}"/><path d="M42 0v41L0 64V23Z" fill="{deep}"/><path d="M0-23 42 0 0 23-42 0Z" fill="{light}"/></g></g>'
        return svg('#171427',cubes)
    if s=='emojipedia':
        face=grad('emoji-face',['#fff89a','#ffc429','#ff9815'])
        for i in range(3):
            eyes=['<path d="M-20 1q7-15 14 0M6 1q7-15 14 0" fill="none" stroke="#57301a" stroke-width="5"/>','<ellipse cx="-18" cy="-7" rx="5" ry="9"/><ellipse cx="18" cy="-7" rx="5" ry="9"/>','<path d="M-21 -4q6-10 12 0" fill="none" stroke="#57301a" stroke-width="4"/><ellipse cx="12" cy="-4" rx="4" ry="7"/>'][i]
            face+=f'<g transform="translate({66+114*i} 100) rotate({(i-1)*15}) scale({1 if i!=1 else 1.33})"><g class="lift" fill="#57301a" stroke-linecap="round"><circle cy="3" r="44" fill="#f39516"/><circle r="44" fill="url(#emoji-face)"/>{eyes}<path d="M-16 10q16 12 32 0q-16 28-32 0"/></g></g>'
        return svg('#fff2c3',face)
    samples={
        'magnific-icons':('camera','cloud','bell','#D4E1FF','#245de7'),
        'iconhub':('bolt','heart','star','#fce0e1','#d02f58'),
        'remix-icon':('mail','saved','eye','#d1defc','#3557b2'),
        'vzy-icons':('cube','components','grid','#161a22','#a0f4e3'),
        'css-gg':('menu','grid','list','#fff2ef','#fb4c39'),
        'majesticons':('sun','moon','star','#f0dcfb','#653aea'),
        'iconmonstr':('eye','cube','heart','#edeef0','#111521')
    }
    if s in samples:
        a,b,c,bg,col=samples[s]
        out=''
        for i,k in enumerate([a,b,c]):
            out+=f'<g transform="translate({74+i*106} 100) rotate({(i-1)*10})"><g class="lift" style="transition-delay:{i*45}ms"><rect x="-47" y="-47" width="94" height="94" rx="27" fill="{col if i==1 else ("#ffffff" if s!="vzy-icons" else "#292d35")}" class="key"/><path d="{icons[k]}" transform="translate(-24 -24) scale(2)" fill="none" stroke="{("#ffffff" if s!="vzy-icons" else "#181d25") if i==1 else col}" stroke-linecap="round" stroke-linejoin="round" stroke-width="{2.2 if s=="iconmonstr" else 1.65}"/></g></g>'
        return svg(bg,out)
    if s=='potlab-icons':
        return svg('#14101f','<g class="spin">'+''.join(f'<path d="M180 31v21" transform="rotate({i*20} 180 100)" stroke="hsl({200+i*8} 96% 72%)" stroke-opacity="{(i+1)/18:.2f}" stroke-width="11" stroke-linecap="round"/>' for i in range(18))+'</g>')
    controls={
        'useanimations':('moon','#e0e0ff','#4743c3'),
        'its-hover':('heart','#fae2e8','#e62460'),
        'heroicons-animated':('bell','#e7e4ff','#6056ee'),
        'hugeicons-animated':('bolt','#c5f8ee','#00795c'),
        'animateicons':('star','#ffedd7','#ef7d08'),
        'icons-animated':('ai','#d6e7ff','#2e67fe'),
        'iconsax':('cube','#eadcfe','#9254ee'),
        'lottieflow':('check','#d8fae8','#16864e')
    }
    if s in controls:
        symbol,bg,col=controls[s]
        path=icons[symbol]
        if s in ('heroicons-animated','animateicons','iconsax','useanimations'):
            halo=''.join(f'<circle cx="180" cy="100" r="{r}" fill="none" stroke="{col}" stroke-width="1.5" opacity=".19"/>' for r in (72,93,114,135,156))
            rays=''.join(f'<path d="M180 33v-9" transform="rotate({i*45} 180 100)" stroke="{col}" stroke-width="4" stroke-linecap="round"/>' for i in range(8))
            return svg(bg,halo+'<g class="spin">'+rays+'</g>'+f'<g class="lift"><circle cx="180" cy="100" r="52" fill="{col}" class="key"/><path class="pop" d="{path}" transform="translate(149 69) scale(2.58)" stroke="white" fill="none" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/></g>')
        trail=''.join(f'<path d="{path}" transform="translate({80-i*10} {61+i*2}) scale(3.1)" stroke="{col}" fill="{bg}" opacity="{.5-.07*i:.2f}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>' for i in range(5,0,-1))
        tile=f'<g transform="translate(201 100) rotate(9)"><g class="lift"><rect x="-55" y="-55" width="110" height="110" rx="33" fill="white" class="key"/><path class="pop" d="{path}" transform="translate(-32 -32) scale(2.67)" fill="{col if symbol in ("bolt","star","heart","ai") else "none"}" stroke="{col}" stroke-width="1.75" stroke-linejoin="round" stroke-linecap="round"/></g></g>'
        pointer='<g transform="translate(231 122) rotate(-8)"><path class="slide" d="M0 0 34 22l-14 3-6 14Z" fill="#1e2130" stroke="white" stroke-width="3" stroke-linejoin="round"/></g>'
        return svg(bg,trail+tile+pointer)
    if s in ('google-fonts','myfonts','typescale','fontpair'):
        bg,fg,text,font,weight={'google-fonts':('#c2defd','#162f56','Aa','Georgia',400),'myfonts':('#ffceb5','#8d230d','Ag','Georgia',700),'typescale':('#c3f5c2','#143722','1.25','Helvetica Neue',600),'fontpair':('#252624','#ffdfb8','Ff','Georgia',400)}[s]
        return svg(bg,f'<path d="M0 48H360M0 148H360M0 84H360M94 0V200M266 0V200" stroke="{fg}" opacity=".28" stroke-dasharray="4 4"/><text class="lift" fill="{fg}" font-family="{font},serif" text-anchor="middle" x="176" y="147" font-size="{106 if s=="typescale" else 144}" letter-spacing="-8" font-weight="{weight}">{text}</text><g fill="{bg}" stroke="{fg}">'+''.join(f'<circle cx="{x}" cy="{y}" r="3.3"/>' for x,y in [(94,48),(94,148),(266,48),(266,148)])+'</g>')
    if s=='rive':
        out=grad('rive-tape',['#ffdf89','#ff662e','#f91b6f','#9143ff','#3ce6ff'])
        out+='<g transform="rotate(-16 180 100)"><g class="spin">'+''.join(f'<ellipse cx="{132+2*i:.1f}" cy="100" rx="48" ry="76" transform="rotate({i*3.75:.2f} {132+2*i} 100)" fill="none" stroke="url(#rive-tape)" stroke-width="2.7"/>' for i in range(0,49,2))+'</g></g>'
        return svg('#16111e',out)
    if s in ['react-bits','magic-ui','vecteezy']:
        bg,col1,col2={'react-bits':('#140f27','#9061fa','#9dfffc'),'magic-ui':('#111823','#279bfd','#f7a7ff'),'vecteezy':('#fff1dd','#ff8239','#ad2604')}[s]
        return svg(bg,grad(s,[col1,col2])+'<g class="slide">'+''.join(f'<path d="M-20 {i*6+20}Q80 {i*10-145} 175 100T390 {i*9-50}" stroke="url(#{s})" fill="none" stroke-width="2.1"/>' for i in range(31))+'</g>')
    if s in ['lottiefiles','lottielab','animate-ui']:
        bg,col={'lottiefiles':('#00c5b4','#fff'),'lottielab':('#fee6bb','#fc5522'),'animate-ui':('#e4e5ff','#6249f4')}[s]
        return svg(bg,f'<rect x="96" y="52" width="168" height="96" rx="48" opacity=".27" fill="{col}"/><g class="slide"><circle cx="199" cy="100" r="39" fill="{col}" class="key"/><path d="m184 100 10 10 20-21" fill="none" stroke="{bg}" stroke-linecap="round" stroke-linejoin="round" stroke-width="6"/></g>')
    if s in ('undraw','open-doodles'):
        a,b,c=('#dedbff','#6754eb','#191a33') if s=='undraw' else ('#ffecdb','#ff8243','#1f1820')
        return svg(a,f'<circle cx="129" cy="67" r="34" fill="{b}"/><path class="lift" d="M32 161 143 80l49 43 45-70 89 108Z" fill="{c}"/><path d="M91 166 171 105l70 61" fill="white"/><path d="M177 66q8-11 16 0 6-14 16-6M220 36q5-6 10 0 6-9 11-3" stroke="{c}" fill="none" stroke-width="3" stroke-linecap="round"/>')
    return None
