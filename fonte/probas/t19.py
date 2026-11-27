from playwright.sync_api import sync_playwright
import time,subprocess,json
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':400,'height':800})
    pg=ctx.new_page()
    pg.on('pageerror',lambda e:errs.append(e.stack[:400]))
    pg.add_init_script("window.fetch=async()=>new Response('[]')")
    pg.goto('http://localhost:8765/public/index.html'); time.sleep(.5)
    pg.screenshot(path='v_home0.png')
    # choose trumpet
    pg.click('.inst[data-k="tpt"]'); time.sleep(.3)
    pg.evaluate("()=>{const T=window.__toca;T.S.level=1;T.S.meth='';T.render()}")
    pg.screenshot(path='v_setup0.png',full_page=True)
    # mock audio: cheat player that misses one note
    pg.evaluate("""()=>{const T=window.__toca;T.PD.start=async()=>{T.PD.on=true;T.PD.ctx=new AudioContext();return true};T.PD.on=true;T.PD.ctx=new AudioContext();
      window.BAD=null;window.skipping=false;
      T.PD.read=()=>{const P=T.PLAN;const g=P.on?P.steps[P.i]:window.G;const X=T.GAMES.g2,D=T.GAMES.g3;let tg=null,o=null;
        if(g==='g2'&&X.state==='wait'){tg=X.seq[X.i];o=X}else if(g==='g3'&&D.state==='listen'){tg=D.seq[D.i];o=D}
        if(!tg)return null;if(window.BAD==null)window.BAD=tg.midi;
        if(tg.midi===window.BAD){if(!window.skipping){window.skipping=true;setTimeout(()=>{o.next(false);window.skipping=false},300)}return null}
        return {w:tg.midi+0.03,c:tg.midi}}}""")
    pg.evaluate("()=>window.__toca.PLAN.start(['g2','g3'])");
    for i in range(80):
        time.sleep(.5)
        if pg.evaluate("()=>document.querySelector('#modal').classList.contains('on')"):break
    time.sleep(.5); pg.screenshot(path='v_step1.png')
    print('step1 modal:',pg.inner_text('#mCard')[:400].replace('\n',' | '))
    pg.click('#mNext')
    for i in range(120):
        time.sleep(.5)
        if pg.evaluate("()=>document.querySelector('#modal').classList.contains('on')"):break
    time.sleep(.5); pg.screenshot(path='v_step2.png')
    print('step2 modal:',pg.inner_text('#mCard')[:400].replace('\n',' | '))
    pg.click('#mNext'); time.sleep(.6)
    pg.screenshot(path='v_done.png')
    print('done:',pg.inner_text('#mCard')[:400].replace('\n',' | '))
    pg.click('#mB'); time.sleep(.4)
    pg.screenshot(path='v_setup1.png',full_page=True)
    st=pg.evaluate("()=>{const T=window.__toca;return {ns:T.S.ns,days:T.S.days,streak:T.DAY.streak(),bad:window.BAD,plan:T.PLAN.on}}")
    print(json.dumps(st)[:900])
    print('revGo visible:',pg.evaluate("()=>!document.querySelector('#revGo').classList.contains('hidden')"))
    # review session pool
    pg.click('#revGo'); time.sleep(.6)
    print('review pool:',pg.evaluate("()=>window.__toca.freePool().map(n=>n.midi)"),'steps',pg.evaluate("()=>window.__toca.PLAN.steps"))
    pg.screenshot(path='v_review.png')
    pg.click('#gBack'); time.sleep(.3)
    print('after back REV cleared:',len(pg.evaluate("()=>window.__toca.freePool()")))
    # share link
    u=pg.evaluate("()=>window.__toca.shareURL()"); print('share',u)
    pg.evaluate("()=>{const T=window.__toca;T.S.inst='vln';T.S.level=0;T.render()}")
    pg2=ctx.new_page(); pg2.on('pageerror',lambda e:errs.append(e.stack[:400]))
    pg2.goto(u.replace('tpt','cl').replace('t=bb','t=cl_bb')); time.sleep(.6)
    print('link ->',pg2.evaluate("()=>[window.__toca.S.inst,window.__toca.S.level,location.hash,!document.querySelector('#setup').classList.contains('hidden')]"))
    pg2.screenshot(path='v_link.png')
    # home with streak
    pg.evaluate("()=>{document.querySelector('#gBack');}")
    pg.goto('http://localhost:8765/public/index.html'); time.sleep(.5); pg.screenshot(path='v_home1.png')
    # other games still start in plan for strings / flute (warm-up step)
    for k in ['vln','fl','gtr','tba']:
        pg.evaluate(f"()=>{{const T=window.__toca;T.S.inst='{k}';T.S.level=1;T.render();T.PD.start=async()=>{{T.PD.on=true;T.PD.ctx=new AudioContext();return true}};T.PD.on=true;T.PD.ctx=T.PD.ctx||new AudioContext();T.PD.read=()=>null;T.PLAN.start(['{'f3' if k in ('vln','gtr') else 'f1'}','f4','g1'])}}"); time.sleep(2.2)
        print(k,pg.inner_text('#gStat'),pg.inner_text('#gTitle'))
        pg.click('#gBack'); time.sleep(.2)
    b.close()
srv.kill()
print('ERRORS',errs)
