"""Build the English and Ukrainian resource library. Input is manually reviewed public data only."""
import sys,json,re,runpy,datetime
from pathlib import Path
from urllib.parse import urlsplit
from html import escape as esc
sys.dont_write_bytecode=True
from art import art,icon
from reviewed import github_pages
tools=Path(__file__).resolve().parent
base=tools.parents[1]
out=base/'resources'
renderers=[art]+[runpy.run_path(str(tools/f))['art'] for f in ('ui-art.py','ux-art.py','component-art.py','tool-art.py','motion-art.py','assistants-art.py','robot-art.py',
    'gallery-art.py','studio-art.py','practice-art.py','workflow-art.py')]
cats={
 'all':('All resources','Усі ресурси'),
 'references':('References','Референси'),
 'icons':('Icons','Іконки'),
 'components':('UI components','UI-компоненти'),
 'motion':('Motion','Анімація'),
 'ai':('AI tools','ШІ-інструменти'),
 'skills':('Agent skills','Навички агентів'),
 'prompts':('Prompts & DESIGN.md','Промпти й DESIGN.md'),
 'tools':('Design tools','Дизайн-інструменти'),
 'analytics':('Analytics','Аналітика'),
 'research':('UX research','UX-дослідження'),
 'guides':('Guides & courses','Гайди й курси'),
 'mockups':('Mockups','Мокапи'),
 '3d':('3D','3D'),
 'typography':('Typography','Типографіка'),
 'assets':('Photos & illustrations','Фото й ілюстрації')
}
costs={'free':('Free','Безплатні'),'mixed':('Freemium','Умовно безплатні'),'paid':('Paid','Платні')}
def url(c,lang):
    return '/resources/'+('' if c=='all' else c+'/')+('uk.html' if lang=='uk' else '')
def downloads(c):
    return '/resources/downloads/'+c+'.html'
# Each pair shares one card, one saved state and one bookmark in the export.
companions={'chatgpt-codex':'https://openai.com/codex/', 'claude-code':'https://claude.com/product/claude-code'}
def validate(row):
    assert set(row)-{'also'}==set('name url id category price tags en uk added'.split()),row.get('id')
    u=urlsplit(row['url'])
    assert u.scheme=='https' and u.hostname==u.netloc and not u.query and not u.fragment
    assert re.fullmatch(r'[a-z0-9.-]+\.[a-z]{2,18}',u.netloc)
    if u.netloc=="github.com":
        assert github_pages.get(row["id"])==u.path, row["id"]
    else:
        assert not re.search(r'(^|\.)(ru|su|by|xn--p1ai|xn--80asehdb|com\.ru|notion\.(so|site|com)|icons8\.com|21st\.dev|toolcraft\.sh|yandex\.com|vk\.com|drive\.google\.com|docs\.google\.com|figma\.com|dribbble\.com|behance\.net|linkedin\.com|t\.me|pinterest\.com|github\.com|slack\.com|instagram\.com|atlassian\.net)$',u.netloc)
    assert not re.search(r'[%@\\]|/(user|share|me|account|invite|login|profile|file|team|shot|project|board|app|auth|workspace)s?(/|$)|[0-9a-f]{12}',u.path,re.I)
    assert row['category'] in cats and row['category']!='all' and row['price'] in costs
    assert re.fullmatch('[a-z0-9-]+',row['id']) and 1<=len(row['tags'])<=2
    assert all(0<len(row[l])<125 and 'http' not in row[l] for l in ['name','en','uk'])
    also=row.get('also',[])
    assert isinstance(also,list) and len(also)==len(set(also))
    assert set(also)<=set(cats)-{'all',row['category']},row['id']
    datetime.date.fromisoformat(row['added'])
def includes(r,c):
    return c=='all' or c==r['category'] or c in r.get('also',[])
items=json.loads((out/'catalog.json').read_text())
for row in items:validate(row)
for key in ('url','id','name'): assert len({r[key].lower().rstrip('/') for r in items})==len(items)
def getart(row):
    for renderer in renderers:
        result=renderer(row['id'])
        if result:
            key=row['id']
            shot={'phosphor-icons':'phosphor','magnific-icons':'magnific','potlab-icons':'potlab'}.get(key,key)
            if row['category']!='icons' or not (base/'media/blog/icons'/(shot+'.webp')).is_file():shot=None
            if shot:result+=f'<img class="real-preview" loading="lazy" src="/media/blog/icons/{shot}.webp" alt="">'
            return result
    return '<div class="fallback">'+icon(row['category'])+'</div>'
