from pathlib import Path
from playwright.sync_api import sync_playwright
from html.parser import HTMLParser
import re
screens = Path('preview-screenshots')
screens.mkdir(exist_ok=True)
root=Path(__file__).resolve().parent / 'preview'
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox'])
 for width in [390,1280]:
  page=b.new_page(viewport={'width':width,'height':900},color_scheme='dark')
  page.route('https://**/*', lambda route: route.fulfill(status=200,body='') if '/embed/' in route.request.url else route.abort())
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  for f in sorted(root.glob('*.html')):
   page.goto(f.as_uri()); page.evaluate("localStorage.removeItem('dch-school-theme'); localStorage.removeItem('dch-theme')"); page.reload(); assert page.locator('h1').count()==1
   assert page.locator('header .brand img').evaluate('(img)=>img.complete && img.naturalWidth>0')
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), (f.name,width,'overflow')
   for link in page.locator('a[href]').all():
    url=link.get_attribute('href')
    if url.startswith('http'):continue
    path,_,anchor=url.partition('#')
    assert (root/path).is_file() if path else page.locator('#'+anchor).count()==1, (f.name,url)
   page.screenshot(path=str(screens / f'{f.stem}-{width}-dark.png'))
   page.locator('[data-dch-theme-control]').click(); assert page.locator('html').get_attribute('data-theme')=='light'
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), (f.name,width,'light overflow')
   page.screenshot(path=str(screens / f'{f.stem}-{width}-light.png'))
   if f.name.startswith('lesson'):
    page.locator('input[value="0"]').first.check();page.locator('.quiz button').click();assert 'Попробуйте' in page.locator('output').inner_text()
    page.locator('input[value="1"]').check();page.locator('.quiz button').click();assert 'Верно' in page.locator('output').inner_text()
    assert page.locator('.course-figure img').evaluate('(img)=>img.complete && img.naturalWidth>0')
    assert 'rutube.ru/play/embed/' in page.locator('.video-frame iframe').get_attribute('src')
    if page.locator('button[data-embed*="youtube"]').count():
     page.locator('button[data-embed*="youtube"]').click();assert 'youtube-nocookie.com/embed/' in page.locator('.video-frame iframe').get_attribute('src')
     page.locator('button[data-embed*="rutube"]').click();assert 'rutube.ru/play/embed/' in page.locator('.video-frame iframe').get_attribute('src')
   assert not errors, errors
   print(width,f.name,'PASS')
  page.close()
 b.close()
