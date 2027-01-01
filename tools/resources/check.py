"""Verify the exported links, localized static pages and private-data boundary before shipping."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from collections import Counter
import json,re,subprocess,sys,xml.etree.ElementTree as ET
sys.dont_write_bytecode=True
from reviewed import github_pages
root=Path(__file__).resolve().parents[2]
base=root/'resources'
data=json.loads((base/'catalog.json').read_text())
categories=Counter(i['category'] for i in data)
site='https://shain.one'
companions={'chatgpt-codex':'https://openai.com/codex/', 'claude-code':'https://claude.com/product/claude-code'}
assert {r['id']:urlsplit(r['url']).path for r in data if urlsplit(r['url']).hostname=='github.com'}==github_pages
sitemap=[n.text for n in ET.parse(root/'sitemap.xml').iter() if n.tag.endswith('}loc')]
class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.nodes=[]
    def handle_starttag(self,tag,attrs):
        self.nodes.append((tag,dict(attrs)))
    def match(self,elem,**attrs):
        return [a for t,a in self.nodes if t==elem and all(a.get(k)==v for k,v in attrs.items())]
def inspect(path):
    html=path.read_text()
    assert not re.search(r'(?i)file://|/Users/|googleusercontent\.com|@gmail\.com|notion\.|/library-preview/|://(?:[^/]+)\.(?:ru|su|by)(?:/|["?])|seen\.local|localhost|/Profile [0-9]|(?:access_token|api_key|invite|session_id)=|\.atlassian\.net|[?&]utm_',html),path
    a=Audit();a.feed(html)
    ids=[n['id'] for _,n in a.nodes if n.get('id')]
    assert len(ids)==len(set(ids)),(path,Counter(ids).most_common(3))
    for k in re.findall(r'url\(#([^)]+)\)',html):assert k in ids,(path,k)
    for tag,n in a.nodes:
        for attr in ['href','src']:
            if not n.get(attr):continue
            val=n[attr]
            if val.startswith('#'):assert val[1:] in ids,(path,val)
            elif val.startswith('/'):
                target=root/val.lstrip('/')
                assert (target/'index.html' if val.endswith('/') else target).is_file(),(path,val)
            else:assert val.startswith('https://'),(path,val)
    return a
for c in [*categories,'all']:
    rows=[r for r in data if c=='all' or r['category']==c or c in r.get('also',[])]
    folder=base if c=='all' else base/c
    urls=[r['url'] for r in rows]
    group=inspect(base/'downloads'/(c+'.html'))
    assert sorted(n['href'] for n in group.match('a'))==sorted(urls)
    assert len(set(urls))==len(rows)
    assert len(group.match('h3'))==(1+len(categories) if c=='all' else 1)
    for lang in ['en','uk']:
        p=folder/('uk.html' if lang=='uk' else 'index.html')
        a=inspect(p)
        assert not a.match('div',**{'class':'fallback'}),('Missing preview',p)
        assert [x.get('data-id') for x in a.match('article')]==[r['id'] for r in rows]
        assert len(a.match('h1'))==1 and len(a.match('article'))==len(rows)
        assert len(a.match('a',**{'data-catlink':c,'aria-current':'page'}))==1
        assert len(a.match('link',rel='alternate'))==3
        assert a.match('html',lang=lang) and a.match('body',**{'data-library':c})
        canonical=site+'/'+str(p.relative_to(root)).removesuffix('index.html')
        assert a.match('link',rel='canonical',href=canonical)
        assert sitemap.count(canonical)==1,canonical
        for key in ['download-all','download']:
            assert len(a.match('button',id=key,**{'aria-controls':'export-dialog','aria-haspopup':'dialog'}))==1
        assert len(a.match('dialog',id='export-dialog'))==1
        assert len(a.match('a',id='export-confirm'))==1
        assert len(a.match('a',href='/resources/downloads/'+c+'.html'))==1
        assert len(a.match('details',id='language'))==1
        for code in ('en','uk'):
            suffix='uk.html' if code=='uk' else ''
            href='/resources/'+('' if c=='all' else c+'/')+suffix
            option,=a.match('a',hreflang=code,href=href)
            assert ('aria-current' in option)==(lang==code)
        assert len(a.match('button',id='theme'))==1
        assert len(a.match('button',**{'class':'tool'}))==2
        anchors=a.match('a',**{'class':'visit'})
        assert [x['href'] for x in anchors]==[u+('ua/' if lang=='uk' and u==site+'/diivo/' else '') for u in urls]
        assert all(x['target']=='_blank' and 'noopener' in x['rel'] for x in anchors)
        assert all(x.get('href','').startswith(site+'/resources/') for x in a.match('link',rel='alternate'))
        pairs=a.match('a',**{'class':'companion'})
        assert [x['href'] for x in pairs]==[companions[r['id']] for r in rows if r['id'] in companions]
        assert all(x['target']=='_blank' and 'noopener' in x['rel'] for x in pairs)
        assert all(n.get('data-lead') for tag,n in a.nodes if n.get('data-catlink'))
        assert a.match('details',**{'class':'editorial'})
        assert a.match('input',id='query',**{'data-clarity-mask':'true'})
        ld=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',p.read_text())[1])
        assert ld['mainEntity']['numberOfItems']==len(rows)
        assert [i['url'] for i in ld['mainEntity']['itemListElement']]==[x['href'] for x in anchors]
for path in ('index.html','uk.html','blog/index.html','blog/uk.html','services.html','services-uk.html'):
    assert (root/path).read_text().count('data-library-link')==1,path
for path in list(root.glob('*.html'))+list((root/'blog').glob('*.html')):
    doc=path.read_text()
    if 'id="navlinks"' in doc:
        assert 'common.js' in doc or 'data-library-link' in doc,path
for name in ['common.js','resources/library.js']:
    subprocess.run(['node','--check',str(root/name)],check=True)
print('Verified',len(data),'items,',len(categories),'categories,',2*(len(categories)+1),'pages, sitemap, languages, link sets, SVG IDs, bookmark exports and JS syntax.')
