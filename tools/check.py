"""Test the site through real local HTTP navigation with Chromium and Playwright."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import os
import shutil
from threading import Thread
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
EVIDENCE = ROOT / 'evidence'
class SilentHandler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass
server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SilentHandler, directory=str(SITE)))
Thread(target=server.serve_forever, daemon=True).start()
origin = f'http://127.0.0.1:{server.server_port}'
pages = {'ru': 'index.html', 'kk': 'kk.html', 'en': 'en.html', 'ja': 'ja.html'}
rows = []
def check(test, result, detail):
    rows.append({'test': test, 'result': 'PASS' if result else 'FAIL', 'evidence': detail})
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN') or shutil.which('chromium'), args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':1440,'height':960})
    external, failed, js_errors = set(), set(), []
    page.on('request',lambda r: external.add(r.url) if not r.url.startswith(origin+'/') else None)
    page.on('response',lambda r: failed.add(r.url) if r.status>=400 else None)
    page.on('pageerror',lambda e: js_errors.append(str(e)))
    for lang, filename in pages.items():
        page.goto(origin+'/'+filename)
        check(f'{lang} / identity and encoding',page.locator('html').get_attribute('lang')==lang and page.evaluate('document.characterSet')=='UTF-8' and '�' not in page.locator('body').inner_text(),filename)
        check(f'{lang} / title, description and headings',len(page.title())>10 and page.locator('meta[name=description]').get_attribute('content') and page.locator('h1').count()==1 and len(page.locator('h2').all_text_contents())>=4,page.title())
        for code in ['CSCI2105', 'LAN1176']:
            check(f'{lang} / completed course {code}', code in page.locator('#education').inner_text(), code)
        check(f'{lang} / project origin and development', 'WhatsApp' in page.locator('#project').inner_text() and page.locator('#project p').count()>=2, 'First-person case study')
        check(f'{lang} / future goal', 'Brand Print' in page.locator('#future').inner_text(), 'Future section')
        check(f'{lang} / no broken fragment targets',page.locator('a[href^="#"]').evaluate_all("links=>links.every(link=>document.getElementById(link.hash.substring(1)))"),'All local anchors')
        check(f'{lang} / no editable or embedded third-party inputs',page.locator('form, input, iframe, object').count()==0,'Static pages')
        for section in ['education','project','interests']:
            page.locator(f'.main-nav a[href="#{section}"]').click()
            check(f'{lang} / {section} anchor',page.url.endswith('#'+section) and page.locator('#'+section).is_visible(),page.url.split('/')[-1])
        for code in pages:
            page.locator(f'.langs a[lang="{code}"]').click()
            check(f'{lang} → {code} / retain interests section',page.locator('html').get_attribute('lang')==code and page.url.endswith('#interests'),page.url.split('/')[-1])
            page.locator(f'.langs a[lang="{lang}"]').click()
        for width in [320,390,670,768,1024,1440]:
            page.set_viewport_size({'width':width,'height':900})
            check(f'{lang} / {width}px layout',page.evaluate('document.documentElement.scrollWidth <= innerWidth'),str(page.evaluate('document.documentElement.scrollWidth')))
            if width<=670:
                check(f'{lang} / {width}px language target size',page.locator('.langs a').evaluate_all('links=>links.every(a=>a.offsetWidth>=44 && a.offsetHeight>=44)'), '44px minimum')
        check(f'{lang} / picture, alt and loaded asset',page.locator('figure img').evaluate('e=>e.complete && e.naturalWidth>0 && e.alt.length>10'),'Dobsonian illustration')
        page.goto(origin+'/'+filename)
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        check(f'{lang} / keyboard skip link',page.evaluate('document.activeElement.id')=='main','Keyboard navigation to main')
    page.set_viewport_size({'width':1440,'height':960})
    page.goto(origin+'/index.html')
    page.screenshot(path=str(EVIDENCE/'desktop.png'))
    page.set_viewport_size({'width':390,'height':844})
    page.screenshot(path=str(EVIDENCE/'mobile.png'))
    check('No missing resources',not failed,str(sorted(failed)))
    check('No external requests',not external,str(sorted(external)))
    check('No JavaScript exceptions',not js_errors,str(js_errors))
    check('No site cookies',not page.context.cookies(),'Fresh browser context')
    context = browser.new_context(java_script_enabled=False)
    nojs=context.new_page()
    nojs.goto(origin+'/index.html')
    nojs.locator('.langs a[lang="kk"]').click()
    nojs.locator('.main-nav a[href="#project"]').click()
    check('JavaScript disabled / content and navigation',nojs.url.endswith('kk.html#project') and nojs.locator('h1').is_visible(),'Ordinary links')
    errors=context.request.get(origin+'/missing-page.html')
    check('Local host returns 404 on unknown suffix',errors.status==404,str(errors.status))
    browser.close()
size = max((SITE / s).stat().st_size for s in pages.values())+sum(p.stat().st_size for p in (SITE/'assets').iterdir() if p.is_file())
check('Initial transfer budget',size<500*1024,f'{size} bytes uncompressed (one page plus all assets)')
(EVIDENCE/'test-results.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2),encoding='utf-8')
server.shutdown()
for row in rows:
    if row['result']!='PASS': print(row)
print(f'{sum(r["result"]=="PASS" for r in rows)}/{len(rows)} checks passed in Chromium.')
if any(row['result']!='PASS' for row in rows):
    raise SystemExit(1)
