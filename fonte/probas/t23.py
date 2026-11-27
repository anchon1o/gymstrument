from playwright.sync_api import sync_playwright
import time,subprocess,json
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport={'width':400,'height':860});pg.on('pageerror',lambda e:errs.append(e.stack[:400]))
    pg.route('**/midi-js-soundfonts/**',lambda r:r.abort());pg.add_init_script("window.fetch=(f=>async(u,o)=>String(u).includes('supabase')?new Response('[]'):f(u,o))(window.fetch)")
    pg.goto('http://localhost:8765/public/index.html');time.sleep(.4)
    # coverage: every note of levels 0-3 has a fingering
    print(pg.evaluate("""()=>{const T=window.__toca,out={};for(const k of Object.keys(T.INSTR)){const I=T.INSTR[k];if(!['valves','slide','str'].includes(I.kind))continue;for(const ty of I.types){T.S.inst=k;T.S.types={[k]:ty.id};T.S.meth='';let miss=0,n=0;for(let l=0;l<4;l++){T.S.level=l;T.setClef();for(const q of T.freePool()){n++;if(!T.fingOf(q))miss++}}out[k+'.'+ty.id]=miss+'/'+n}}return out}"""))
    pg.evaluate("()=>{const T=window.__toca;T.PD.start=async()=>{T.PD.on=true;T.PD.ctx=T.PD.ctx||new AudioContext();return true};T.PD.on=true;T.PD.ctx=new AudioContext();T.PD.mute=()=>{};T.PD.read=()=>{const F=T.FG;if(!F.running)return null;const e=F.mel.ev[F.ni];if(!e||e.rest)return null;if(window.MISS&&F.ni%3===1)return null;return {w:e.n.midi+.02,c:e.n.midi}}}")
    for k,h,lvl,shot in [('tpt',0,1,1),('tbn',0,1,1),('vln',0,2,1),('gtr',0,2,1),('vc',1,2,0),('cb',0,2,1),('hn',2,1,1),('tba',0,1,0),('euph',0,1,0),('vla',0,2,0)]:
        pg.evaluate(f"()=>{{const T=window.__toca;T.S.inst='{k}';T.S.types={{}};T.S.level={lvl};T.S.fgHelp={h};T.S.bpm={{}};T.S.wait=false;T.S.band=false;T.S.metro=false;window.MISS={'true' if h==2 else 'false'};T.render();document.querySelector('#home').classList.add('hidden')}}")
        pg.evaluate("()=>window.__toca.startGame('g4')");time.sleep(.5)
        if shot:pg.screenshot(path=f'f_{k}_0.png')
        pg.evaluate("()=>{const T=window.__toca;T.S.bpm[T.S.level]=140;document.querySelector('#rGo').click()}")
        time.sleep(6)
        if shot:pg.screenshot(path=f'f_{k}_1.png')
        for i in range(60):
            if pg.evaluate("()=>document.querySelector('#modal').classList.contains('on')"):break
            time.sleep(.5)
        print(k,h,pg.inner_text('#mCard')[:230].replace('\n',' | '))
        pg.evaluate("()=>{document.querySelector('#modal').classList.remove('on');document.querySelector('#gBack').click()}");time.sleep(.2)
    # tablet landscape
    pg.set_viewport_size({'width':1024,'height':700})
    pg.evaluate("()=>{const T=window.__toca;T.S.inst='tpt';T.S.fgHelp=0;T.render();return T.startGame('g4')}");time.sleep(.5);pg.screenshot(path='f_wide.png')
    b.close()
srv.kill();print('ERR',errs)
