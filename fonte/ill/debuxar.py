import math,subprocess,sys
O='#120a18'
def wrap(name,w,h,defs,body):
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<!-- ESTILO Gymstrument: contorno {O} groso, volume con 3-4 paradas, luz arriba-esquerda, reborde maxenta #ff2e88 (esq.) e ciano #22e4ff (der.) -->
<defs>
<filter id="rim" x="-8%" y="-8%" width="116%" height="116%"><feMorphology in="SourceAlpha" operator="dilate" radius="2.2" result="d"/><feOffset in="d" dx="-3" dy="1" result="l"/><feFlood flood-color="#ff2e88"/><feComposite in2="l" operator="in" result="lm"/><feOffset in="d" dx="3" dy="-1" result="r"/><feFlood flood-color="#22e4ff"/><feComposite in2="r" operator="in" result="rm"/><feFlood flood-color="{O}"/><feComposite in2="d" operator="in" result="k"/><feMerge><feMergeNode in="lm"/><feMergeNode in="rm"/><feMergeNode in="k"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0a8"/><stop offset=".3" stop-color="#ffc62e"/><stop offset=".7" stop-color="#e08d12"/><stop offset="1" stop-color="#8a4708"/></linearGradient>
<linearGradient id="goldh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff0a8"/><stop offset=".3" stop-color="#ffc62e"/><stop offset=".7" stop-color="#e08d12"/><stop offset="1" stop-color="#8a4708"/></linearGradient>
<linearGradient id="silver" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d93ab"/><stop offset=".25" stop-color="#ffffff"/><stop offset=".55" stop-color="#b9bfd3"/><stop offset="1" stop-color="#565b78"/></linearGradient>
<linearGradient id="black" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a4660"/><stop offset=".3" stop-color="#2a2738"/><stop offset="1" stop-color="#15121f"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffc56b"/><stop offset=".45" stop-color="#e88a2a"/><stop offset="1" stop-color="#9a4412"/></linearGradient>
<linearGradient id="dark" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a4a2c"/><stop offset=".4" stop-color="#4c2a18"/><stop offset="1" stop-color="#2a140b"/></linearGradient>
<linearGradient id="ivory" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf2"/><stop offset=".8" stop-color="#ece3cd"/><stop offset="1" stop-color="#bdb096"/></linearGradient>
{defs}</defs>
<g filter="url(#rim)" stroke="{O}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
{body}
</g></svg>'''
    open(f'svg/{name}.svg','w').write(s)

# ---------- VOZ: micro de escenario ----------
mesh=''.join(f'<path d="M{60+i*13} 20 L{-20+i*13} 200" />' for i in range(0,18))+''.join(f'<path d="M{-40+i*13} 20 L{40+i*13} 200"/>' for i in range(0,18))
body=f'''<g transform="rotate(32 170 180)">
<path d="M143 158 L149 318 Q170 330 191 318 L197 158 Z" fill="url(#black)"/>
<path d="M153 170 L157 312" stroke="#8b86a8" stroke-width="5" opacity=".75"/>
<rect x="158" y="196" width="24" height="42" rx="9" fill="#2a2738"/><rect x="163" y="202" width="14" height="17" rx="5" fill="#ff2e88" stroke-width="2.5"/>
<path d="M155 322 L157 342 Q170 348 183 342 L185 322 Z" fill="url(#silver)"/>
<path d="M136 142 L204 142 L197 164 L143 164 Z" fill="url(#silver)"/>
<circle cx="170" cy="82" r="62" fill="url(#ball)"/>
<g clip-path="url(#cb)"><g fill="none" stroke="#3c4058" stroke-width="2.6" transform="translate(98 0)">{mesh}</g>
<circle cx="170" cy="82" r="62" fill="url(#shade)" stroke="none"/><ellipse cx="146" cy="52" rx="24" ry="14" fill="#fff" opacity=".75" stroke="none" transform="rotate(-35 146 52)"/></g>
<circle cx="170" cy="82" r="62" fill="none"/>
<path d="M107 74 Q170 100 233 74 L233 92 Q170 119 107 92 Z" fill="url(#silver)"/></g>'''
wrap('voz',340,360,'''<radialGradient id="ball" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#b9bfd3"/><stop offset="1" stop-color="#5a5f7c"/></radialGradient><radialGradient id="shade" cx=".35" cy=".3" r=".8"><stop offset=".5" stop-color="#120a18" stop-opacity="0"/><stop offset="1" stop-color="#120a18" stop-opacity=".6"/></radialGradient><clipPath id="cb"><circle cx="170" cy="82" r="62"/></clipPath>''',body)

