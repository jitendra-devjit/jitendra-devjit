import html, os
E=html.escape
BG='#0d1117';LINE='#30363d';FG='#e6edf3';MUTED='#9da7b3';A='#3fb950'
S="font-family='-apple-system,Segoe UI,Helvetica,Arial,sans-serif'"
M="font-family='ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'"
CSS="@keyframes d{to{stroke-dashoffset:-24}}.f{stroke-dasharray:6 6;animation:d 1s linear infinite}@keyframes b{50%{opacity:0}}.c{animation:b 1s steps(1) infinite}"
def t(x,y,s,size,fill=FG,font=S,extra=''):
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' {font} {extra}>{E(s)}</text>"
def save(name,h,body):
    open(f'assets/{name}-r2.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='900' height='{h}' viewBox='0 0 900 {h}'><style>{CSS}</style><rect x='1' y='1' width='898' height='{h-2}' rx='10' fill='{BG}' stroke='{LINE}' stroke-width='1.5'/>{body}</svg>")

# header
b=t(40,78,'Jitendra Devatwal',46,extra="font-weight='700'")
b+=t(40,118,'Full Stack Developer (MERN) · React Native · AI Integration',22,A,M)
b+=t(40,158,'Web and mobile products end to end: UI, API, database, deploy.',21,MUTED)
b+=f"<text x='40' y='196' font-size='17' fill='{MUTED}' {M}>$ currently: rent management system for real shops <tspan class='c' fill='{A}'>&#9608;</tspan></text>"
save('header',224,b)

def node(x,y,label,w=150,hi=False):
    return f"<rect x='{x}' y='{y}' width='{w}' height='40' rx='6' fill='#161b22' stroke='{A if hi else LINE}' stroke-width='1.5'/>"+t(x+w/2,y+26,label,16,FG,M,"text-anchor='middle'")
def wire(d): return f"<path class='f' d='{d}' fill='none' stroke='{A}' stroke-width='1.8'/>"

def project(name,title,status,lines,stack,n):
    b=t(32,48,title,27,extra="font-weight='700'")+t(32,76,status,15,A,M)
    for i,l in enumerate(lines): b+=t(32,110+i*27,l,17,MUTED)
    b+=t(32,206,stack,14,FG,M)
    c,a,d,x=n
    b+=wire('M625 74 H 700')+wire('M785 94 V 140')
    b+=node(470,54,c,155)+node(700,54,a,170,True)+node(700,140,d,170)
    if x: b+=wire('M547 94 V 140' if name in ('cafe','rent') else 'M785 94 V 117 H 547 V 140')+node(470,140,x,155)
    save(name,230,b)

project('clinic','Clinic Booking + AI Assistant','private repo  ·  live demo',['AI books and cancels visits via LLM tool calling;','RAG for health FAQs, Hindi/English voice input,','live patient queue, role-based admin dashboard'],'React · Express · MongoDB · Gemini · Groq',('React client','Express API','MongoDB','Gemini / Groq'))
project('konnect','Konnect · realtime chat','public  ·  live demo',['1:1 and group chat, receipts, reactions, search;','voice/video calls with screen sharing (WebRTC);','JWT auth, rate limiting, direct media uploads'],'React · Socket.IO · WebRTC · Cloudinary',('React client','Express + WS','MongoDB','WebRTC P2P'))
project('rent','Shop Rent Manager','private  ·  in real use for two shops',['Monthly bills generated from meter readings,','separate owner and tenant portals,','PDF/Excel/JSON backups, automated tests'],'React · Node.js · Express · MongoDB · JWT',('React + Vite','Express API','MongoDB','Tenant portal'))
project('cafe','Config-driven Cafe Sites','private  ·  demo',['One JSON file produces a new site;','bookings and cake orders are handled','through an admin panel'],'React · Tailwind · Express · MongoDB',('Static React','Forms API','MongoDB','cafe.json'))

# experience
b=t(32,46,'Full Stack Developer Intern',23,extra="font-weight='700'")
b+=t(868,46,'Apr 2026 – Jul 2026',15,MUTED,M,"text-anchor='end'")
b+=t(32,76,'Atulit Baldhama Digital Solutions Pvt. Ltd. · Jaipur',17,A,M)
for i,l in enumerate(['Built Airvow, a 7-module React Native app, live on Google Play','Node.js + Express REST APIs between the app and SQL Server','Offline-first storage with SQLite, synced with the backend']):
    b+=t(32,112+i*28,'- '+l,18,MUTED)
save('experience',196,b)

# tools and stack
b=''
for i,(k,v) in enumerate([('frontend','React, Tailwind CSS, Vite, React Router, Framer Motion'),('backend','Node.js, Express, REST APIs, Socket.IO, WebRTC'),('ai','Gemini, Groq, tool calling, RAG, vector search'),('security','JWT, RBAC, Bcrypt, Google Sign-In, rate limiting'),('data','MongoDB, MySQL, SQL Server, SQLite'),('mobile','React Native, Expo'),('languages','JavaScript, TypeScript, C++, SQL'),('deploy','Vercel, Render, GitHub Actions')]):
    y=46+i*34
    b+=t(32,y,k,17,A,M)+t(200,y,v,18,FG,M)
save('stack',312,b)

img=lambda n,a:f'<img src="assets/{n}-r2.svg" width="100%" alt="{a}" />'
link=lambda u,x:f'<a href="{u}">{x}</a>'
demo='https://clinic-demo-dusky-zeta.vercel.app'
chat='https://chat-app-frontend-gamma-rust.vercel.app'
gh='https://github.com/jitendra-devjit/'
md='\n\n'.join([
 img('header','Jitendra Devatwal, Full Stack Developer (MERN), React Native and AI integration'),
 '[LinkedIn](https://linkedin.com/in/jitendra-devatwal) · [Email](mailto:jitendradevatwal144@gmail.com) · [Clinic demo]('+demo+') · [Konnect demo]('+chat+')',
 '### Experience',img('experience','Full Stack Developer Intern at Atulit Baldhama Digital Solutions, built Airvow'),
 '### Selected work',
 link(demo,img('clinic','Clinic booking platform with AI assistant')),
 link(chat,img('konnect','Konnect realtime chat')),
 '<sub>Source: '+link(gh+'chatApp_frontend','frontend')+' · '+link(gh+'chatApp_backend','backend')+'</sub>',
 img('rent','Shop Rent Manager'),img('cafe','Config-driven cafe websites'),
 '**Also:** [needykit]('+gh+'needykit), a searchable dashboard of developer tools · [reel-maker]('+gh+'reel-maker), a Python app for short videos',
 '### Stack',img('stack','Tech stack'),
 '### Education','B.Tech, Computer Science (Full Stack Web Development) · JECRC University, Jaipur · 2022 – 2026 · CGPA 8.0/10'])+'\n'
open('README.md','w').write(md)
