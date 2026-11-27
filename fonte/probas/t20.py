from playwright.sync_api import sync_playwright
import time,subprocess,base64,json
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
b64=base64.b64encode(open('/tmp/a4.mp3','rb').read()).decode()
names=['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B']
keys=[]
for m in range(21,109): keys.append(f'"{names[m%12]}{m//12-1}": "data:audio/mp3;base64,{b64}"')
fake='if (typeof(MIDI) === "undefined") var MIDI = {};\nif (typeof(MIDI.Soundfont) === "undefined") MIDI.Soundfont = {};\nMIDI.Soundfont.trumpet = {\n'+',\n'.join(keys)+'\n}'
reqs=[];errs=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    pg=br.new_page(viewport={'width':400,'height':800})
    pg.on('pageerror',lambda e:errs.append(e.stack[:300]))
    def handler(route):
        reqs.append(route.request.url)
        if 'trumpet' in route.request.url or 'violin' in route.request.url: route.fulfill(status=200,body=fake.replace('trumpet','violin') if 'violin' in route.request.url else fake,headers={'content-type':'application/javascript','access-control-allow-origin':'*'})
        else: route.abort()
    pg.route('**/midi-js-soundfonts/**',handler)
    pg.add_init_script("""window.__src=0;const _c=AudioContext.prototype.createBufferSource;AudioContext.prototype.createBufferSource=function(){window.__src++;return _c.call(this)};
      window.__osc=0;const _o=AudioContext.prototype.createOscillator;AudioContext.prototype.createOscillator=function(){window.__osc++;return _o.call(this)}""")
    pg.goto('http://localhost:8765/public/index.html'); time.sleep(.4)
    pg.click('.inst[data-k="tpt"]'); time.sleep(1.5)
    st=pg.evaluate("()=>{const T=window.__toca;return [T.SMP.st,T.SMP.name,Object.keys(T.SMP.raw||{}).length,Object.keys(T.SMP.buf).length,document.querySelector('#sndMsg').textContent]}")
    print('trumpet',st)
    pg.evaluate("()=>{const T=window.__toca;window.__src=0;window.__osc=0;T.tone(60,.5)}"); time.sleep(.2)
    print('sample sources',pg.evaluate("()=>[window.__src,window.__osc]"))
    pg.evaluate("()=>{const T=window.__toca;window.__src=0;window.__osc=0;T.tone(30,.5)}"); time.sleep(.3)
    print('undecoded note -> synth first',pg.evaluate("()=>[window.__src,window.__osc]"))
    pg.click('#sndTry'); time.sleep(.2)
    # synth toggle
    pg.click('[data-snd="synth"]'); time.sleep(.2)
    pg.evaluate("()=>{window.__src=0;window.__osc=0;window.__toca.tone(60,.5)}"); time.sleep(.1)
    print('synth mode',pg.evaluate("()=>[window.__src,window.__osc]"))
    pg.click('[data-snd="real"]'); time.sleep(.3)
    # instrument without route -> error -> synth
    pg.evaluate("()=>{const T=window.__toca;T.S.inst='fl';T.render()}"); time.sleep(1)
    print('flute (blocked)',pg.evaluate("()=>[window.__toca.SMP.st,document.querySelector('#sndMsg').textContent]"))
    pg.evaluate("()=>{window.__src=0;window.__osc=0;window.__toca.tone(72,.5)}"); time.sleep(.1)
    print('flute fallback',pg.evaluate("()=>[window.__src,window.__osc]"))
    pg.evaluate("()=>{const T=window.__toca;T.S.inst='vln';T.render()}"); time.sleep(4)
    print('violin',pg.evaluate("()=>[window.__toca.SMP.st,window.__toca.SMP.name,Object.keys(window.__toca.SMP.buf).length]"))
    pg.screenshot(path='v_snd.png',full_page=True)
    # reading: hear melody
    pg.evaluate("()=>{const T=window.__toca;T.S.inst='tpt';T.S.level=1;T.render();T.PD.start=async()=>{T.PD.on=false;T.PD.ctx=T.PD.ctx||new AudioContext();return true}}"); time.sleep(1.5)
    pg.evaluate("()=>window.__toca.startGame('g1')"); time.sleep(.5)
    pg.evaluate("()=>{window.__src=0;window.__osc=0}")
    pg.click('#rHear'); time.sleep(4)
    print('melody sources',pg.evaluate("()=>[window.__src,window.__osc]"))
    pg.screenshot(path='v_read.png')
    br.close()
srv.kill()
print('requests',[r.split('/')[-1] for r in reqs]);print('ERR',errs)