# ---------- PIANO de cola (vista frontal 3/4) ----------
keys='';n=15;x0,x1=52,336
for i in range(n):
    a=x0+(x1-x0)*i/n;keys+=f'<rect x="{a:.1f}" y="214" width="{(x1-x0)/n:.1f}" height="38" fill="url(#ivory)" stroke-width="2"/>'
for i in range(n-1):
    if i%7 in (2,6):continue
    a=x0+(x1-x0)*(i+1)/n;keys+=f'<rect x="{a-5:.1f}" y="212" width="10" height="23" rx="2" fill="#1c1826" stroke-width="2"/>'
body=f'''<path d="M70 262 L80 340 L94 340 L98 262 Z" fill="url(#black)"/><path d="M290 262 L294 340 L308 340 L318 262 Z" fill="url(#black)"/>
<path d="M176 262 L182 330 L206 330 L212 262 Z" fill="url(#black)"/><path d="M170 330 H218 V340 H170 Z" fill="url(#gold)" stroke-width="3"/>
<circle cx="87" cy="345" r="7" fill="url(#gold)" stroke-width="3"/><circle cx="301" cy="345" r="7" fill="url(#gold)" stroke-width="3"/>
<path d="M58 176 C40 120 60 40 130 22 C190 8 220 60 268 66 C322 72 344 110 338 176 Z" fill="url(#lid)"/>
<path d="M84 160 C74 118 88 62 134 46 C184 32 214 82 262 88 C300 92 316 122 314 160" fill="none" stroke="#ff7ab4" stroke-width="4" opacity=".55"/>
<path d="M150 176 L262 84" stroke="url(#gold)" stroke-width="7"/>
<path d="M44 172 H346 V212 H44 Z" fill="url(#soundb)"/>
<g stroke="#fff0a8" stroke-width="1.6" opacity=".8">{''.join(f'<path d="M{70+i*16} 178 V206"/>' for i in range(17))}</g>
<path d="M36 206 H352 V262 Q352 272 342 272 H46 Q36 272 36 262 Z" fill="url(#black)"/>
{keys}<path d="M40 256 H348" stroke="#6b6688" stroke-width="3"/>
<path d="M124 132 L262 132 L270 186 L116 186 Z" fill="#2a2738"/><path d="M134 138 H190 V178 H130 Z M198 138 H254 L258 178 H198 Z" fill="#fffdf2" stroke-width="2.5"/>
<g stroke="#5a5476" stroke-width="2">{''.join(f'<path d="M{a} {y} H{b}"/>' for y in (147,155,163,171) for a,b in((139,184),(204,250)))}</g>'''
wrap('pno',388,360,'''<linearGradient id="lid" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b5678"/><stop offset=".35" stop-color="#2a2738"/><stop offset="1" stop-color="#120f1c"/></linearGradient><linearGradient id="soundb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c46a16"/><stop offset="1" stop-color="#ffb13b"/></linearGradient>''',body)

# ---------- LAMINAS ----------
cols=['#ff3b5c','#ff8a00','#ffd23f','#3dff8a','#22e4ff','#4f8bff','#a35bff','#ff2e88']
bars='';sh=''
for i,c in enumerate(cols):
    x=40+i*39;t=88+i*7;b=286-i*7
    bars+=f'<rect x="{x}" y="{t}" width="32" height="{b-t}" rx="8" fill="{c}"/><rect x="{x+20}" y="{t+3}" width="10" height="{b-t-6}" rx="5" fill="#120a18" opacity=".28" stroke="none"/><rect x="{x+6}" y="{t+8}" width="6" height="{b-t-16}" rx="3" fill="#fff" opacity=".65" stroke="none"/><circle cx="{x+16}" cy="{t+18}" r="4.5" fill="url(#silver)" stroke-width="2"/><circle cx="{x+16}" cy="{b-18}" r="4.5" fill="url(#silver)" stroke-width="2"/>'
def mal(x1,y1,x2,y2,c):return f'<path d="M{x1} {y1} L{x2} {y2}" stroke-width="13"/><path d="M{x1} {y1} L{x2} {y2}" stroke="#f3c98b" stroke-width="6.5"/><circle cx="{x2}" cy="{y2}" r="17" fill="{c}"/><ellipse cx="{x2-6}" cy="{y2-6}" rx="5" ry="4" fill="#fff" opacity=".8" stroke="none"/>'
body=f'''<path d="M20 116 L372 160 L372 180 L20 138 Z" fill="url(#wood)"/><path d="M20 238 L372 196 L372 216 L20 260 Z" fill="url(#wood)"/>{bars}{mal(330,340,196,206,'#ff2e88')}{mal(70,344,250,236,'#22e4ff')}'''
wrap('lam',392,350,'',body)

