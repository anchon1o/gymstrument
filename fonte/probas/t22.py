from playwright.sync_api import sync_playwright
import time,subprocess
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    for label,args,perm in [('allowed',['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-audio-capture=/home/claude/toca/test.wav'],['microphone']),('denied',['--use-fake-device-for-media-stream'],[])]:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=args)
        ctx=b.new_context(viewport={'width':400,'height':800},permissions=perm)
        pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        if label=='denied':pg.add_init_script("navigator.mediaDevices.getUserMedia=async()=>{throw new DOMException('denied','NotAllowedError')};Object.defineProperty(navigator,'platform',{get:()=>'MacIntel'});Object.defineProperty(navigator,'maxTouchPoints',{get:()=>5})")
        pg.goto('http://localhost:8765/public/index.html');time.sleep(.4)
        pg.click('.inst[data-k="tpt"]');time.sleep(.3)
        pg.click('#micBtn');time.sleep(1.5)
        r=pg.evaluate("()=>{const P=window.__toca.PD;return [P.on,P.err,P.ctx&&P.ctx.state,P.ctx&&P.ctx.sampleRate,document.querySelector('#micMsg').innerText]}")
        vals=[pg.evaluate("()=>{const P=window.__toca.PD;return P.on?(P.read(),P.rms):null}") for _ in range(3)]
        print(label,r,'rms',vals,errs)
        b.close()
srv.kill()
