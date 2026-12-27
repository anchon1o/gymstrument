# 1.9: todos os instrumentos x todos os xogos, cobertura de dixitación, MIDI, baixos por clase de nota, rexistro e desprazamento
from playwright.sync_api import sync_playwright
import time,subprocess,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..');O='/tmp/s26/';os.makedirs(O,exist_ok=True)
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
errs=[]
try:
 with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport={'width':375,'height':560},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(e.stack[:300]))
    pg.route('**/midi-js-soundfonts/**',lambda r:r.abort());pg.route('**/fonts.g*/**',lambda r:r.abort())
    pg.add_init_script("""window.fetch=(f=>async(u,o)=>String(u).includes('supabase')?new Response('[]'):f(u,o))(window.fetch);
     window.__in={name:'Fake 49',state:'connected'};navigator.requestMIDIAccess=async()=>({inputs:new Map([['a',window.__in]])});""")
    pg.goto('http://localhost:8765/public/index.html');time.sleep(.5)
    H=lambda:pg.evaluate("()=>document.documentElement.scrollHeight")
    print('home height',H());pg.screenshot(path=O+'home.png')
    pg.evaluate("()=>{const T=window.__toca;T.PD.start=async()=>{T.PD.on=true;T.PD.ctx=T.PD.ctx||new AudioContext();return true};T.PD.on=true;T.PD.ctx=new AudioContext();T.PD.mute=()=>{};window.__rd=T.PD.read;T.PD.read=()=>null}")
    ks=pg.evaluate("()=>[...document.querySelectorAll('.inst')].map(b=>b.dataset.k)");print(len(ks),ks)
    res={}
    for k in ks:
        pg.evaluate("()=>{document.querySelector('#setup [data-go]').click()}");pg.click(f'.inst[data-k="{k}"]')
        r=pg.evaluate("""k=>{const T=window.__toca,o={};for(const ty of T.INSTR[k].types){T.S.types={[k]:ty.id};let miss=[],n=0;for(let l=0;l<4;l++){T.S.level=l;T.setClef();const P=T.freePool();if(P.length<2)miss.push('L'+l+'pool'+P.length);if(T.gamesOf().includes('g4'))for(const q of P){n++;if(!T.fingOf(q))miss.push(q.midi)}}o[ty.id]=miss.length?miss.join(','):'ok'}T.S.types={};T.S.level=1;T.render();return o}""",k)
        gs=pg.evaluate("()=>window.__toca.gamesOf()");res[k]=(H(),gs,{a:c for a,c in r.items() if c!='ok'})
        for g in gs:
            for l in (0,3):
                pg.evaluate("([g,l])=>{const T=window.__toca;T.S.level=l;T.render();return T.startGame(g)}",[g,l]);time.sleep(.06)
                pg.evaluate("()=>document.querySelector('#gBack').click()")
        pg.evaluate("()=>{const T=window.__toca;T.S.level=1;T.render()}")
        if k in('voz','aco','tpt','sax'):pg.screenshot(path=O+f'set_{k}.png')
    for k,v in res.items():print(k,v)
    def go(k,ty,g,l,name,extra=''):
        pg.evaluate("([k,ty,g,l])=>{const T=window.__toca;T.S.inst=k;T.S.types={[k]:ty};T.S.level=l;T.S.fgHelp=0;T.S.band=false;T.render();document.querySelector('#home').classList.add('hidden');return T.startGame(g)}",[k,ty,g,l]);time.sleep(.3)
        if extra:pg.evaluate(extra);time.sleep(.3)
        pg.screenshot(path=O+name+'.png')
    go('oca','oc_ac','g4',2,'fg_oca');go('pno','pno','g4',1,'fg_pno');go('pno','pno','g4',3,'fg_pno3');go('aco','aco_b','g4',2,'fg_acob');go('aco','aco_m','g4',3,'fg_acom')
    pg.evaluate("()=>{window.__toca.S.valves=true}");go('oca','oc_ac','g2',3,'x_oca');go('aco','aco_m','g2',3,'x_acom');go('uku','uku','f6',1,'pz_uku');go('bxe','bxe','g4',2,'fg_bxe')
    # rexistro voz
    go('voz','v_s','f7',1,'rx0')
    pg.evaluate("()=>{const T=window.__toca;let i=0;const seq=[43,45,48,52,55,60,64,65];window.__t0=performance.now();T.PD.read=()=>{const n=seq[Math.min(seq.length-1,Math.floor((performance.now()-window.__t0)/650))];return{c:n+.05,w:n+.05}}}");time.sleep(5.6)
    pg.screenshot(path=O+'rx1.png');print('range',pg.evaluate("()=>[window.__toca.S.rx.voz,document.querySelector('#rxU').textContent]"))
    pg.evaluate("()=>{document.querySelector('#gBack').click()}")
    # MIDI e baixos
    pg.evaluate("()=>{const T=window.__toca;T.PD.read=window.__rd;T.S.inst='aco';T.S.types={aco:'aco_m'};T.render();T.setClef()}")
    print('midi',pg.evaluate("async()=>{const T=window.__toca;const ok=await T.MIDI.go();const o=[ok];for(const n of [36,48,59,64,47]){window.__in.onmidimessage({data:[144,n,90]});const r=T.PD.read();o.push([n,r.w]);window.__in.onmidimessage({data:[128,n,0]})}o.push(T.PD.read());return JSON.stringify(o)}"))
    pg.evaluate("()=>{const T=window.__toca;T.S.inst='pno';T.S.types={};T.S.level=1;T.render();document.querySelector('[data-tab=set]').click()}");time.sleep(.2);pg.screenshot(path=O+'tab_set.png')
    pg.click('[data-tab=notes]');pg.screenshot(path=O+'tab_notes.png')
    # desktop + revisar
    pg.set_viewport_size({'width':1100,'height':760});pg.goto('http://localhost:8765/public/index.html');time.sleep(.4);pg.screenshot(path=O+'desk.png')
    pg.set_viewport_size({'width':375,'height':667});pg.goto('http://localhost:8765/public/index.html?revisar=oca');time.sleep(.5);pg.screenshot(path=O+'rev.png')
    for lg in('es','ca','eu'):
        pg.evaluate("l=>{const T=window.__toca;T.S.lang=l;T.render()}",lg)
        miss=pg.evaluate("()=>[...document.querySelectorAll('[data-i]')].filter(e=>e.textContent===e.dataset.i).map(e=>e.dataset.i)");print(lg,'missing',miss)
    b.close()
finally:
 srv.kill()
print('ERR',errs[:6],len(errs))
