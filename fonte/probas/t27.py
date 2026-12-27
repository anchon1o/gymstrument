# 1.9: detección con son sintético en todo o rango dos instrumentos novos, e partidas completas
from playwright.sync_api import sync_playwright
import subprocess,time,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..');srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=-3,stderr=-3);time.sleep(1)
try:
 with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':390,'height':700})
    pg.route('**/midi-js-soundfonts/**',lambda r:r.abort());pg.route('**/fonts.g*/**',lambda r:r.abort());pg.on('pageerror',lambda e:print('ERR',e.stack[:300]))
    pg.add_init_script("window.fetch=(f=>async(u,o)=>String(u).includes('supabase')?new Response('[]'):f(u,o))(window.fetch)")
    pg.goto('http://localhost:8765/public/index.html')
    print(pg.evaluate("""async()=>{const T=window.__toca,PD=T.PD,out={};const ac=PD.actx()||PD.ctx,an=ac.createAnalyser();an.fftSize=4096;PD.an=an;PD.buf=PD.buf||new Float32Array(an.fftSize);PD.half=new Float32Array(2048);PD.ctx=ac;PD.on=true;await ac.resume();
     const w=ms=>new Promise(r=>setTimeout(r,ms));
     for(const k of ['oca','gai','aco','uku','bxe','voz','pno'])for(const ty of T.INSTR[k].types){T.S.inst=k;T.S.types={[k]:ty.id};T.S.level=3;T.setClef();const P=T.freePool().map(x=>x.midi).sort((a,b)=>a-b),pick=[P[0],P[P.length>>1],P[P.length-1]],res=[];
      for(const m of pick){const f=440*2**((m-ty.tr-69)/12),o=ac.createOscillator(),g=ac.createGain();g.gain.value=.2;if(k==='oca')o.type='sine';else o.setPeriodicWave(ac.createPeriodicWave(new Float32Array(8),new Float32Array([0,1,.7,.5,.35,.2,.1,.05])));o.frequency.value=f;o.connect(g).connect(an);o.start();await w(230);const r=PD.read();o.stop();await w(120);if(!r||Math.abs(r.w-m)>.15)res.push([m,Math.round(f),r&&+r.w.toFixed(2)])}
      out[ty.id]=res.length?JSON.stringify(res):'ok'}return out}"""))
    # partidas completas co son perfecto
    pg.evaluate("()=>{const T=window.__toca;T.PD.start=async()=>true;T.PD.on=true}")
    for k,g in(('oca','g2'),('aco','g2'),('voz','g3'),('uku','g2'),('voz','f4')):
        pg.evaluate("([k,g])=>{const T=window.__toca;document.querySelector('#modal').classList.remove('on');T.S.inst=k;T.S.types={};T.S.level=1;T.render();document.querySelector('#home').classList.add('hidden');const G=()=>T.GAMES[g];T.PD.read=()=>{const o=G(),n=o.n||o.cur||o.target||(o.seq&&o.seq[o.i])||o.note;const m=n&&(n.midi||(n.n&&n.n.midi));return m&&Math.floor(performance.now()/700)%3?{c:m-0,w:m,rms:.1}:null};return T.startGame(g)}",[k,g]);
        x=pg.query_selector('#gCtrl .big');x and x.click();time.sleep(9)
        print(k,g,pg.inner_text('#gPts'),'|',pg.inner_text('#gStat')[:60])
    b.close()
finally: srv.kill()
