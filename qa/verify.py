from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parents[1];url=(root/'index.html').as_uri();report={}
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True)
 for name,w,h,touch in [('mobile',430,932,True),('desktop',1440,900,False)]:
  context=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=touch,is_mobile=touch)
  page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda m: errors.append(m.text) if m.type=='error' else None)
  page.goto(url);page.wait_for_timeout(1500)
  page.locator('#toggle').click();page.wait_for_timeout(2000)
  assert page.locator('#toggle').get_attribute('aria-expanded')=='true'
  assert page.evaluate('document.activeElement===document.querySelector(".menu-link")')
  page.keyboard.press('Shift+Tab');assert page.evaluate('document.activeElement.id==="toggle"')
  page.keyboard.press('Tab');assert page.evaluate('document.activeElement===document.querySelector(".menu-link")')
  if touch:
   page.locator('.menu-link').nth(1).tap();page.wait_for_timeout(750)
   assert page.locator('.preview').evaluate('(el)=>el.classList.contains("visible")')
   assert page.locator('#toggle').get_attribute('aria-expanded')=='true'
  else:
   page.locator('.menu-link').nth(1).hover();page.wait_for_timeout(750)
   assert page.locator('.preview').evaluate('(el)=>el.classList.contains("visible")')
  page.keyboard.press('Escape');page.wait_for_timeout(1200)
  assert page.evaluate('document.activeElement.id==="toggle"')
  assert page.locator('#menu').get_attribute('aria-hidden')=='true'
  # Reverse repeatedly before the spring settles.
  for i in range(7):
   page.locator('#toggle').click();page.wait_for_timeout(80)
  page.wait_for_timeout(1500);assert page.locator('#toggle').get_attribute('aria-expanded')=='true'
  page.set_viewport_size({'width':h,'height':w});page.wait_for_timeout(250)
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.keyboard.press('Escape');page.wait_for_timeout(1200)
  assert not page.locator('#menu').evaluate('(el)=>el.classList.contains("is-active")')
  page.keyboard.press('r');page.set_viewport_size({'width':w,'height':h})
  report[name]={'stats':page.evaluate('liquidMenu.stats'),'errors':errors,'focusTrap':True,'rapidReversal':True,'resize':True,'preview':True}
  context.close()
 for name,suffix,motion in [('fallback','?fallback=1','no-preference'),('reduced','','reduce'),('record','?record=1','no-preference')]:
  page=browser.new_page(viewport={'width':430,'height':932},reduced_motion=motion)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(url+suffix)
  if name=='record':
   page.wait_for_timeout(7600);assert page.locator('#toggle').get_attribute('aria-expanded')=='false';assert page.locator('#sound').is_hidden()
  else:
   page.locator('#toggle').click();page.wait_for_timeout(1300);page.screenshot(path=str(root/'qa'/f'{name}-open.png'))
   assert page.locator('#toggle').get_attribute('aria-expanded')=='true'
   page.keyboard.press('Escape');page.wait_for_timeout(1200);assert page.locator('#menu').get_attribute('aria-hidden')=='true'
  report[name]={'stats':page.evaluate('liquidMenu.stats'),'errors':errors,'passed':True};page.close()
 browser.close()
(root/'qa'/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
