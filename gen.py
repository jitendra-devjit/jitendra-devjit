import html
E=html.escape
BG='#0d1117';LINE='#30363d';FG='#e6edf3';MUTED='#9da7b3';A='#3fb950'
S="font-family='-apple-system,Segoe UI,Helvetica,Arial,sans-serif'"
M="font-family='ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'"
CSS="@keyframes d{to{stroke-dashoffset:-24}}.f{stroke-dasharray:6 6;animation:d 1s linear infinite}@keyframes b{50%{opacity:0}}.c{animation:b 1s steps(1) infinite}"
def t(x,y,s,size,fill=FG,font=S,extra=''):
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' {font} {extra}>{E(s)}</text>"
def save(name,h,body):
    open(f'assets/{name}.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='900' height='{h}' viewBox='0 0 900 {h}'><style>{CSS}</style><rect x='1' y='1' width='898' height='{h-2}' rx='10' fill='{BG}' stroke='{LINE}' stroke-width='1.5'/>{body}</svg>")

# header
b=t(40,78,'Jitendra Devatwal',46,extra="font-weight='700'")
b+=t(40,118,'Full Stack Developer (MERN) · React Native',22,A,M)
b+=t(40,158,'I build web products end to end: UI, API, database, deploy.',21,MUTED)
b+=t(40,196,'$ currently: rent management system for real shops',17,MUTED,M)+f"<rect class='c' x='560' y='181' width='10' height='18' fill='{A}'/>"
save('header',224,b)

def node(x,y,label,w=150,hi=False):
    return f"<rect x='{x}' y='{y}' width='{w}' height='40' rx='6' fill='#161b22' stroke='{A if hi else LINE}' stroke-width='1.5'/>"+t(x+w/2,y+26,label,16,FG,M,"text-anchor='middle'")
def wire(d): return f"<path class='f' d='{d}' fill='none' stroke='{A}' stroke-width='1.8'/>"

def project(name,title,status,lines,stack,n):
    b=t(32,48,title,27,extra="font-weight='700'")+t(32,76,status,15,A,M)
    for i,l in enumerate(lines): b+=t(32,112+i*28,l,18,MUTED)
    b+=t(32,184,stack,15,FG,M)
    c,a,d,x=n
    b+=wire('M625 62 H 700')+wire('M785 82 V 128')
    b+=node(470,42,c,155)+node(700,42,a,170,True)+node(700,128,d,170)
    if x: b+=wire('M547 82 V 128' if name in ('cafe','rent') else 'M785 82 V 105 H 547 V 128')+node(470,128,x,155)
    save(name,208,b)

project('adda','Adda · realtime chat','public  ·  live demo',['1:1 and group chat, read receipts,','voice notes, audio/video calls'],'React 19 · Socket.IO · WebRTC',('React client','Express + WS','MongoDB','WebRTC P2P'))
project('rent','Shop Rent Manager','private',['Rent, electricity and ledger,','WhatsApp statements, meter photos'],'React · Express · MongoDB',('React + Vite','Express API','MongoDB','UPI pay page'))
project('clinic','Clinic Booking System','private  ·  demo',['Appointments, live queue display,','staff dashboard, AI chat assistant'],'React · Node.js · MongoDB · Gemini',('React client','Express API','MongoDB','Gemini LLM'))
project('cafe','Config-driven Cafe Sites','private  ·  demo',['One JSON file produces a new site;','bookings and orders via admin panel'],'React · Tailwind · Express · MongoDB',('Static React','Forms API','MongoDB','cafe.json'))

# tools and stack
b=''
for i,(k,v) in enumerate([('frontend','React, Next.js, Tailwind CSS, Vite'),('backend','Node.js, Express, Socket.IO, REST'),('data','MongoDB, Mongoose'),('mobile','React Native, Expo'),('languages','JavaScript, TypeScript, Python, C++'),('deploy','Vercel, Render, GitHub Actions')]):
    y=46+i*34
    b+=t(32,y,k,17,A,M)+t(200,y,v,18,FG,M)
save('stack',244,b)

img=lambda n,a:f'<img src="assets/{n}.svg" width="100%" alt="{a}" />'
md='\n\n'.join([
 img('header','Jitendra Devatwal, Full Stack Developer (MERN) and React Native'),
 '### Selected work',
 '<a href="https://chat-app-frontend-gamma-rust.vercel.app">'+img('adda','Adda realtime chat, live demo')+'</a>',
 '<sub>Source: <a href="https://github.com/jitendra-devjit/chatApp_frontend">frontend</a> · <a href="https://github.com/jitendra-devjit/chatApp_backend">backend</a></sub>',
 img('rent','Shop Rent Manager architecture'),img('clinic','Clinic booking system architecture'),img('cafe','Config-driven cafe websites architecture'),
 '**Also:** [needykit](https://github.com/jitendra-devjit/needykit), a searchable dashboard of developer tools · [reel-maker](https://github.com/jitendra-devjit/reel-maker), a Python app for short videos',
 '### Stack',img('stack','Tech stack')])+'\n'
open('README.md','w').write(md)