graphics={row['id']: getart(row) for row in items}
def build(cat,lang,rows):
    ua=lang=='uk'
    def l(en,uk):return uk if ua else en
    def title(c):return l(*cats[c])
    def picker(key,glyph,label,choices):
        options=''.join(f'<button type="button" data-choice="{v}" aria-pressed="{str(i==0).lower()}">{text}{icon("check")}</button>' for i,(v,text) in enumerate(choices))
        return f'''<div class="picker" id="{key}"><button type="button" class="tool" aria-expanded="false" aria-label="{label}" title="{label}" aria-controls="{key}-items">{icon(glyph)}</button>
<div class="choices" id="{key}-items" role="group" aria-label="{label}" hidden><strong>{label}</strong>{options}</div></div>'''
    priceChoices=[('',l('All prices','Усі ціни'))]+[(k,l(*v)) for k,v in costs.items()]
    sortChoices=[('curated',l('Featured','Добірка')),('new',l('Newest first','Спочатку нові')),('az','A–Z')]
    def destination(r):
        return r['url']+('ua/' if ua and r['id']=='diivo' else '')
    def lead(c):
        return {
            'ai':l('My picks for design work. Always check AI-generated claims against the source.',
                   'Моя добірка для дизайну. Оцінки суб’єктивні, а відповіді ШІ варто перевіряти.'),
            'skills':l('Skills and MCP tools for design agents. Review the code and permissions before installing.',
                       'Навички та MCP-інструменти для дизайну. Перед встановленням перевір код і дозволи.'),
            'prompts':l('Explore prompt examples and DESIGN.md files. Keep client data out of public tools.',
                        'Приклади промптів і файлів DESIGN.md. Зберігай дані клієнтів у приватному середовищі.'),
            'saved':l('Your bookmarks, saved in this browser.','Твої закладки, збережені в цьому браузері.'),
        }.get(c,l('My collection of design tools and libraries.','Моя добірка інструментів і бібліотек для дизайну.'))
    def item(r):
        name=esc(r['name']);u=esc(destination(r));k=r['id']
        cost=l(*costs[r['price']])
        group=cat if cat!='all' else r['category']
        keywords=r['tags']+[term for c in [r['category'],*r.get('also',[])] for term in cats[c]]
        tab=l('Open in a new tab','Відкрити в новій вкладці')
        own=(' · '+l('My product','Мій продукт')) if k=='diivo' else ''
        details=f'<p id="info-{k}">{esc(r[lang])}</p><small>{title(group)}<i>·</i>{cost}{own}</small>'
        sample=f'<div class="sample" aria-hidden="true">{graphics[k]}<span class="go">{icon("arrow")}</span></div>'
        def anchor(cls,href,label):
            return f'<a class="{cls}" href="{href}" target="_blank" rel="noopener noreferrer" aria-label="{label} · {tab}" aria-describedby="info-{k}">'
        if k in companions:
            primary,secondary=name.split(' + ')
            heading=anchor('visit',u,primary)+primary+'</a> + '+anchor('companion',companions[k],secondary)+secondary+'</a>'
            card=f'<div class="pair">{sample}<div class="copy"><h2>{heading}</h2>{details}</div></div>'
        else:
            card=anchor('visit',u,name)+sample+f'<div class="copy"><h2>{name}</h2>{details}</div></a>'
        return f'''<article class="entry" data-id="{k}" data-cat="{r['category']}" data-type="{r['price']}" data-tags="{esc(' '.join(keywords))}" data-date="{r['added']}">
{card}
<button class="save js" type="button" aria-label="{l('Save','Зберегти')} {name}" aria-pressed="false">{icon('saved')}</button></article>'''
    def nav(c):
        return f'<a data-catlink="{c}" data-lead="{esc(lead(c))}" href="{url(c,lang)}"'+(' aria-current="page"' if cat==c else '')+f'>{icon("grid" if c=="all" else c)}<span>{title(c)}</span><b>{sum(1 for r in items if includes(r,c))}</b></a>'
    pageTitle=(l('Design resources','Ресурси для дизайну') if cat=='all' else title(cat)+l(' for designers',' для дизайнерів'))+' · Dmytro Shain'
    subtitle=lead(cat)
    desc=l('Browse design tools, compare free and paid options and download bookmarks for your browser.', 'Знайди інструменти для дизайну, порівняй безплатні й платні варіанти та завантаж закладки для браузера.')
    if cat!='all':desc=title(cat)+' — '+', '.join(i['name'] for i in rows[:3])+l(' and more. ',' та інші. ')+desc
    addr='https://shain.one'+url(cat,lang)
    def language_link(code,label,flag):
        current=' aria-current="true"' if code==lang else ''
        return f'<a href="{url(cat,code)}" hreflang="{code}" lang="{code}"{current}><span aria-hidden="true">{flag}</span>{label}{icon("check")}</a>'
    def export_button(key,text):
        return f'<button type="button" id="{key}" class="export js" aria-haspopup="dialog" aria-controls="export-dialog" aria-label="{esc(text)}" data-hint="{esc(text)}">{icon("download")}</button>'
    def instructions():
        first=l('Save the HTML file using the button below.', 'Завантаж HTML-файл кнопкою внизу.')
        second=l('In Chrome on your computer, open <b>⋮ → Bookmarks and lists → Import bookmarks and settings</b>.', 'У Chrome на комп’ютері відкрий <b>⋮ → Закладки й списки → Імпорт закладок і налаштувань</b>.')
        third=l('Click <b>Choose file</b>, select the HTML file, then click <b>Open → Done</b>.', 'Натисни <b>Вибрати файл</b>, вибери завантажений файл, потім натисни <b>Відкрити → Готово</b>.')
        return f'<ol><li>{first}</li><li>{second}</li><li>{third}</li></ol>'
    home=l('/','/uk.html')
    ld={'@context':'https://schema.org','@type':'CollectionPage','name':pageTitle,'url':addr,'inLanguage':lang,'author':{'@type':'Person','name':'Dmytro Shain','url':'https://shain.one/'},'mainEntity':{'@type':'ItemList','numberOfItems':len(rows),'itemListElement':[{'@type':'ListItem','position':i,'name':r['name'],'url':destination(r)} for i,r in enumerate(rows,1)]}}
    jsonld=json.dumps(ld,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    page=f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{pageTitle}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{addr}">
<link rel="alternate" hreflang="en" href="https://shain.one{url(cat,'en')}">
<link rel="alternate" hreflang="uk" href="https://shain.one{url(cat,'uk')}">
<link rel="alternate" hreflang="x-default" href="https://shain.one{url(cat,'en')}">
<meta property="og:type" content="website"><meta property="og:title" content="{pageTitle}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{addr}">
<meta property="og:image" content="https://shain.one/media/small/p0.webp">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script>try{{if(localStorage.getItem('v3-theme')==='dark')document.documentElement.classList.add('dark')}}catch{{}}</script>
<link rel="stylesheet" href="/design.css"><link rel="stylesheet" href="/resources/library.css">
<script type="application/ld+json">{jsonld}</script>
<script defer src="/common.js"></script><script defer src="/resources/library.js"></script>
</head>
<body data-library="{cat}">
<a class="skip" href="#library">{l('Skip to resources','До ресурсів')}</a>
<div class="mobile-head js"><button id="open-menu" aria-label="{l('Categories','Категорії')}" aria-expanded="false" aria-controls="rail">{icon('menu')}</button></div>
<a id="back" href="{home}">{icon('left')}<span>{l('Back to site','На сайт автора')}</span></a>
<div class="scrim" hidden></div>
<aside id="rail" aria-label="{l('Library','Бібліотека')}">
<div class="word"><a href="{url('all',lang)}" class="signature"><svg viewBox="0 0 42 36" aria-hidden="true"><path fill="currentColor" d="M2 14 14 2h27l-8 9H17l-3 3h25L39 21 26 34H0l8-9h15l4-4H2Z"/></svg>SHAIN<span>{l('Library','Бібліотека')}</span></a><button type="button" id="hide" class="js" aria-label="{l('Close','Закрити')}">{icon('close')}</button></div>
<nav aria-label="{l('Browse resources','Перегляд ресурсів')}">
{nav('all')}<button class="js" data-catlink="saved" data-lead="{esc(lead("saved"))}" type="button">{icon('saved')}<span>{l('Saved','Збережені')}</span><b id="saved-total">0</b></button>
<h2>{l('Categories','Категорії')}</h2>
{''.join(nav(c) for c in cats if c!='all')}
</nav>
<div class="rail-tools">
{export_button('download-all',l('Download all bookmarks','Завантажити всі закладки'))}
<button id="theme" type="button" class="js" aria-label="{l('Dark mode','Темна тема')}"></button>
<details class="language" id="language"><summary aria-label="{l('Language, English','Мова, українська')}">{l('EN','UA')}</summary>
<div>{language_link('en','English','🇺🇸')}{language_link('uk','Українська','🇺🇦')}</div></details>
</div>
</aside>
<main id="library" tabindex="-1">
<header><h1>{title(cat)}</h1><sup aria-live="polite" id="number">{len(rows)}</sup></header>
<p id="lead">{subtitle}</p>
<div class="toolbar js">
<label class="find">{icon('search')}<input data-clarity-mask="true" id="query" type="search" placeholder="{l("Search resources","Пошук ресурсів")}" aria-label="{l("Search resources","Пошук ресурсів")}" autocomplete="off" spellcheck="false"><kbd>⌘ K</kbd></label>
<div class="filters">
{picker('pricing','filter',l('Filter by price','Фільтр за вартістю'),priceChoices)}
{picker('order','sort',l('Sort by','Сортування'),sortChoices)}
</div>
<div class="mode"><button class="grid-btn" aria-pressed="true" aria-label="{l('Grid','Сітка')}">{icon('grid')}</button><button class="list-btn" aria-pressed="false" aria-label="{l('List','Список')}">{icon('list')}</button></div>
{export_button('download',l('Download bookmarks','Завантажити закладки'))}
</div>
<noscript><details class="no-script-download"><summary>{l('Download bookmarks','Завантажити закладки')}</summary>{instructions()}<a href="{downloads(cat)}" download="shain-{cat}.html">{l('Download','Завантажити')} · {title(cat)}</a></details></noscript>
<section class="results" aria-label="{title(cat)}">{''.join(item(r) for r in rows)}</section>
<div id="empty" hidden>{icon('search')}<h2></h2><p></p><button>{l('Show all resources','Показати всі ресурси')}</button></div>
<footer class="footline">
<details class="editorial"><summary>{l('About this collection','Про добірку')}</summary>
<p>{l('These notes reflect my own preferences. I make DIIVO. Listing other products here does not imply a partnership or endorsement by their makers.', 'Це мої особисті рекомендації. Я створив DIIVO. Згадка інших продуктів не означає партнерства зі мною чи підтримки з боку їхніх розробників.')}</p>
<p>{l('Prices and features can change. Check the original license before using assets, code or AI output in a project. Free access may come with usage limits.', 'Ціни й можливості можуть змінюватися. Перевір умови ліцензії, перш ніж використовувати матеріали, код або результати ШІ у проєкті. Навіть безплатний доступ може мати обмеження.')}</p>
</details><div><a href="{home}">© Dmytro Shain</a><a href="{l('/privacy.html','/privacy-uk.html')}">{l('Privacy','Конфіденційність')}</a></div></footer>
</main><div role="status" class="note"></div>
<dialog id="export-dialog" aria-labelledby="export-heading" aria-describedby="export-scope export-meta">
<div class="export-body">
<header><h2 id="export-heading">{l('Download bookmarks','Завантажити закладки')}</h2><button type="button" id="dismiss" aria-label="{l('Close','Закрити')}" autofocus>{icon('close')}</button></header>
<div class="export-file">
<div class="folder" aria-hidden="true"><i></i><i></i>{icon('saved')}</div>
<div><strong id="export-scope"></strong><p id="export-meta"></p></div>
</div>
<h3>{l('How to import into Chrome','Як імпортувати в Chrome')}</h3>
{instructions()}
<a id="export-confirm" download>{icon('download')}{l('Download HTML','Завантажити HTML')}</a>
</div>
</dialog>
</body></html>'''
    file=out/('' if cat=='all' else cat)/('uk.html' if ua else 'index.html')
    file.parent.mkdir(exist_ok=True)
    file.write_text(page+'\n')
def export(cat, rows):
    lines=['<!DOCTYPE NETSCAPE-Bookmark-file-1>','<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">','<TITLE>shain.one</TITLE>','<H1>shain.one</H1>','<DL><p>',f'<DT><H3>SHAIN · {cats[cat][0]}</H3>','<DL><p>']
    for k in cats:
        sub=[r for r in rows if (r['category'] if cat=='all' else cat)==k]
        if not sub:continue
        if cat=='all':lines.extend([f'<DT><H3>{cats[k][0]}</H3>','<DL><p>'])
        lines.extend(f'<DT><A HREF="{esc(r["url"])}">{esc(r["name"])}</A>' for r in sub)
        if cat=='all':lines.append('</DL><p>')
    lines.extend(['</DL><p>','</DL><p>'])
    (out/'downloads').mkdir(exist_ok=True)
    (out/'downloads'/(cat+'.html')).write_text('\n'.join(lines)+'\n')
links=[]
for c in cats:
    rows=[r for r in items if includes(r,c)]
    assert rows
    export(c,rows)
    for lang in ['en','uk']:
        build(c,lang,rows)
        links.append(f'  <url><loc>https://shain.one{url(c,lang)}</loc></url>')
sm=base/'sitemap.xml'
xml=re.sub(r' *<url><loc>https://shain\.one/resources/[^<]*</loc></url>\s*\n','',sm.read_text())
assert xml.count('</urlset>')==1
sm.write_text(xml.replace('</urlset>','\n'.join(links)+'\n</urlset>'))
print(len(items),'resources,',len(links),'HTML pages,',len(cats),'bookmark bundles.')
