import shutil,io,hashlib
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
def grab(report):
    paths=report['paths']={}
    data=io.BytesIO()
    seen=set()
    with sync_playwright() as pw:
        exe=next((shutil.which(n) for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if shutil.which(n)),None)
        if not exe: raise RuntimeError('Chrome or Chromium required')
        browser=pw.chromium.launch(executable_path=exe,headless=True,chromium_sandbox=True)
        page=browser.new_page(viewport={'width':1920,'height':1080},service_workers='block')
        def route(r):
            req=r.request
            u=urlsplit(req.url)
            if u.netloc=='127.0.0.1:18787' and req.method=='GET' and u.scheme=='http':
                r.continue_()
            else:r.abort()
        page.route('**/*',route)
        def observe(r):
            import re
            path=urlsplit(r.url).path
            if len(paths)<60 and re.fullmatch(r'/[a-zA-Z0-9_./-]{1,90}',path):
                paths[path]=r.status
        page.on('response',observe)
        page.goto('http://127.0.0.1:18787/rag',wait_until='domcontentloaded',timeout=15000)
        js="""() => {
         for (let p of document.querySelectorAll('canvas,img,video')) {
          let box=p.getBoundingClientRect();
          if(box.width<300||box.height<150) continue;
          for(let a=p.parentElement;a;a=a.parentElement){
           if(/72508e/i.test(a.innerText))break;
           if(/728ba0/i.test(a.innerText))return p;
          }
         }
         return null;
        }"""
        page.wait_for_function(js,timeout=12000)
        page.wait_for_timeout(1800)
        for i in range(30):
            el=page.evaluate_handle(js).as_element()
            if el:
                buf=el.screenshot(timeout=3000)
                key=hashlib.sha256(buf).digest()
                if key not in seen:
                    seen.add(key)
                    data.write(f'{len(seen)} {len(buf)} -1\n'.encode()+buf)
                    if len(seen)==9:break
            page.wait_for_timeout(200)
        browser.close()
    return data.getvalue()