# ---------- OCARINA ----------
hol=lambda x,y,r:f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.86}" fill="#1a0d10" stroke-width="3.5"/><path d="M{x-r*.7} {y+r*.55} Q{x} {y+r*1.25} {x+r*.7} {y+r*.55}" fill="none" stroke="#ffd9a0" stroke-width="2.4" opacity=".85"/>'
body=f'''<g transform="rotate(-8 190 150)">
<path d="M196 96 L206 24 Q210 12 224 14 L262 20 Q274 23 271 35 L254 104 Z" fill="url(#oc)"/><path d="M214 24 L262 31" stroke="#1a0d10" stroke-width="7"/>
<path d="M18 176 C14 128 70 92 150 90 C240 82 330 86 366 118 C388 140 372 184 330 206 C270 238 160 250 90 236 C44 226 20 204 18 176 Z" fill="url(#oc)"/>
<path d="M40 150 C70 112 130 104 190 104" fill="none" stroke="#fff" stroke-width="9" opacity=".6"/>
<path d="M60 218 C140 250 270 236 346 186" fill="none" stroke="#4a1206" stroke-width="12" opacity=".35"/>
<path d="M214 126 h26 v14 h-26 Z" fill="#1a0d10" stroke-width="3"/>
{hol(62,168,11)}{hol(94,150,13)}{hol(128,142,13.5)}{hol(163,144,13)}{hol(140,172,6.5)}
{hol(252,168,13)}{hol(284,158,13.5)}{hol(314,148,13)}{hol(342,142,10.5)}{hol(270,188,6.5)}
<path d="M176 196 q14 -14 28 0 t28 0" fill="none" stroke="#ffe08a" stroke-width="5"/></g>'''
wrap('oca',392,290,'''<linearGradient id="oc" x1=".1" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#ffb27a"/><stop offset=".35" stop-color="#ea5a2a"/><stop offset=".75" stop-color="#b52c12"/><stop offset="1" stop-color="#6a1408"/></linearGradient>''',body)

# ---------- ACORDEON ----------
bel=''
N=9
for i in range(N):
    a=150+i*13.2;bel+=f'<path d="M{a} {46+abs(i-4)*-1.6+6} L{a+6.6} {36+abs(i-4)*-1.6+6} L{a+13.2} {46+abs(i-4)*-1.6+6} L{a+13.2} {300+abs(i-4)*1.6} L{a+6.6} {310+abs(i-4)*1.6} L{a} {300+abs(i-4)*1.6} Z" fill="{"#c4143c" if i%2 else "#ff3b5c"}" stroke-width="3"/><path d="M{a+3} 60 V290" stroke="#fff" stroke-width="2" opacity=".35"/>'
pk=''
for i in range(12):
    y=62+i*19.4;pk+=f'<rect x="308" y="{y:.1f}" width="58" height="19.4" fill="url(#ivh)" stroke-width="2.4"/>'
for i in range(11):
    if i%7 in(2,6):continue
    pk+=f'<rect x="306" y="{62+(i+1)*19.4-5.5:.1f}" width="35" height="11" rx="2.5" fill="#1c1826" stroke-width="2"/>'
bt=''.join(f'<circle cx="{40+c*17+ (r%2)*0}" cy="{92+r*21+c*6}" r="6" fill="#fff" stroke-width="2.4"/>' for c in range(4) for r in range(8))
body=f'''<path d="M58 40 C10 80 0 260 52 316" fill="none" stroke-width="17"/><path d="M58 40 C10 80 0 260 52 316" fill="none" stroke="#5b3320" stroke-width="9"/>
{bel}
<path d="M44 40 Q28 40 28 58 V300 Q28 320 46 320 H150 V34 Z" fill="url(#red)"/><path d="M40 60 V296" stroke="#fff" stroke-width="5" opacity=".55"/>
{bt}
<path d="M116 60 L138 56 V300 L116 296 Z" fill="url(#gold)" stroke-width="3"/>
<path d="M268 34 H304 Q314 34 314 44 V310 Q314 320 304 320 H268 Z" fill="url(#red)"/>
<path d="M276 52 h22 v250 h-22 Z" fill="url(#gold)" stroke-width="3"/><g stroke="{O}" stroke-width="3">{''.join(f'<path d="M280 {66+i*20} L294 {74+i*20}"/>' for i in range(12))}</g>
<path d="M304 54 H372 V304 H304 Z" fill="#2a2738"/>{pk}'''
wrap('aco',392,350,'''<linearGradient id="red" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff7a8e"/><stop offset=".3" stop-color="#e01c46"/><stop offset="1" stop-color="#74081f"/></linearGradient><linearGradient id="ivh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9ceb4"/><stop offset=".3" stop-color="#fffdf2"/><stop offset="1" stop-color="#e2d8c0"/></linearGradient>''',body)

