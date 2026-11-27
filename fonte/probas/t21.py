from playwright.sync_api import sync_playwright
import time,subprocess
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':400,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/version.json*',lambda r:r.fulfill(status=200,body='{"v":"1.4","date":"24/11/2026"}',headers={'content-type':'application/json'}))
    pg.goto('http://localhost:8765/public/index.html');time.sleep(.5)
    print('labels',pg.evaluate("()=>[...document.querySelectorAll('.ver')].map(e=>e.textContent)"))
    pg.evaluate("()=>{window.__forceVer=1;return window.__toca.checkVer()}");time.sleep(.5)
    print('banner',pg.evaluate("()=>{const d=document.querySelector('.upd');return d&&d.innerText}"))
    pg.screenshot(path='v_ver.png',full_page=False)
    pg.evaluate("()=>window.scrollTo(0,document.body.scrollHeight)");time.sleep(.2);pg.screenshot(path='v_ver2.png')
    b.close()
srv.kill();print('ERR',errs)
