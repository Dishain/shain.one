"""Small interactive scenes for the AI assistants. No scripts or external images."""
from math import cos, sin, pi


def art(slug):
    if slug not in {'chatgpt-codex', 'claude-code', 'gemini', 'grok', 'perplexity', 'meta-ai'}:
        return None

    defs = ['<filter id="@s" x="-60%" y="-70%" width="220%" height="260%">'
            '<feDropShadow dx="0" dy="7" stdDeviation="7" flood-color="#161330" flood-opacity=".21"/>'
            '<feDropShadow dx="0" dy="1.5" stdDeviation=".9" flood-opacity=".13"/></filter>']
    shadow = 'filter="url(#@s)"'
    white = '#fff'

    def paint(colors, radial=False, direction='x2=".26" y2="1"'):
        idx = len(defs)
        tag = 'radialGradient' if radial else 'linearGradient'
        pos = 'cx=".35" cy=".2" r=".86"' if radial else direction
        stops = colors.split()
        palette = ''.join(f'<stop offset="{i/(len(stops)-1):.3f}" stop-color="#{c}"/>'
                          for i, c in enumerate(stops))
        defs.append(f'<{tag} id="@{idx}" {pos}>{palette}</{tag}>')
        return f'url(#@{idx})'

    def rect(x, y, w, h, r, color, attrs=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}" {attrs}/>'

    def dot(x, y, r, color, attrs=''):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" {attrs}/>'

    def path(d, color, width=0, attrs=''):
        style = f'stroke="{color}" stroke-width="{width}" fill="none"' if width else f'fill="{color}"'
        return f'<path d="{d}" {style} {attrs}/>'

    def group(body, attrs):
        return f'<g {attrs}>{body}</g>'

    def motion(body, effect='lift'):
        return group(body, f'class="{effect}"')

    def shine(x, y, size):
        return group(motion(path('M0-1Q.06-.06 1 0Q.06.06 0 1Q-.06.06-1 0Q-.06-.06 0-1', white), 'spin'),
                     f'transform="translate({x} {y}) scale({size})"')

    if slug == 'chatgpt-codex':
        # The editor and its live preview share a selection.
        bg = paint('ebfff0 a4f5d0 56cfa7', True)
        ui = group(path(''.join(f'M{x} 0v200' for x in range(0, 361, 25)) +
                        ''.join(f'M0 {y}h360' for y in range(0, 201, 25)), '#217661', .7), 'opacity=".14"')
        editor = rect(124, 26, 176, 127, 15, paint('243b36 0b1c19'), shadow)
        editor += path('M147 45H277M147 134H277', '#3b504a', 1)
        editor += path('M217 36h27', '#a8b8b2', 2)
        for i, widths in enumerate(((15, 44), (25, 28), (15, 31), (24,), (28, 17), (41,))):
            x = 219 + (0, 5, 13, 13, 5, 0)[i]
            for j, width in enumerate(widths):
                col = ('#4aefb3', '#f8db93', '#98c3f6', '#cab2f6')[(j+i) % 4]
                editor += path(f'M{x} {58+i*12}h{width}', col, 4)
                x += width+9
        editor += motion(path('M269 113l5 5 10-12', '#95ffb6', 2.7), 'pop')
        ui += group(editor, 'transform="rotate(5 212 90)"')
        preview = rect(53, 46, 155, 124, 16, white, shadow)
        preview += ''.join(dot(69+9*i, 59, 2.5, '#a6bcb5') for i in range(3))
        preview += path('M164 59h25', '#52665e', 3)
        preview += rect(63, 71, 135, 89, 11, '#e8f7ed')
        preview += path('M75 90h41M75 101h27', '#102f24', 6)
        preview += rect(74, 128, 45, 17, 8.5, '#102f24') + path('M86 136.5h11m6 0h6m-3-3 3 3-3 3', white, 1.5)
        orb = paint('f1ff9d b5f863 27d388 058560 104a42', True)
        preview += dot(157, 114, 28, orb) + path('M138 108q4-14 19-15', '#f3ffd0', 2)
        preview += rect(125, 82, 64, 64, 0, 'none', 'stroke="#246aff" stroke-width="1.4"')
        preview += ''.join(rect(x-2.5, y-2.5, 5, 5, .5, white, 'stroke="#246aff"')
                           for x in (125, 189) for y in (82, 146))
        ui += group(motion(preview), 'transform="rotate(-5 130 108)"')
        ui += motion(path('M185 133l36 14-15 5-6 15Z', '#256bff', 0,
                          'stroke="white" stroke-width="2.2" '+shadow), 'slide')

    elif slug == 'claude-code':
        # A connection branches into a test and an output.
        bg = paint('fff9ef f7e3cc efc4a4')
        defs.append('<pattern id="@dots" width="12" height="12" patternUnits="userSpaceOnUse">' +
                    dot(6, 6, .9, '#974b32') + '</pattern>')
        ui = rect(0, 0, 360, 200, 0, 'url(#@dots)', 'opacity=".26"')
        wires = 'M83 100H225Q243 100 243 82V74Q243 56 261 56H305M221 100Q243 100 243 119V127Q243 144 261 144H305'
        ui += path(wires, '#aa6146', 3.5) + path(wires, '#ffebc5', 1.5, 'stroke-dasharray="2 7"')
        ui += rect(39, 73, 54, 54, 14, '#352925', shadow)
        ui += path('M53 91l9 9-9 9m15 0h12', '#ffe6d4', 3.8)
        ui += rect(265, 33, 48, 46, 14, white, shadow)
        ui += motion(path('M279 56l7 7 13-15', '#338d57', 4), 'pop')
        ui += rect(265, 121, 48, 46, 14, '#352925', shadow)
        ui += path('M279 139l10-6 10 6v11l-10 6-10-6Zm0 0 10 6 10-6m-10 6v11', '#ffbc90', 2)
        ui += dot(115, 100, 4, '#a95b3a', 'stroke="#fff5df" stroke-width="2"')
        core = rect(130, 58, 90, 90, 26, '#a64429', shadow)
        core += rect(130, 53, 90, 90, 26, paint('ffab77 e47446 c34e2c'), 'stroke="#ffd8b1" stroke-width="1.6"')
        core += path('M141 75q5-13 18-13', '#ffcb9d', 2)
        core += motion(path('M162 85l-13 13 13 13m26-26 13 13-13 13m-8-32-10 38', '#fff8e9', 5), 'pop')
        ui += motion(core)
        ui += ''.join(dot(x, y, 4, '#fff3de', 'stroke="#b05433" stroke-width="2"')
                      for x, y in ((243, 79), (243, 121)))

    elif slug == 'gemini':
        # A cinematic frame with a sunlit ridge and lake.
        bg = paint('4a5bcc 985dd8 f78691 fdc489', False, 'x2=".85" y2=".88"')
        sky = paint('2c3180 685ed7 fb95a7 ffcd8a', False, 'x2="0" y2="1"')
        ui = rect(0, 0, 360, 116, 0, sky)
        ui += ''.join(dot(i*83 % 360, i*37 % 70, .5+(i % 3)*.26, '#fff9e2', 'opacity=".67"') for i in range(33))
        ui += motion(dot(228, 87, 40, '#ffedb3', 'opacity=".22"') +
                     dot(228, 87, 34, paint('fffde8 fff4ae ffbd75')))
        ui += path('M0 69l56 32 56-23 45 18 37-9 33 12 61-28 35 17 37-15v53H0Z', '#bb6b94')
        ui += path('M0 43l16 16 22-11 38 25 4-6 77 40 14-4 30 12H0Z', '#5a4894')
        ui += path('M0 74l73 9 44 14 56 21H0ZM360 55l-72 34-28 16-53 13H360Z', '#392b70')
        ui += rect(0, 116, 360, 84, 0, paint('ffbd9e ae67c2 413a9e'))
        ui += motion(''.join(path(f'M{192+i*23%33} {119+i*3}h{9+(i*19)%45}', '#ffe7ae', 1.6,
                                  f'opacity="{1-i*.045:.2f}"') for i in range(14)), 'slide')
        ui += path('M0 83l33 12 24 11 62 12-57 9 53 25 44 48H0ZM360 82l-54 31-39 6 58 16-110 65h145Z',
                   paint('332660 201845 15163c'))
        ui += path('M43 55V31h24M293 31h24v24M43 144v24h24M293 168h24v-24', white, 1.7)
        ui += shine(100, 49, 16) + shine(117, 36, 6)
        ui += motion(dot(180, 100, 27, '#220f45', 'fill-opacity=".56" stroke="white" stroke-width="1.5" '+shadow) +
                     path('M175 89l16 11-16 11Z', white, 0, 'stroke="white" stroke-width="2"'), 'pop')
        ui += path('M88 166H272', white, 2, 'opacity=".4"') + path('M88 166h86', white, 2)
        ui += motion(dot(174, 166, 4, white), 'slide')

    elif slug == 'grok':
        # High contrast, an orbiting signal and its moving point of focus.
        bg = paint('384354 151822 040406', True)
        ui = ''.join(dot(i*71 % 359, i*53 % 199, .8 if i % 4 else 1.3, '#d7e7ff',
                         f'opacity="{.15+(i % 7)*.09:.2f}"') for i in range(68))
        ui += dot(180, 101, 82, 'none', 'stroke="#d2e1ff" stroke-opacity=".25" stroke-dasharray="1 5"')
        sphere = paint('ffffff aab4c3 222736 030407 212433', True)
        ui += motion(dot(180, 100, 58, sphere, 'stroke="#d1dff9" stroke-width=".8" '+shadow))
        rings = ''
        for i in range(12):
            rx, ry = 99+4*i, 12+1.3*i
            rings += path(f'M{180-rx} 100a{rx} {ry:.1f} 0 1 0 {rx*2} 0', '#ecf4ff', 2 if not i else .7,
                          f'opacity="{1-.068*i:.2f}"')
            rings += path(f'M{180-rx} 100q0 -8 {rx-60} -11M{180+rx} 100q0 -8 -{rx-60} -11',
                          '#b9c9e6', .8, f'opacity="{.65-i*.046:.2f}"')
        rings += motion(dot(270, 114, 6, white) + dot(270, 114, 11, white, 'opacity=".2"'), 'slide')
        ui += group(rings, 'transform="rotate(-22 180 100)"') + shine(75, 58, 14) + shine(249, 146, 8)

    elif slug == 'perplexity':
        bg = paint('e2f5ee 99deda 50b8ba')
        teal = '#0b6a73'
        ui = ''.join(dot(179, 100, i, 'none', 'stroke="#ffffff" stroke-opacity=".3"')
                     for i in (84, 104, 124, 144, 164))
        ui += group(rect(77, 41, 186, 128, 15, '#218e94', shadow), 'transform="rotate(-9 170 105)"')
        ui += group(rect(84, 38, 186, 128, 15, '#d0fff5', shadow), 'transform="rotate(7 177 102)"')
        ui += rect(77, 32, 186, 130, 15, white, shadow)
        ui += path('M95 53h74', '#163236', 7) + path('M95 71h89m-89 9h70', '#9dafad', 3.7)
        ui += rect(91, 94, 135, 14, 4, '#8ef0db') + path('M96 101h121', teal, 3.4)
        ui += path('M95 118h127m-127 8h90', '#aec7c4', 3.3)
        for i in range(3):
            x = 100+20*i
            ui += dot(x, 144, 7.5, '#dcf4f2')
            ui += f'<text x="{x}" y="147.4" fill="{teal}" font-size="10" text-anchor="middle" font-weight="600">{i+1}</text>'
        glass = path('M269 116l29 29', '#0b383e', 15) + path('M271 116l26 26', '#48747a', 3)
        glass += dot(242, 89, 40, '#effffb', 'stroke="#0b383e" stroke-width="7"')
        glass += path('M213 89h43m-43 14h56', '#43ddc9', 9)
        glass += path('M212 75h55m-54 14h42m-42 14h55', teal, 4)
        glass += path('M220 68q10-12 26-10', white, 5)
        ui += motion(group(glass, shadow), 'slide')

    elif slug == 'meta-ai':
        # Three remixes of an abstract glass sculpture.
        bg = paint('f2f8ff d5dcff bca6fb')
        ui = ''
        palettes = [
            ('ffedbe ff9d86 f34879', 'ffe590 ff768e e21855 a02478', -17),
            ('eddefe b289ed 7546c7', 'fff3ff e8b4ff 8d59ef 4933bd', 17),
            ('9eecff 379bff 1144c1', 'ffffff 88edff 2c9dfa 102cae', 0)
        ]
        for i, (sky, colors, tilt) in enumerate(palettes):
            card = rect(125, 29, 110, 142, 17, paint(sky), 'stroke="white" stroke-width="3" '+shadow)
            glass = paint(colors, True)
            flower = ''
            for j in range(9):
                angle = j*40
                x, y = 180+24*cos(pi*angle/180), 96+24*sin(pi*angle/180)
                petal = dot(0, 0, 21, glass, 'stroke="#fff" stroke-opacity=".47"')
                flower += group(petal, f'transform="translate({x:.2f} {y:.2f}) rotate({angle+26}) scale(1 {(12,9,15)[i]/21:.3f})"')
            flower += dot(180, 96, 17, paint('ffffff fff9da ffd173 fa8f46', True))
            card += motion(flower, 'spin')
            card += path('M166 155h28', white, 3, 'opacity=".65"')
            dx = (-60, 60, 0)[i]
            ui += group(motion(card) if i == 2 else card, f'transform="translate({dx} {8 if i<2 else -5}) rotate({tilt} 180 115)"')
        ui += shine(223, 52, 14) + shine(211, 38, 6)
        tasks = rect(117, 129, 126, 48, 14, white, shadow)
        tasks += dot(135, 144, 6, '#2b85fa') + path('M132 144l2 2 4-4', white, 1.5)
        tasks += dot(135, 161, 5, 'none', 'stroke="#afbad0" stroke-width="1.7"')
        tasks += path('M149 144h38M149 161h29', '#273960', 4.5)
        tasks += dot(218, 153, 14, 'none', 'stroke="#e0e9fa" stroke-width="4"')
        tasks += path('M218 139a14 14 0 1 1-13 19', '#286dff', 4)
        ui += motion(tasks, 'slide')

    return ('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="200" viewBox="0 0 360 200" '
            'preserveAspectRatio="xMidYMid slice" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round">'
            '<defs>'+''.join(defs)+'</defs>'+rect(0, 0, 360, 200, 0, bg)+ui+'</svg>').replace('@', 'res-'+slug+'-')
