# makes one real page for each category, so that Google can find each of them
import http.server,threading,functools,json,re,os,datetime,html
from playwright.sync_api import sync_playwright
S='/home/claude/shop/site';W='https://emirates-electronics-mega-store.pages.dev/'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):pass
v=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=S));threading.Thread(target=v.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/'%v.server_address[1]
base=open(S+'/index.html').read();px=bytes.fromhex('47494638396101000100800000000000ffffff21f90401000000002c00000000010001000002024401003b')
with sync_playwright() as p:
    g=p.chromium.launch().new_page();g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.fulfill(body=px,content_type='image/gif') if 'unsplash' in r.request.url else r.abort())
    g.goto(U);G=g.evaluate('GUIDES');C=g.evaluate('CATEGORIES.map(c=>[c.id,c.name])');assert {c[0] for c in C}==set(G)
    for i,n in C:
        g.goto(U);g.evaluate("i=>{history.pushState(null,'','/'+i+'/');dispatchEvent(new PopStateEvent('popstate'))}",i);g.wait_for_timeout(150)
        g.evaluate("document.querySelectorAll('#out [style*=animation]').forEach(e=>e.style.animation='')")
        x=g.evaluate("({o:out.innerHTML,g:gd.innerHTML,b:bch.innerHTML,l:lt.textContent,i:li.textContent})");e=lambda t:html.escape(t,quote=True)
        s=base;q=G[i];T=e(q['t']+' | Emirates Electronics')
        s=re.sub(r'<title>.*?</title>',lambda m:f'<title>{T}</title>',s);s=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+e(q['d']),s)
        s=re.sub(r'(<link rel="canonical" href=")[^"]*',lambda m:m[1]+W+i+'/',s);s=re.sub(r'(<meta property="og:url" content=")[^"]*',lambda m:m[1]+W+i+'/',s)
        s=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m[1]+T,s);s=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m[1]+e(q['d']),s)
        ld={"@context":"https://schema.org","@graph":[{"@type":"CollectionPage","name":q['t'],"url":W+i+'/',"description":q['d']},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":W},{"@type":"ListItem","position":2,"name":n,"item":W+i+'/'}]},{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q['f']]}]}
        s=s.replace('</head>','<script type="application/ld+json">'+json.dumps(ld).replace('<','\\u003c')+'</script>\n</head>',1)
        for a,b in(('<div id="front">','<div id="front" hidden>'),('<section id="list" hidden>','<section id="list">'),('<h1 id="lt" tabindex="-1">All Categories</h1>',f'<h1 id="lt" tabindex="-1">{x["l"]}</h1>'),('<p id="li"></p>',f'<p id="li">{e(x["i"])}</p>'),('<div id="out" aria-live="polite"></div>','<div id="out" aria-live="polite">'+x['o']+'</div>'),('<div class="gd" id="gd"></div>','<div class="gd" id="gd">'+x['g']+'</div>'),('role="group" aria-label="Filter by brand"></div>',('' if x['b'] else 'hidden ')+'role="group" aria-label="Filter by brand">'+x['b']+'</div>')):
            assert a in s,a;s=s.replace(a,b,1)
        # the front page's text belongs to the front page: keep it out of the category pages' headings
        s=s.replace('<link rel="preload" as="image" href="/img/t-fr2.webp">\n','')
        os.makedirs(f'{S}/{i}',exist_ok=True);open(f'{S}/{i}/index.html','w').write(s);print(i,len(s),x['l'],'|',re.sub('<[^>]+>',' ',x['o'])[:60].strip())
d=datetime.date.today().isoformat()
open(S+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{W}{x}</loc><lastmod>{d}</lastmod></url>' for x in['']+[c[0]+'/' for c in C])+'</urlset>\n')
