from playwright.sync_api import sync_playwright
import time,subprocess
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
    pg=b.new_page(viewport={'width':400,'height':800})
    pg.on('pageerror',lambda e:print('ERR',e.stack[:300]))
    pg.add_init_script("window.fetch=async()=>new Response('[]')")
    pg.goto('http://localhost:8765/public/index.html'); time.sleep(.5)
    pg.screenshot(path='h2.png',full_page=True)
    pg.evaluate("()=>{const T=window.__toca;T.PD.read=()=>null;T.PD.start=async()=>{T.PD.ctx=new AudioContext();return true}}")
    pg.click('.inst[data-k=arp]'); time.sleep(.3); pg.screenshot(path='h3.png')
    for lv in range(4):
        pg.evaluate(f"()=>{{window.__toca.S.level={lv};window.__toca.render()}}")
        for g in ['g1','g2','g3','f3','f4','rk']:
            pg.evaluate(f"()=>window.__toca.startGame('{g}')"); time.sleep(.15); pg.evaluate("()=>document.querySelector('#gBack').click()")
    b.close()
srv.kill()
