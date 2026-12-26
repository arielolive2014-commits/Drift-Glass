from PIL import Image,ImageDraw,ImageFont
import json,glob
s=open(glob.glob('/mnt/user-data/outputs/artifacts/1727194e*/index.html')[0],encoding='utf-8').read()
head='''<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Drift Glass">
<meta name="theme-color" content="#1b0b45"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png">
<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js"></script><script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-auth-compat.js"></script><script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore-compat.js"></script><script src="firebase-config.js"></script><script src="auth.js"></script>
</head>'''
assert s.count('</head>')==1
s=s.replace('</head>',head).replace('</body>',"<script>const n=document.querySelector('#name');if(!window.FB)n?.querySelector('button').click();else if(n&&!localStorage.getItem('g')){const b=document.createElement('button');b.className='g';b.style.padding='12px';b.textContent='Entrar con Google';b.onclick=gLogin;n.append(b)}if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js');addEventListener('pointerup',()=>{if(matchMedia('(pointer:coarse)').matches&&!document.fullscreenElement)document.documentElement.requestFullscreen?.().then(()=>screen.orientation?.lock?.('landscape')).catch(()=>{})},{once:true})</script></body>")
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("<p>Entrar con Google todavía no está disponible: el juego necesita antes su propio servidor.</p>","'+(!window.FB?'<p>Falta conectar Firebase para entrar con Google.</p>':gUser()?'<button class=\"g\" onclick=\"gLogout()\" style=\"padding:10px\">Cerrar sesión</button>':'<button class=\"g\" onclick=\"gLogin()\" style=\"padding:10px\">Entrar con Google</button>')+'")
rep("con tu cuenta de Claude. Tu progreso","con Google. Tu progreso")
rep("inicia sesión en Claude.';return}","entra con Google en Cuenta.';return}")
rep("Necesitas iniciar sesión en Claude.","Entra con Google en Cuenta.")
open('index.html','w',encoding='utf-8').write(s)
json.dump({"name":"Drift Glass","short_name":"Drift Glass","start_url":"./","display":"fullscreen","orientation":"landscape","background_color":"#1b0b45","theme_color":"#1b0b45","icons":[{"src":f"icon-{n}.png","sizes":f"{n}x{n}","type":"image/png"} for n in (192,512)]},open('manifest.webmanifest','w'))
open('sw.js','w').write("""const C='drift-1';
self.addEventListener('fetch',e=>{if(e.request.method!='GET')return;e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(C).then(k=>k.put(e.request,c));return r}).catch(()=>caches.match(e.request)))});
""")
I=Image.new('RGB',(512,512));d=ImageDraw.Draw(I)
for y in range(512):
    t=y/511;d.line([(0,y),(512,y)],fill=(int(27+228*t),int(11+90*t),int(69+60*t)))
d.polygon([(60,330),(70,270),(150,255),(210,185),(320,188),(380,258),(450,275),(462,330)],fill=(232,38,47))
d.polygon([(175,252),(222,205),(305,207),(345,252)],fill=(20,40,74))
for x in (140,375):
    d.ellipse([x-48,292,x+48,388],fill=(16,16,20));d.ellipse([x-22,318,x+22,362],fill=(216,218,222))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf',112)
d.text((256,100),'DRIFT',font=f,anchor='mm',fill='white',stroke_width=5,stroke_fill=(42,140,255))
for n in (180,192,512): I.resize((n,n)).save(f'icon-{n}.png')
