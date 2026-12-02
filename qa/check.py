from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True)
 for name,w,h in [('mobile',430,932),('desktop',1440,900)]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1,is_mobile=name=='mobile',has_touch=name=='mobile')
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  page.goto((root/'index.html').as_uri());page.wait_for_timeout(1600)
  def shot(label):page.screenshot(path=str(root/'qa'/f'{name}-{label}.png'))
  def advance(seconds):
   page.evaluate('(seconds)=>{cancelAnimationFrame(raf);raf=0;for(let t=0;t<seconds;t+=CONFIG.step)step(CONFIG.step);renderUI();draw();}',seconds)
  shot('closed')
  page.evaluate('()=>{liquidMenu.open();cancelAnimationFrame(raf);raf=0;}');advance(.10);shot('early');advance(.20);shot('mid');advance(1.1);shot('open')
  page.evaluate('liquidMenu.preview(1)');page.wait_for_timeout(850);shot('preview')
  page.evaluate('()=>{liquidMenu.close();cancelAnimationFrame(raf);raf=0;}');advance(.28);page.wait_for_timeout(300);shot('close');advance(1.4)
  print(name,json.dumps({'stats':page.evaluate('liquidMenu.stats'),'errors':errors,'images':page.evaluate('Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0)'),'fonts':page.evaluate('document.fonts.check("16px Instrument")')}),flush=True)
  page.close()
 browser.close()