# ---------- GAITA ----------
def tube(x1,y1,x2,y2,w,fill='url(#dark)',rings=()):
    L=math.hypot(x2-x1,y2-y1);A=math.degrees(math.atan2(y2-y1,x2-x1))-90
    r=''.join(f'<rect x="{-w/2-4}" y="{p*L-6}" width="{w+8}" height="12" rx="4" fill="url(#goldh)" stroke-width="3"/>' for p in rings)
    return f'<g transform="translate({x1} {y1}) rotate({A:.1f})"><rect x="{-w/2}" y="0" width="{w}" height="{L:.1f}" rx="{w*.25}" fill="{fill}"/><rect x="{-w/2+w*.18}" y="8" width="{w*.14}" height="{L-16:.1f}" rx="2" fill="#ffd2a0" opacity=".55" stroke="none"/>{r}</g>'
def drape(x1,y1,x2,y2,n,cols):
    r=''
    for i in range(n):
        u=i/(n-1);x=x1+(x2-x1)*u;y=y1+(y2-y1)*u+10*math.sin(u*math.pi);c=cols[i%len(cols)];d=f'M{x:.0f} {y:.0f} q-5 24 3 46'
        r+=f'<path d="{d}" fill="none" stroke-width="13"/><path d="{d}" fill="none" stroke="{c}" stroke-width="8"/>'
    return r+f'<path d="M{x1} {y1} Q{(x1+x2)/2} {(y1+y2)/2+22} {x2} {y2}" fill="none" stroke-width="13"/><path d="M{x1} {y1} Q{(x1+x2)/2} {(y1+y2)/2+22} {x2} {y2}" fill="none" stroke="#ffd23f" stroke-width="7"/>'
body=f'''{tube(236,214,250,16,24,rings=(.05,.33,.62,.95))}
<path d="M236 8 h28 l-4 16 h-20 Z" fill="url(#goldh)" stroke-width="3"/>
{tube(150,196,112,72,18,rings=(.08,.88))}
{tube(286,232,346,110,15,rings=(.1,.9))}
<path d="M70 252 C84 214 120 184 170 182 C214 178 262 184 296 214 C334 248 328 312 284 334 C232 360 176 326 140 304 C116 290 92 292 78 280 C68 272 66 262 70 252 Z" fill="url(#bag)"/>
<path d="M98 238 C116 208 146 200 186 200" fill="none" stroke="#fff" stroke-width="8" opacity=".5"/>
<path d="M168 318 C220 346 288 332 304 280" fill="none" stroke="#1d0830" stroke-width="12" opacity=".35"/>
<path d="M150 236 C190 250 230 250 292 236" fill="none" stroke="#ffd23f" stroke-width="5"/><path d="M146 254 C190 270 236 270 302 254" fill="none" stroke="#ff2e88" stroke-width="5"/>
{drape(150,120,240,120,8,['#ff2e88','#ffd23f','#22e4ff'])}
{tube(80,262,46,396,20,rings=(.07,.8))}
<path d="M34 388 h26 l5 20 q-18 9 -37 0 Z" fill="url(#dark)"/>
{''.join(f'<ellipse cx="{75-i*4.1:.1f}" cy="{288+i*16}" rx="4" ry="4" fill="#0c0508" stroke-width="2"/>' for i in range(5))}'''
wrap('gai',364,420,'''<linearGradient id="bag" x1="0" y1="0" x2=".8" y2="1"><stop offset="0" stop-color="#8f5bff"/><stop offset=".45" stop-color="#5a23b8"/><stop offset="1" stop-color="#2b0a63"/></linearGradient>''',body)

