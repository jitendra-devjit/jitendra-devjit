import html, os, base64
E=html.escape
BG='#0d1117';LINE='#30363d';FG='#e6edf3';MUTED='#9da7b3';A='#3fb950'
S="font-family='-apple-system,Segoe UI,Helvetica,Arial,sans-serif'"
M="font-family='ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'"
CSS="@keyframes b{50%{opacity:0}}.c{animation:b 1s steps(1) infinite}"
def t(x,y,s,size,fill=FG,font=S,extra=''):
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' {font} {extra}>{E(s)}</text>"
def save(name,h,body):
    open(f'assets/{name}-r3.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='900' height='{h}' viewBox='0 0 900 {h}'><style>{CSS}</style><rect x='1' y='1' width='898' height='{h-2}' rx='10' fill='{BG}' stroke='{LINE}' stroke-width='1.5'/>{body}</svg>")

# header
b=t(40,78,'Jitendra Devatwal',46,extra="font-weight='700'")
b+=t(40,118,'Full Stack Developer (MERN) · React Native · AI Integration',22,A,M)
b+=t(40,158,'Web and mobile products end to end: UI, API, database, deploy.',21,MUTED)
b+=f"<text x='40' y='196' font-size='17' fill='{MUTED}' {M}>$ currently: rent management system for real shops <tspan class='c' fill='{A}'>&#9608;</tspan></text>"
save('header',224,b)

# projects: screenshot on the left, details on the right
def project(name,title,status,lines,stack):
    data=base64.b64encode(open(f'assets/shot-{name}.jpg','rb').read()).decode()
    b=f"<clipPath id='r'><rect x='14' y='14' width='308' height='202' rx='7'/></clipPath><image x='14' y='14' width='308' height='202' preserveAspectRatio='xMidYMid meet' clip-path='url(#r)' href='data:image/jpeg;base64,{data}'/><rect x='14' y='14' width='308' height='202' rx='7' fill='none' stroke='{LINE}'/>"
    b+=t(346,48,title,25,extra="font-weight='700'")+t(346,76,status,14,A,M)
    for i,l in enumerate(lines): b+=t(346,112+i*27,l,17,MUTED)
    b+=t(346,204,stack,13,FG,M)
    save(name,230,b)

project('clinic','Clinic Booking + AI Assistant','private repo  ·  live demo',['AI books and cancels visits with LLM tool calling','RAG for health FAQs, Hindi/English voice input','Live patient queue and role-based dashboard'],'React · Express · MongoDB · Gemini · Groq')
project('konnect','Konnect · Realtime Chat','public  ·  live demo',['1:1 and group chat, receipts, reactions, search','Voice/video calls and screen sharing (WebRTC)','JWT auth, rate limiting, direct media uploads'],'React · Express · Socket.IO · WebRTC · Cloudinary')
project('rent','Shop Rent Manager','private  ·  in real use',['Electricity bills from meter readings','Rent and electricity tracked separately','Owner and tenant portals, backups, tests'],'React · Node.js · Express · MongoDB · JWT')
project('cafe','Cafe Website + Admin Panel','private repo  ·  live demo',['New cafe site from a single JSON file','Table booking, cake orders, WhatsApp alerts','Offline retry queue and order-tracking admin'],'React · Tailwind · Express · MongoDB · JWT')
project('needykit','needykit · Developer Tools Hub','public  ·  live',['Claude Code agents collect tools from reels','Researched and added to a searchable dashboard','Friends contribute to the same list through Git'],'Python · HTML · Claude Code · FFmpeg')
project('reel','Reel Maker · AI Video App','public  ·  runs locally',['45-65 second Hinglish reels about tech tools','Researches, scripts, reviews, waits for approval','Adds voiceover, captions and motion graphics'],'Python · Remotion · Whisper · FFmpeg · ElevenLabs')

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

img=lambda n,a:f'<img src="assets/{n}-r3.svg" width="100%" alt="{a}" />'
link=lambda u,x:f'<a href="{u}">{x}</a>'
demo='https://clinic-demo-dusky-zeta.vercel.app'
chat='https://chat-app-frontend-gamma-rust.vercel.app'
cafe='https://cafe-website-beryl.vercel.app'
kit='https://jitendra-devjit.github.io/needykit/'
gh='https://github.com/jitendra-devjit/'
def block(n,alt,url,links):
    card=img(n,alt)
    if url: card=link(url,card)
    return card+('\n<sub>'+' · '.join(link(u,x) for x,u in links)+'</sub>' if links else '')
md='\n\n'.join([
 img('header','Jitendra Devatwal, Full Stack Developer (MERN), React Native and AI integration'),
 '[LinkedIn](https://linkedin.com/in/jitendra-devatwal) · [Email](mailto:jitendradevatwal144@gmail.com)',
 '### Experience',img('experience','Full Stack Developer Intern at Atulit Baldhama Digital Solutions, built Airvow'),
 '### Projects',
 block('clinic','Clinic booking platform with AI assistant',demo,[('Live demo',demo)]),
 block('konnect','Konnect realtime chat',chat,[('Live demo',chat),('Frontend code',gh+'chatApp_frontend'),('Backend code',gh+'chatApp_backend')]),
 block('rent','Shop Rent Manager',None,[]),
 block('cafe','Cafe website with admin panel',cafe,[('Live demo',cafe)]),
 block('needykit','needykit developer tools dashboard',kit,[('Live',kit),('Code',gh+'needykit')]),
 block('reel','Reel Maker AI video app',gh+'reel-maker',[('Code',gh+'reel-maker')]),
 '### Stack',img('stack','Tech stack'),
 '### Education','B.Tech, Computer Science (Full Stack Web Development) · JECRC University, Jaipur · 2022 – 2026 · CGPA 8.0/10'])+'\n'
open('README.md','w').write(md)
