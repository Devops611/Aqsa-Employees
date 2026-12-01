import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['node','server.mjs'],env={**__import__('os').environ,'PORT':'38129'})
try:
 time.sleep(.5)
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  for width in [320,768,1440]:
   page=b.new_page(viewport={'width':width,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   for locale in ['en','ar','bn','ur','hi']:
    page.goto(f'http://127.0.0.1:38129/{locale}');assert page.locator('h1').count()==1;assert page.locator('html').get_attribute('dir')==('rtl' if locale in ['ar','ur'] else 'ltr');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(width,locale)
   page.goto('http://127.0.0.1:38129/en/careers/apply?position=car');assert page.locator('[name=position]').input_value()=='Car Delivery Driver';assert page.locator('button[type=submit]').is_disabled();assert not errors,errors
   page.close()
  b.close()
 print('PASS: 15 homepage viewport/locale checks, 3 recruitment preselection and disabled submission checks; no uncaught JS errors.')
finally:
 s.terminate();s.wait()
