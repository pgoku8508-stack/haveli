import http.server,threading,functools,json,urllib.parse
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):pass
v=http.server.ThreadingHTTPServer(('127.0.0.1',8141),functools.partial(H,directory='/home/claude/shop/site'));threading.Thread(target=v.serve_forever,daemon=True).start();U='http://127.0.0.1:8141/'
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def pg(w,h):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)));return g
    g=pg(1366,768);g.goto(U+'air-conditioners/');g.wait_for_timeout(900);print(g.title(),'|',g.inner_text('#lt'),g.locator('#out .pc').count(),g.locator('#bch button').all_inner_texts(),g.locator('#gd details').count());g.screenshot(path='n1.png')
    g.locator('#bch button',has_text='Haier').click();print('brand chip',g.inner_text('#lt'),g.locator('#out .pc').count());g.locator('#bch button').first.click()
    g.locator('#out [data-save]').nth(0).click();g.locator('#out [data-save]').nth(1).click();g.wait_for_timeout(400);print('tray',g.inner_text('#tn'),urllib.parse.unquote(g.locator('#ts').get_attribute('href'))[-230:]);g.locator('#tc').click();g.wait_for_timeout(400);g.screenshot(path='n2.png');g.locator('[data-drop]').first.click();g.wait_for_timeout(200);print('dialog open after one is left',g.evaluate('dg.open'),g.inner_text('#tn'))
    g.locator('#out [data-view]').nth(2).click();g.wait_for_timeout(400);g.screenshot(path='n3.png');g.keyboard.press('Escape');g.wait_for_timeout(100);print('closed',not g.evaluate('dg.open'))
    g.reload();g.wait_for_timeout(500);print('list kept',g.inner_text('#tn'))
    g.locator('[data-size]').click();g.wait_for_timeout(900);print('to size',g.evaluate('location.pathname+location.hash'),g.inner_text('#rs b'),g.evaluate("Math.round(document.getElementById('size').getBoundingClientRect().top)"));g.wait_for_timeout(700);g.screenshot(path='n4.png')
    def ac(l,w,q=3,s=0):return g.evaluate("([l,w,q,s])=>0",[l,w,q,s])
    for _ in range(4):g.locator('#fd [data-k=l][data-d="1"]').click()
    print('18x14',g.inner_text('#rs b'));g.locator('#fd input').check();print('sun',g.inner_text('#rs b'))
    g.locator('#tb [data-t=gy]').click();print('gy',g.inner_text('#rs b'),g.inner_text('#rs p'));g.locator('#tb [data-t=tv]').click();print('tv',g.inner_text('#rs b'))
    g.locator('#cats a[href="/tvs/"]').click();g.wait_for_timeout(300);print('nav',g.evaluate('location.pathname'),g.title(),g.evaluate("document.querySelector('link[rel=canonical]').href"));g.go_back();g.wait_for_timeout(300);print('back',g.evaluate('location.pathname+location.hash'),g.evaluate('front.hidden'))
    g.goto(U+'#geysers');g.wait_for_timeout(400);print('old link',g.evaluate('location.pathname'),g.inner_text('#lt'));g.locator('.logo').click();g.wait_for_timeout(300);print('home',g.evaluate('location.pathname+location.hash'),g.evaluate('scrollY'))
    g.goto(U+'tvs/');g.locator('#find').click();g.wait_for_timeout(200);g.keyboard.type('haier ac');g.wait_for_timeout(200);print('search',g.evaluate('location.pathname+location.hash'),g.inner_text('#lt'),g.locator('#out .pc').count())
    g.goto(U+'#brand-haier');g.wait_for_timeout(300);print('brand',g.inner_text('#lt'),g.locator('#out .pc').count())
    bad=[]
    for u in ['']+g.evaluate('CATEGORIES.map(c=>c.id+"/")'):
        for w in(320,390,768,1366):
            q=pg(w,800);q.goto(U+u);q.wait_for_timeout(60);z=q.evaluate("[document.documentElement.scrollWidth,[...document.images].filter(i=>i.src.includes('127.0.0.1')&&i.complete&&!i.naturalWidth).length,[...document.querySelectorAll('main a[href]')].filter(a=>a.getAttribute('href').startsWith('#')&&!a.closest('#ring')).length]")
            if z[0]>w or z[1] or z[2]:bad.append((u,w,z))
            q.close()
    print('problems',bad,'errors',er)
    m=pg(390,844);m.goto(U+'refrigerators/');m.wait_for_timeout(500);m.locator('#out [data-save]').nth(0).click();m.locator('#out [data-save]').nth(1).click();m.wait_for_timeout(500);m.screenshot(path='n5.png');m.locator('#tc').click();m.wait_for_timeout(300);m.screenshot(path='n6.png');m.goto(U+'#size');m.wait_for_timeout(900);m.screenshot(path='n7.png');m.goto(U+'refrigerators/');m.locator('#gd').scroll_into_view_if_needed();m.wait_for_timeout(300);m.screenshot(path='n8.png')
