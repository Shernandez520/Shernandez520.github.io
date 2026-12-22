from pathlib import Path
import os
import tempfile
from playwright.sync_api import sync_playwright
site = Path(__file__).resolve().parents[1] / 'index.html'
with sync_playwright() as p:
  options = {'executable_path': os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}
  browser = p.chromium.launch(**options)
  for width,height in [(1440,1000),(1024,768),(768,900),(640,844),(390,844),(320,800)]:
    page=browser.new_page(viewport={'width':width,'height':height},reduced_motion='reduce')
    errors=[]
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.goto(site.as_uri())
    page.locator('h1').wait_for()
    assert page.title().startswith('SheilaOS')
    assert page.locator('#overview a[href="Sheila_Hernandez_Resume.pdf"][download]').is_visible()
    assert page.locator('#overview .hero-actions a.contact-button[href="https://www.linkedin.com/in/sheila-aiworkflow/"]').is_visible()
    assert page.locator('#overview .hero-actions a[href="https://github.com/Shernandez520"]').is_visible()
    boxes=page.locator('.hero-actions .button').evaluate_all('(els) => els.map(e => { const r=e.getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; })')
    assert len(boxes)==5
    assert page.locator('#connect a[href="mailto:hire.sheilahernandez@gmail.com"]').is_visible()
    assert page.locator('aside nav .nav-link').count()==7
    if width <= 850:
      nav=page.locator('aside nav')
      assert nav.evaluate('(el) => el.scrollWidth <= el.clientWidth + 1'), f'mobile nav overflow at {width}'
      assert nav.locator('a').evaluate_all('(els) => els.every(e => {const r=e.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth + 1 && r.top >= 0 && r.bottom <= innerHeight;})'), f'clipped mobile navigation at {width}'
      assert page.locator('aside nav a[href="#connect"]').is_visible()
      assert page.locator('aside nav a[href="#resume"]').is_visible()
    assert page.locator('#overview .hero-actions a.email-button[href="mailto:hire.sheilahernandez@gmail.com"]').is_visible()
    assert max(b['w'] for b in boxes[:4])-min(b['w'] for b in boxes[:4])<1, f'button widths at {width}'
    assert max(b['h'] for b in boxes)-min(b['h'] for b in boxes)<1, f'button heights at {width}'
    assert abs(boxes[0]['x']-boxes[2]['x'])<1 and abs(boxes[1]['x']-boxes[3]['x'])<1
    assert abs(boxes[0]['y']-boxes[1]['y'])<1 and abs(boxes[2]['y']-boxes[3]['y'])<1
    assert boxes[2]['y']>boxes[0]['y'] and boxes[1]['x']>boxes[0]['x']
    assert abs(boxes[4]['x']-boxes[0]['x'])<1 and abs(boxes[4]['x']+boxes[4]['w']-(boxes[1]['x']+boxes[1]['w']))<1
    assert boxes[4]['y']>boxes[2]['y']
    assert page.locator('body').evaluate('(e) => e.scrollWidth <= window.innerWidth+1'), f'horizontal overflow at {width}'
    assert all(page.locator('img').evaluate_all('(imgs) => imgs.map(i => i.complete && i.naturalWidth > 0)'))
    assert page.locator('.project-card:visible').count()==6
    page.locator('[data-filter="product"]').click()
    assert page.locator('.project-card:visible').count()==1
    page.locator('[data-filter="systems"]').click()
    assert page.locator('.project-card:visible').count()==2
    page.locator('[data-filter="all"]').click()
    page.locator('summary').first.click()
    assert page.locator('details[open]').count()==1
    page.locator('summary').first.click()
    page.locator('a[href="#releases"]').first.click()
    assert page.evaluate('location.hash')=='#releases'
    page.locator('a[href="#resume"]').first.click()
    assert page.evaluate('location.hash')=='#resume'
    assert page.locator('#resume a[href="Sheila_Hernandez_Resume.pdf"][download]').count()==1
    assert (site.parent/'Sheila_Hernandez_Resume.pdf').is_file()
    assert not errors,errors
    page.goto(site.as_uri()+'#artcheck')
    page.wait_for_function('document.querySelector("#artcheck details").open')
    assert page.locator('#artcheck').is_visible()
    page.wait_for_function('document.querySelector("#artcheck").getBoundingClientRect().top >= (window.innerWidth <= 850 ? document.querySelector(".sidebar").getBoundingClientRect().bottom : 0) - 1')
    page.locator('[data-filter="automation"]').click()
    page.evaluate('location.hash = "#four51"')
    page.wait_for_function('document.querySelector("#four51 details").open')
    assert page.locator('#four51').is_visible()
    assert page.locator('[data-filter="all"]').get_attribute('aria-pressed')=='true'
    assert not errors,errors
    page.goto(site.as_uri())
    page.screenshot(path=str(Path(tempfile.gettempdir()) / f'sheilaos-{width}.png'), full_page=False)
    print(f'PASS {width}x{height}: no overflow, images, filters, case studies, anchors, résumé download, no JavaScript errors')
    page.close()
  page=browser.new_page(java_script_enabled=False,viewport={'width':320,'height':800})
  page.goto(site.as_uri());assert page.locator('.project-card:visible').count()==6
  assert page.locator('.filters').is_hidden()
  assert page.locator('aside nav').evaluate('(el) => el.scrollWidth <= el.clientWidth + 1')
  assert page.locator('aside nav a[href="#connect"]').is_visible()
  page.locator('summary').first.click();assert page.locator('details[open]').count()==1
  page.goto(site.as_uri()+'#finalizer')
  assert page.locator('#finalizer').is_visible()
  page.locator('#finalizer summary').click();assert page.locator('#finalizer details').evaluate('(e) => e.open')
  print('PASS no-JavaScript fallback and direct anchor')
  browser.close()
