from playwright.sync_api import sync_playwright
import time,subprocess,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
errs=[]
def modal_wait(pg,sec=60):
    for i in range(sec*2):
        if pg.evaluate("()=>document.querySelector('#modal').classList.contains('on')"):return pg.inner_text('#mCard')[:200].replace('\n',' | ')
        time.sleep(.5)
    return 'NO MODAL'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport={'width':400,'height':860});pg.on('pageerror',lambda e:errs.append(e.stack[:300]))
    pg.route('**/midi-js-soundfonts/**',lambda r:r.abort());pg.add_init_script("window.fetch=(f=>async(u,o)=>String(u).includes('supabase')?new Response('[]'):f(u,o))(window.fetch)")
    pg.goto('http://localhost:8765/public/index.html');time.sleep(.5)
    pg.evaluate("()=>window.scrollTo(0,document.body.scrollHeight)");time.sleep(.2);pg.screenshot(path='/tmp/home.png')
    setup="""()=>{const T=window.__toca;T.PD.start=async()=>{T.PD.on=true;T.PD.ctx=T.PD.ctx||new AudioContext();return true};T.PD.on=true;T.PD.ctx=T.PD.ctx||new AudioContext();T.PD.mute=()=>{};}"""
    pg.evaluate(setup)
    def inst(k,ty,lvl=1):
        pg.evaluate(f"()=>{{const T=window.__toca;T.S.inst='{k}';T.S.types={{'{k}':'{ty}'}};T.S.level={lvl};T.S.meth='';T.S.wait=false;T.S.band=false;T.S.metro=false;T.render();document.querySelector('#home').classList.add('hidden')}}")
    # games list
    for k,ty in [('voz','v_s'),('voz','v_b'),('pno','pno'),('lam','xil'),('tpt','bb'),('fl','fl'),('vln','vln'),('gtr','gtr'),('arp','arp')]:
        inst(k,ty);print(k,ty,pg.evaluate("()=>window.__toca.gamesOf().join(',')"),pg.evaluate("()=>{const T=window.__toca;T.setClef();return [Math.round(T.DET.minF),Math.round(T.DET.maxF),T.freePool().length]}"))
    # reading with voice types
    for ty in ['v_s','v_t','v_bs']:
        inst('voz',ty)
        pg.evaluate("()=>{const T=window.__toca;T.PD.read=()=>{const F=T.GAMES.g1;if(!F.running)return null;const e=F.mel.ev[F.ni];if(!e||e.rest)return null;return {w:e.n.midi+.02,c:e.n.midi}};T.S.bpm={};T.S.bpm[T.S.level]=140;return T.startGame('g1')}");time.sleep(.4)
        if ty=='v_bs':pg.screenshot(path='/tmp/voz_read.png')
        pg.click('#rGo');print('voz',ty,modal_wait(pg));pg.evaluate("()=>{document.querySelector('#modal').classList.remove('on');document.querySelector('#gBack').click()}")
    for k,ty,g in [('voz','v_m','f1'),('voz','v_a','f4'),('pno','pno_l','g2'),('lam','glk','g3'),('lam','mar','f4'),('pno','pno','g1')]:
        inst(k,ty);pg.evaluate("()=>{window.__toca.PD.read=()=>null}");pg.evaluate(f"()=>window.__toca.startGame('{g}')");time.sleep(.8);print('start',k,ty,g,'ok');pg.screenshot(path=f'/tmp/s_{k}_{g}.png');pg.click('#gBack')
    # BQ brass
    inst('tpt','bb',1)
    pg.evaluate("()=>{const T=window.__toca,B=T.BQ;T.PD.read=()=>{if(B.state!=='run')return null;const tt=(performance.now()-B.t0)/1000,g=B.tgt(tt);return g==null?null:{w:g+.1,c:g+.1-2}};return T.startGame('f5')}");time.sleep(.5)
    pg.screenshot(path='/tmp/bq0.png');pg.click('#bqHear');time.sleep(3);pg.screenshot(path='/tmp/bq_hear.png')
    pg.evaluate("()=>{const B=window.__toca.BQ;B.state='idle'}");pg.click('#bqGo');time.sleep(12);pg.screenshot(path='/tmp/bq1.png');print('BQ brass',modal_wait(pg,60))
    pg.evaluate("()=>{document.querySelector('#modal').classList.remove('on');document.querySelector('#gBack').click()}")
    inst('tbn','tbn',2);pg.evaluate("()=>window.__toca.startGame('f5')");time.sleep(.4);pg.screenshot(path='/tmp/bq_tbn.png');pg.click('#gBack')
    # BQ woodwind
    for k,ty in [('fl','fl'),('sax','sx_a'),('fg','fg'),('ob','ob')]:
        inst(k,ty)
        pg.evaluate("()=>{const T=window.__toca,B=T.BQ;T.PD.read=()=>{if(B.state!=='wait'&&B.state!=='run')return null;const m=B.ref?B.ref.m+.08:60.3;return {c:m+(Math.random()-.5)*.04,w:m}};return T.startGame('f5')}");time.sleep(.4)
        if k in('fl','fg'):pg.screenshot(path=f'/tmp/bqw_{k}0.png')
        pg.click('#bqGo');time.sleep(2.5)
        if k=='sax':pg.screenshot(path='/tmp/bqw_sax1.png')
        print('BQ',k,pg.evaluate("()=>{const T=window.__toca;return [Math.round(T.DET.maxF)]}"),modal_wait(pg,30))
        pg.evaluate("()=>{document.querySelector('#modal').classList.remove('on');document.querySelector('#gBack').click()}")
    # PZ
    for k,ty,lvl in [('vln','vln',0),('vc','vc',2),('gtr','gtr',1)]:
        inst(k,ty,lvl)
        pg.evaluate("""()=>{const T=window.__toca,Z=T.PZ;T.PD.read=()=>{if(Z.state!=='run')return null;const now=T.PD.ctx.currentTime;for(const e of Z.ev){const tt=Z.t0+e.beat*Z.spb+.03-now;if(tt<0&&tt>-.12){T.PD.rms=.05;return {w:Z.op[e.s]+.05,c:Z.op[e.s]}}}T.PD.rms=.001;return null};return T.startGame('f6')}""");time.sleep(.5)
        pg.click('#pzGo');time.sleep(7)
        pg.screenshot(path=f'/tmp/pz_{k}.png');print('PZ',k,modal_wait(pg,90))
        pg.evaluate("()=>{document.querySelector('#modal').classList.remove('on');document.querySelector('#gBack').click()}")
    # today session for voice and piano
    for k,ty in [('voz','v_t'),('pno','pno')]:
        inst(k,ty);print('today',k,pg.evaluate("()=>window.__toca.PLAN?1:0"),pg.evaluate("()=>{const T=window.__toca;return T.gamesOf().join(',')}"))
    b.close()
srv.kill();print('ERR',errs)
