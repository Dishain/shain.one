"""Original editorial covers for the reference galleries."""


def art(slug):
    defs = ['<filter id="@s" x="-60%" y="-70%" width="220%" height="260%">'
            '<feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#141127" flood-opacity=".22"/>'
            '<feDropShadow dx="0" dy="1.5" stdDeviation=".9" flood-opacity=".12"/></filter>']
    sh = 'filter="url(#@s)"'
    W, K = '#fff', '#191923'

    def grad(colors):
        i = len(defs)
        cs = colors.split()
        nodes = ''.join(f'<stop offset="{k/(len(cs)-1):.2f}" stop-color="#{c}"/>' for k, c in enumerate(cs))
        defs.append(f'<linearGradient id="@{i}" x2=".28" y2="1">{nodes}</linearGradient>')
        return f'url(#@{i})'

    def r(x, y, w, h, radius, c, a=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{c}" {a}/>'

    def o(x, y, radius, c, a=''):
        return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{c}" {a}/>'

    def p(d, c, w=0, a=''):
        attrs = f'fill="none" stroke="{c}" stroke-width="{w}"' if w else f'fill="{c}"'
        return f'<path d="{d}" {attrs} {a}/>'

    def g(body, transform):
        return f'<g transform="{transform}">{body}</g>'

    def move(body, effect='lift'):
        return f'<g class="{effect}">{body}</g>'

    def repeat(n, f):
        return ''.join(f(i) for i in range(n))

    def cursor(x, y):
        return g(move(p('M0 0l32 14-13 4-6 14Z', K, 0, 'stroke="white" stroke-width="2.1" '+sh), 'slide'),
                 f'translate({x} {y})')

    def flower(x, y, c, size=1, n=10):
        petals = repeat(n, lambda i: g(r(-9, -42, 18, 53, 9, c), f'rotate({360*i/n:.1f})'))
        return g(move(petals, 'spin'), f'translate({x} {y}) scale({size})')

    if slug == 'muzli-search':
        bg = grad('382e9e 9a51e6 f187b4')
        ui = ''
        for i, c in enumerate(['#ff7177', '#ffbc49', '#d2f98c', '#6eead5', '#71aaff']):
            ui += g(r(93, 30, 70, 135, 9, W, sh)+r(98, 35, 60, 85, 6, c)+p('M110 133h25', K, 4),
                    f'rotate({(i-2)*19+24} 128 161)')
        ui += move(r(71, 115, 218, 45, 23, W, sh)+o(96, 136, 8, 'none', 'stroke="#282631" stroke-width="2.7"')+
                   p('M102 142l6 6', K, 2.7)+p('M123 137h61', '#bbc1cd', 5)+
                   repeat(3, lambda i: o(235+15*i, 137, 10, ['#753ee0','#c787ea','#ffd2eb'][i], 'stroke="white" stroke-width="2"')))
    elif slug == 'collect-ui':
        bg = '#f6dfbd'
        ui = g(r(62, 33, 99, 61, 13, '#ff673f', sh)+flower(112, 63, '#ffe4a3', .54), 'rotate(-6 110 64)')
        ui += g(r(171, 33, 127, 61, 13, W, sh)+p('M192 64h83', '#dedee8', 7)+
                p('M192 64h52', '#7a47f6', 7)+move(o(244, 64, 11, W, sh), 'slide'), 'rotate(4 228 60)')
        ui += g(r(60, 105, 149, 62, 13, K, sh)+r(96, 117, 77, 38, 19, '#b8e769')+
                move(o(153, 136, 15, W, sh), 'pop'), 'rotate(3 135 137)')
        ui += move(g(r(218, 106, 80, 62, 12, '#a879fb', sh)+p('M243 151l30-30m-25 0h25v25', W, 4), 'rotate(-6 258 137)'))
    elif slug == 'lapa-ninja':
        bg = grad('c9e6d6 97ccb8')
        ui = ''
        for x, y, c, ink, angle in [(42,57,'#244c42','#c2ee70',-12),(188,51,'#f87855','#fffcc9',10),(112,24,'#fffef1','#15483e',0)]:
            card = r(x, y, 136, 218, 14, c, sh)
            card += p(f'M{x+14} {y+15}h13m70 0h10m5 0h9', ink, 2.5)
            card += p(f'M{x+27} {y+39}h82m-66 11h49', ink, 7)
            card += r(x+45, y+64, 46, 14, 7, ink) + p(f'M{x+62} {y+71}h13', c, 2)
            card += r(x+9, y+90, 118, 85, 8, ink) + flower(x+68, y+136, c, .86, 13)
            ui += g(move(card) if not angle else card, f'rotate({angle} {x+68} {y+96})')
    elif slug == 'httpster':
        bg = '#eff83f'
        ui = p('M37 33h286M37 168h286', K, 1.4)
        ui += '<text x="34" y="146" font-size="118" letter-spacing="-8" font-weight="900" font-family="Helvetica Neue,Arial,sans-serif" fill="#12110d">Aa</text>'
        ui += flower(259, 99, '#ff563c', 1.36, 16) + o(259, 99, 28, K)
        ui += move(p('M247 111l24-24m-22 0h22v22', W, 3.8), 'pop')
    elif slug == 'chamjo':
        bg = grad('b784fb 6535b0')
        ui = r(112, 18, 136, 230, 23, K, sh) + r(117, 23, 126, 223, 19, '#f3f5eb')
        ui += p('M121 61L235 153M125 117l98-84M157 39l66 108M123 83l105-4', '#d8dacf', 5)
        ui += r(161, 29, 38, 7, 4, K) + p('M137 100l30-27 28 24 31-29', '#1a8359', 4)
        ui += move(p('M210 50a16 16 0 1 1 32 0q0 11-16 25-16-14-16-25', '#177c47')+o(226, 50, 6, W))
        ui += move(r(83, 114, 194, 59, 15, W, sh)+o(112, 143, 17, '#bef2c1')+
                   p('M101 146h22l-5-8h-12Z', '#147449')+o(106, 148, 3, K)+o(118, 148, 3, K)+
                   p('M141 136h58', K, 6)+p('M141 149h39', '#939796', 4)+o(249, 143, 14, '#1a8359')+
                   p('M243 143h12m-5-5 5 5-5 5', W, 2), 'slide')
    elif slug == 'og-image-gallery':
        bg = '#c9d4f7'
        ui = r(71, 23, 218, 153, 17, W, sh) + o(92, 42, 9, '#b3a5f8')
        ui += p('M109 39h42', K, 4.5) + p('M109 46h23', '#a8aabd', 3)
        thumb = r(81, 60, 198, 104, 10, grad('5034fb 6653fd 7854e9'), sh)
        thumb += p('M98 94h57M98 108h72M98 122h48', W, 8)
        thumb += flower(222, 112, '#bdff68', 1.08, 12) + o(222, 112, 15, '#5636ff')
        ui += move(thumb) + cursor(255, 139)
    elif slug == 'saas-interface':
        bg = grad('dfe6fe a6bafb')
        ui = r(54, 29, 252, 144, 14, W, sh) + r(59, 34, 54, 134, 10, '#232541')
        ui += p('M70 50h20', '#96aefa', 5)+repeat(6, lambda i: p(f'M70 {70+14*i}h{30-i%3*5}', '#6e7193', 3))
        ui += p('M129 47h56', K, 5)+r(257, 40, 35, 14, 6, '#526eff')
        ui += repeat(5, lambda i: o(133, 74+i*19, 5, ['#e1ddff','#ffcaa7','#b2e8eb'][i%3])+
                     p(f'M145 {74+i*19}h{46-i%2*13}m20 0h21', '#c4c7d7', 3.3))
        ui += move(r(204, 68, 109, 87, 12, '#526eff', sh)+p('M218 84h33', W, 4)+
                   repeat(7, lambda i: r(217+12*i, 142-[14,27,22,32,28,40,47][i], 8, [14,27,22,32,28,40,47][i], 3, W if i>4 else '#b2bdff')))
    elif slug == 'landdding':
        bg = grad('fdefd0 ffa47b')
        ui = r(54, 31, 252, 139, 16, '#30204a', sh)
        ui += p('M72 48h23M242 48h11m11 0h23', W, 3)
        ui += move(o(236, 97, 49, grad('fff7ce ff8d4a f14c6f 972ea7')))
        ui += repeat(11, lambda i: p(f'M60 {148+i*1.6:.1f}q42-88 106-39t134-22','#ff977b',.9))
        ui += move(p('M98 70h66M98 83h47', W, 8)+r(99, 119, 56, 20, 10, W)+p('M114 129h25', K, 2.5))
    elif slug == '60fps':
        bg = '#0f1221'
        ui = repeat(3, lambda i: r(49+89*i, 36, 78, 124, 15, '#1c2035', 'stroke="#363c57"')+
                    r(76+89*i, 43, 24, 4, 2, '#0f1221')+
                    o(88+89*i, 120-21*i, 12+7*i, grad('d4fcad 54d5ae 2d86df')))
        ui += move(p('M70 122q87-3 200-53', W, 1.6, 'stroke-dasharray="3 5"')+
                   p('M260 66l12 2-6 10', W, 2), 'slide')
        ui += repeat(25, lambda i: p(f'M{54+10*i} 178v-{8 if i%6==0 else 4}', '#8d96b2', 1.5))
        ui += move(p('M168 167h16l-8 12Z', '#c0ff95'), 'slide')
    elif slug == 'supahero':
        bg = '#d1dff9'
        ui = r(47, 28, 266, 151, 15, '#f8fafc', sh)+p('M65 45h17M202 45h16m10 0h13m15 0h36', K, 3.5)
        ui += p('M67 82h89M67 95h61', K, 9)+p('M65 114h84m-84 7h55', '#a3aab4', 3)
        ui += r(64, 138, 64, 22, 11, '#1e45f6') + p('M78 149h33', W, 2)
        wave = grad('87bfff 396dff 0821b4')
        ui += g(move(repeat(10, lambda i: r(180+i*9, 85-1.6*i, 20, 66, 10, wave, 'stroke="#bdd7ff" stroke-width=".7"'))),
                'rotate(-21 232 106)')
    elif slug == 'cta-gallery':
        bg = grad('fff1da ffb58d')
        ui = repeat(4, lambda i: r(99-i*24, 67-i*19, 162+i*48, 66+38*i, 33+i*19, 'none',
                                   'stroke="white" stroke-opacity=".65"'))
        ui += r(93, 70, 174, 66, 33, '#aa361a', sh)+r(93, 64, 174, 66, 33, grad('ff8844 fc502c'))
        ui += p('M113 79q5-5 16-6h72', '#ffbd8b', 2)
        ui += p('M120 98h62', W, 7) + move(o(228, 97, 24, W)+p('M218 97h20m-8-8 8 8-8 8', K, 3), 'pop')
        ui += cursor(235, 113)
    elif slug == 'unsection':
        bg = grad('263c35 101717')
        ui = r(67, -33, 226, 84, 12, '#425451') + r(67, 149, 226, 86, 12, '#425451')
        ui += p('M89 23h62m-62 151h73', '#9dafa7', 6) + o(245, 16, 23, '#728984') + o(232, 183, 20, '#728984')
        section = r(54, 60, 252, 80, 15, '#d6ff81', sh)
        section += repeat(3, lambda i: p(f'M{76+i*80} 98h40', K, 6)+p(f'M{75+80*i} 111h46m-46 6h32', '#668344', 2.5))
        section += p('M75 76h9v9h-9zM157 85l6-10 6 10z', K)+o(241, 80, 6, K)
        ui += move(section, 'slide')+cursor(273, 119)
    elif slug == 'codrops-webzibition':
        bg = '#110e19'
        ink = grad('fffcb2 ff8235 fe3696 5932f1 0faaff')
        ui = move(repeat(33, lambda i: p(f'M-20 {26+4*i}C{130-i} {300-4*i} {235+i} {-90+4*i} 380 {62+4*i}', ink, 1.5)), 'slide')
        ui += move(o(180, 100, 34, '#130f21', 'stroke="#fbd9ff" stroke-width="1.2" '+sh)+
                   p('M165 115l30-30m-29 0h29v29', W, 3))
    else:
        return None

    return ('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="200" viewBox="0 0 360 200" '
            'aria-hidden="true" stroke-linecap="round" stroke-linejoin="round"><defs>'+
            ''.join(defs)+'</defs>'+r(0,0,360,200,0,bg)+ui+'</svg>').replace('@', 'res-'+slug+'-')
