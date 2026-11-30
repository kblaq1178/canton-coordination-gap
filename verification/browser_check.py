from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).resolve().parent.parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 # file:// navigation is blocked by this environment; load exact HTML bytes.
 page.set_content((root/'docs/index.html').read_text()); assert page.locator('#gain').inner_text()=='100.00 pp';assert page.locator('#original').inner_text()=='$30M'
 page.locator('#availability').select_option('2');assert page.locator('#gain').inner_text()=='0.00 pp';assert page.locator('#eligible').inner_text()=='$10M'
 page.locator('#reset').click();page.locator('#mode').select_option('aggregate');page.locator('#preset').select_option('5');assert '63.45%' in page.locator('#outcomes').inner_text();assert page.locator('#gain').inner_text()=='50.73 pp'
 page.locator('#availability').select_option('seeded');page.locator('#denom').select_option('eligible');assert '55.11%' in page.locator('#outcomes').inner_text()
 page.locator('#mode').select_option('graph');page.locator('#seed').fill('42');assert page.locator('#obligations tr').count()==12
 with page.expect_download() as d: page.locator('#export').click()
 assert d.value.suggested_filename=='coordination-scenario.json'
 page.locator('#reset').click();page.screenshot(path=root/'verification/explorer-desktop.png',full_page=True)
 page.set_viewport_size({'width':360,'height':800});page.screenshot(path=root/'verification/explorer-mobile.png',full_page=True);assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth');assert not errors,errors
 b.close()
 print('Chromium (HTML bytes via set_content): default, exclusion, reset, aggregate, eligible denominator, graph, JSON export, 360px layout; no page errors.')