# ---------- UKELELE ----------
fre=''.join(f'<path d="M83 {72+i*17-i*i*.35:.1f} H117" stroke="#ffe08a" stroke-width="2.6"/>' for i in range(8))
body=f'''<path d="M80 54 L76 12 Q100 2 124 12 L120 54 Z" fill="url(#dark)"/>
{''.join(f'<path d="M{a} {y} h{d*15}" stroke-width="9"/><ellipse cx="{a+d*19}" cy="{y}" rx="7" ry="6" fill="#fff" stroke-width="3"/><circle cx="{a-d*10}" cy="{y}" r="4" fill="url(#silver)" stroke-width="2"/>' for a,d in((78,-1),(122,1)) for y in(20,40))}
<path d="M100 146 C66 144 42 164 44 190 C46 208 56 212 52 224 C32 236 20 258 24 284 C30 324 64 340 100 340 C136 340 170 324 176 284 C180 258 168 236 148 224 C144 212 154 208 156 190 C158 164 134 144 100 146 Z" fill="url(#uk)"/>
<path d="M58 184 C62 164 76 158 88 158 M40 272 C42 254 50 244 60 238" fill="none" stroke="#fff" stroke-width="7" opacity=".6"/>
<path d="M70 326 C110 340 162 326 166 280" fill="none" stroke="#063b48" stroke-width="10" opacity=".4"/>
<circle cx="100" cy="212" r="23" fill="#ffd23f"/><circle cx="100" cy="212" r="17" fill="#160b10"/>
<path d="M84 54 H116 V192 H84 Z" fill="url(#dark)"/>{fre}
<rect x="70" y="276" width="60" height="16" rx="5" fill="url(#dark)"/>
<g stroke="#fff" stroke-width="1.8">{''.join(f'<path d="M{89+i*7.3:.1f} 20 V282"/>' for i in range(4))}</g>'''
wrap('uku',200,360,'''<linearGradient id="uk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7dfff2"/><stop offset=".4" stop-color="#15b8c4"/><stop offset="1" stop-color="#08566b"/></linearGradient>''',body)

# ---------- BAIXO ELECTRICO ----------
body=f'''<path d="M84 60 C78 40 72 26 84 14 C96 4 118 6 122 18 C126 32 114 40 116 60 Z" fill="url(#wood)"/>
{''.join(f'<path d="M{82-(i==1)*2} {22+i*11} h-14" stroke-width="7"/><ellipse cx="64" cy="{22+i*11}" rx="8" ry="5" fill="url(#silver)" stroke-width="2.6"/>' for i in range(4))}
<path d="M80 196 C62 196 60 176 50 164 C38 152 22 160 22 180 C22 206 38 214 36 238 C34 262 18 270 18 300 C18 334 54 346 98 344 C146 346 182 332 180 298 C178 270 160 262 160 240 C160 222 174 214 174 196 C174 180 158 178 150 190 C142 202 134 206 122 204 L118 214 H84 Z" fill="url(#bx)"/>
<path d="M34 184 C36 172 44 172 48 180 M32 300 C32 280 46 270 48 250" fill="none" stroke="#fff" stroke-width="7" opacity=".6"/>
<path d="M64 334 C120 344 170 330 168 292" fill="none" stroke="#3a0418" stroke-width="10" opacity=".4"/>
<path d="M70 222 C60 250 66 290 84 304 C106 312 134 300 136 262 C138 240 130 224 118 218 Z" fill="#fffdf2" stroke-width="3"/>
<path d="M86 58 H114 L118 222 H82 Z" fill="url(#dark)"/>{''.join(f'<path d="M85 {74+i*17-i*i*.4:.1f} H115" stroke="#cfd4e6" stroke-width="2.4"/>' for i in range(10))}
<rect x="76" y="236" width="48" height="14" rx="4" fill="#1c1826"/><rect x="76" y="264" width="48" height="14" rx="4" fill="#1c1826"/><rect x="78" y="298" width="44" height="18" rx="3" fill="url(#silver)"/>
<circle cx="146" cy="290" r="7" fill="url(#silver)" stroke-width="2.6"/><circle cx="140" cy="312" r="7" fill="url(#silver)" stroke-width="2.6"/>
<g stroke="#f4f6ff" stroke-width="2.2">{''.join(f'<path d="M{89+i*7:.1f} 40 L{87.5+i*8:.1f} 306"/>' for i in range(4))}</g>'''
wrap('bxe',200,360,'''<linearGradient id="bx" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff9cc6"/><stop offset=".35" stop-color="#ff2e88"/><stop offset="1" stop-color="#8a0c42"/></linearGradient>''',body)
