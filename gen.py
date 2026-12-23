import html, json, base64
E=html.escape
BG='#0d1117';BAR='#161b22';LINE='#30363d';FG='#e6edf3';MUTED='#9da7b3'
G='#3fb950';P='#a371f7';B='#58a6ff';Y='#d29922';C='#39c5cf';R='#f78166'
S="font-family='-apple-system,Segoe UI,Helvetica,Arial,sans-serif'"
M="font-family='ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'"
CSS="""@keyframes blink{50%{opacity:0}}.cur{animation:blink 1s steps(1) infinite}
@keyframes in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}.in{animation:in .5s ease-out both}
@keyframes run{to{stroke-dashoffset:-1000}}.run{stroke-dasharray:140 860;animation:run 6s steps(75) infinite}
@keyframes dash{to{stroke-dashoffset:-24}}.dash{stroke-dasharray:6 6;animation:dash 1s linear infinite}
@keyframes pulse{50%{opacity:.35}}.pulse{animation:pulse 2s steps(8) infinite}
@keyframes draw{from{stroke-dashoffset:1000}to{stroke-dashoffset:0}}.draw{stroke-dasharray:1000;animation:draw 3s ease-out both}"""

def t(x,y,s,size,fill=FG,font=S,extra=''):
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' {font} {extra}>{E(s)}</text>"
def rich(x,y,parts,size):
    inner=''.join(f"<tspan fill='{c}'>{E(s)}</tspan>" for s,c in parts)
    return f"<text x='{x}' y='{y}' font-size='{size}' {M} xml:space='preserve'>{inner}</text>"
def show(delay,body):
    return f"<g class='in' style='animation-delay:{delay}s'>{body}</g>"
def save(name,h,body):
    open(f'assets/{name}-r6.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='900' height='{h}' viewBox='0 0 900 {h}'><style>{CSS}</style><rect x='1' y='1' width='898' height='{h-2}' rx='12' fill='{BG}' stroke='{LINE}' stroke-width='1.5'/>{body}</svg>")
def window(title):
    dots=''.join(f"<circle cx='{26+i*20}' cy='20' r='6' fill='{c}'/>" for i,c in enumerate(['#ff5f57','#febc2e','#28c840']))
    return f"<path d='M2 38V13Q2 2 13 2H887Q898 2 898 13V38Z' fill='{BAR}'/>"+dots+t(450,25,title,13,MUTED,M,"text-anchor='middle'")

# header: a terminal that types itself, plus a request flowing through the stack
def cmd(y,c): return rich(36,y,[('➜ ',G),('~ ',B),(c,MUTED)],15)
b=window('jitendra@jaipur: ~')
b+=show(.2,cmd(70,'whoami'))+show(.6,t(36,114,'Jitendra Devatwal',42,extra="font-weight='700'"))
b+=show(1.1,cmd(152,'cat role.txt'))+show(1.5,t(36,180,'Full Stack Developer (MERN) · React Native · AI Integration',17,G,M))
b+=show(2.0,cmd(216,'cat now.txt'))+show(2.4,rich(36,244,[('building a rent management system for real shops ',FG),('',FG)],16))
b+=show(2.9,rich(36,280,[('➜ ',G),('~ ',B)],15)+f"<rect class='cur' x='76' y='267' width='9' height='17' fill='{G}'/>")
path='M785 76 V 270'
b+=f"<path class='dash' d='{path}' stroke='{LINE}' stroke-width='2' fill='none'/>"
for k in range(2):
    b+=f"<circle r='5' fill='{G}'><animateMotion dur='2.4s' begin='{k*1.2}s' repeatCount='indefinite' path='{path}'/></circle>"
for i,(lab,c) in enumerate([('UI',B),('API',G),('DATABASE',Y),('DEPLOY',P)]):
    y=62+i*60
    b+=f"<rect x='715' y='{y}' width='140' height='36' rx='8' fill='{BAR}' stroke='{c}' stroke-width='1.5'/>"+t(785,y+23,lab,13,FG,M,"text-anchor='middle'")
save('header',304,b)

# projects: screenshot inside a browser window, details on the right
def chips(x,y,items,c):
    out=''
    for s in items:
        w=int(len(s)*7.6)+18
        out+=f"<rect x='{x}' y='{y}' width='{w}' height='24' rx='12' fill='{c}' fill-opacity='.12' stroke='{c}' stroke-opacity='.5'/>"+t(x+w/2,y+16,s,12.5,FG,M,"text-anchor='middle'")
        x+=w+8
    return out

def project(num,name,url,title,status,c,lines,stack):
    data=base64.b64encode(open(f'assets/shot-{name}.jpg','rb').read()).decode()
    b=f"<rect x='12' y='10' width='316' height='230' rx='9' fill='{BAR}' stroke='{LINE}'/>"
    b+=''.join(f"<circle cx='{25+i*12}' cy='21' r='3.5' fill='{d}'/>" for i,d in enumerate(['#ff5f57','#febc2e','#28c840']))
    b+=f"<rect x='66' y='14' width='252' height='14' rx='7' fill='{BG}'/>"+t(192,24.5,url,9.5,MUTED,M,"text-anchor='middle'")
    b+=f"<clipPath id='s'><rect x='13' y='32' width='314' height='207' rx='6'/></clipPath><image x='13' y='32' width='314' height='207' preserveAspectRatio='xMidYMid slice' clip-path='url(#s)' href='data:image/jpeg;base64,{data}'/>"
    b+=t(352,46,title,24,extra="font-weight='700'")
    b+=f"<circle class='pulse' cx='357' cy='68' r='4' fill='{c}'/>"+t(369,73,status,13.5,c,M)
    b+=t(876,73,num,30,c,M,"text-anchor='end' fill-opacity='.35' font-weight='700'")
    for i,l in enumerate(lines): b+=show(.3+i*.35,f"<path d='M353 {103+i*29}l6 5-6 5' fill='none' stroke='{c}' stroke-width='2'/>"+t(370,113+i*29,l,16.5,MUTED))
    b+=chips(352,200,stack,c)
    b+=f"<rect class='run' pathLength='1000' x='1' y='1' width='898' height='248' rx='12' fill='none' stroke='{c}' stroke-width='2.5'/>"
    save(name,250,b)

project('01','clinic','clinic-demo-dusky-zeta.vercel.app','Clinic Booking + AI Assistant','private repo · live demo',G,['AI books and cancels visits with LLM tool calling','RAG for health FAQs, Hindi/English voice input','Live patient queue and role-based dashboard'],['React','Express','MongoDB','Gemini','Groq'])
project('02','konnect','chat-app-frontend-gamma-rust.vercel.app','Konnect · Realtime Chat','public · live demo',P,['1:1 and group chat, receipts, reactions, search','Voice/video calls and screen sharing (WebRTC)','JWT auth, rate limiting, direct media uploads'],['React','Express','Socket.IO','WebRTC','Cloudinary'])
project('03','rent','owner + tenant portals','Shop Rent Manager','private · in real use',B,['Electricity bills from meter readings','Rent and electricity tracked separately','Owner and tenant portals, backups, tests'],['React','Node.js','Express','MongoDB','JWT'])
project('04','cafe','cafe-website-beryl.vercel.app','Cafe Website + Admin Panel','private repo · live demo',Y,['New cafe site from a single JSON file','Table booking, cake orders, WhatsApp alerts','Offline retry queue and order-tracking admin'],['React','Tailwind','Express','MongoDB','JWT'])
project('05','needykit','jitendra-devjit.github.io/needykit','needykit · Developer Tools Hub','public · live',C,['Claude Code agents collect tools from reels','Researched and added to a searchable dashboard','Friends contribute to the same list through Git'],['Python','HTML','Claude Code','FFmpeg'])
project('06','reel','runs on localhost','Reel Maker · AI Video App','public · runs locally',R,['45-65 second Hinglish reels about tech tools','Researches, scripts, reviews, waits for approval','Adds voiceover, captions and motion graphics'],['Python','Remotion','Whisper','FFmpeg','ElevenLabs'])

# experience as a git history
b=window('git log --graph')
b+=t(36,72,'Full Stack Developer Intern',22,extra="font-weight='700'")+t(864,72,'Apr 2026 – Jul 2026',14,MUTED,M,"text-anchor='end'")
b+=t(36,98,'Atulit Baldhama Digital Solutions Pvt. Ltd. · Jaipur',15,G,M)
b+=f"<path class='draw' d='M46 122 V 221' stroke='{P}' stroke-width='2.5' fill='none'/>"
for i,(kind,c,msg) in enumerate([('feat(app):',G,'Airvow, a 7-module React Native app, live on Google Play'),('feat(api):',B,'Node.js + Express REST APIs on top of SQL Server'),('feat(offline):',Y,'SQLite storage kept in sync with the backend'),('fix:',R,'production issues, plus testing and release cycles')]):
    y=126+i*31
    b+=show(.3+i*.5,f"<circle cx='46' cy='{y}' r='6' fill='{BG}' stroke='{c}' stroke-width='2.5'/>"+rich(68,y+5,[(kind+' ',c),(msg,MUTED)],15))
save('experience',246,b)

# stack as a JSON file
rows=[('frontend',['React','Tailwind CSS','Vite','React Router','Framer Motion']),('backend',['Node.js','Express','REST','Socket.IO','WebRTC']),('ai',['Gemini','Groq','tool calling','RAG','vector search']),('security',['JWT','RBAC','Bcrypt','Google Sign-In','rate limiting']),('data',['MongoDB','MySQL','SQL Server','SQLite']),('mobile',['React Native','Expo']),('languages',['JavaScript','TypeScript','C++','SQL']),('deploy',['Vercel','Render','GitHub Actions'])]
b=window('stack.json')
def code(n,y,parts): return t(46,y,str(n),14,'#484f58',M,"text-anchor='end'")+rich(66,y,parts,15)
b+=code(1,68,[('{',FG)])
for i,(k,v) in enumerate(rows):
    parts=[('  ',FG),(json.dumps(k),B),(': [',FG)]
    for j,s in enumerate(v):
        parts.append((json.dumps(s),G))
        if j<len(v)-1: parts.append((', ',FG))
    parts.append((']' if i==len(rows)-1 else '],',FG))
    b+=show(.15*i,code(i+2,68+(i+1)*26,parts))
b+=code(len(rows)+2,68+(len(rows)+1)*26,[('}',FG)])
save('stack',326,b)

# footer
b=t(450,44,'Have an idea? Let’s build it.',24,extra="font-weight='700' text-anchor='middle'")
b+=f"<text x='450' y='74' font-size='14' text-anchor='middle' {M} xml:space='preserve'><tspan fill='{G}'>➜ </tspan><tspan fill='{B}'>~ </tspan><tspan fill='{MUTED}'>git commit -m &quot;hello, Jitendra&quot; </tspan><tspan class='cur' fill='{G}'>&#9608;</tspan></text>"
b+=f"<path class='dash' d='M40 44 H 250 M 650 44 H 860' stroke='{G}' stroke-width='2' fill='none'/>"
save('footer',96,b)

img=lambda n,a:f'<img src="assets/{n}-r6.svg" width="100%" alt="{a}" />'
link=lambda u,x:f'<a href="{u}">{x}</a>'
demo='https://clinic-demo-dusky-zeta.vercel.app'
chat='https://chat-app-frontend-gamma-rust.vercel.app'
cafe='https://cafe-website-beryl.vercel.app'
kit='https://jitendra-devjit.github.io/needykit/'
gh='https://github.com/jitendra-devjit/'
mail='mailto:jitendradevatwal144@gmail.com'
def head(s): return '### '+chr(96)+s+chr(96)
def block(n,alt,url,links):
    card=img(n,alt)
    if url: card=link(url,card)
    return card+('\n<p align="right"><sub>'+' · '.join(link(u,x) for x,u in links)+'</sub></p>' if links else '')
qa=[('Who are you?','I am Jitendra Devatwal, a Full Stack Developer (MERN) from Jaipur. I also work with React Native and AI integration.'),
('What tech do you work with?','React, React Native (Expo), Node.js, Express, MongoDB, SQL Server, Socket.IO, WebRTC and Tailwind CSS. Languages: JavaScript, TypeScript, C++, SQL.'),
('Have you used AI in a project?','Yes. My clinic booking app has an AI assistant that books and cancels appointments, answers health FAQs and takes Hindi or English voice input.'),
('Do you have work experience?','Yes. As a Full Stack Developer Intern at Atulit Baldhama Digital Solutions, Jaipur, I built Airvow, a 7-module React Native app that is live on Google Play.'),
('What did you study?','B.Tech in Computer Science (Full Stack Web Development) from JECRC University, Jaipur, 2022 to 2026.'),
('How can I contact you?','Email me at jitendradevatwal144@gmail.com or message me on LinkedIn.')]
import textwrap
out=[]
for i,((q,a),c) in enumerate(zip(qa,[G,B,P,Y,C,R]),1):
    b=f"<rect x='2' y='2' width='896' height='60' rx='11' fill='{BAR}'/><rect x='2' y='14' width='5' height='36' rx='2.5' fill='{c}'/>"
    b+=rich(30,40,[('➜ ',G),('~ ',B),('ask ',MUTED),('"'+q+'"',FG)],22)
    b+=f"<rect x='776' y='15' width='100' height='34' rx='17' fill='{c}' fill-opacity='.14' stroke='{c}' stroke-opacity='.6'/>"+t(826,38,'run ▸',17,c,M,"text-anchor='middle'")
    b+=f"<rect class='run' pathLength='1000' x='1' y='1' width='898' height='62' rx='12' fill='none' stroke='{c}' stroke-width='2' style='animation-delay:{i*.6}s'/>"
    save(f'q{i}',64,b)
    lines=textwrap.wrap(a,62)
    h=52+len(lines)*34
    b=f"<rect x='28' y='24' width='4' height='{h-48}' rx='2' fill='{c}'/>"
    for n,l in enumerate(lines): b+=show(.1+n*.25,t(52,47+n*34,l,21,FG,M))
    save(f'a{i}',h,b)
    d=f'<details>\n<summary><picture><img align="middle" width="94%" src="assets/q{i}-r6.svg" alt="{q}" /></picture></summary>\n<br>\n<p align="center"><img width="94%" src="assets/a{i}-r6.svg" alt="{a}" /></p>\n'
    if i==6: d+='<p align="center"><a href="mailto:jitendradevatwal144@gmail.com">Email</a> · <a href="https://linkedin.com/in/jitendra-devatwal">LinkedIn</a></p>\n'
    out.append(d+'</details>')
faq='\n'.join(out)
open('assets/resume-r6.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='300' height='52' viewBox='0 0 300 52'><style>{CSS}</style><rect x='1' y='1' width='298' height='50' rx='11' fill='{BAR}' stroke='{LINE}' stroke-width='1.5'/>"+rich(52,32,[('➜ ',G),('~ ',B),('open resume.pdf',FG)],17)+f"<rect class='run' pathLength='1000' x='1' y='1' width='298' height='50' rx='11' fill='none' stroke='{G}' stroke-width='2'/></svg>")
resume='<p align="center"><a href="Jitendra_Devatwal_Resume.pdf"><img src="assets/resume-r6.svg" width="260" alt="View my resume (PDF)" /></a></p>'
md='\n\n'.join([
 img('header','Jitendra Devatwal, Full Stack Developer (MERN), React Native and AI integration'),
 '<p align="center">'+link('https://linkedin.com/in/jitendra-devatwal','LinkedIn')+' · '+link(mail,'Email')+'</p>',
 resume,head('~/ask-me'),faq,
 head('~/experience'),img('experience','Full Stack Developer Intern at Atulit Baldhama Digital Solutions, built Airvow'),
 head('~/projects'),
 block('clinic','Clinic booking platform with AI assistant',demo,[('Live demo ↗',demo)]),
 block('konnect','Konnect realtime chat',chat,[('Live demo ↗',chat),('Frontend code',gh+'chatApp_frontend'),('Backend code',gh+'chatApp_backend')]),
 block('rent','Shop Rent Manager',None,[]),
 block('cafe','Cafe website with admin panel',cafe,[('Live demo ↗',cafe)]),
 block('needykit','needykit developer tools dashboard',kit,[('Live ↗',kit),('Code',gh+'needykit')]),
 block('reel','Reel Maker AI video app',gh+'reel-maker',[('Code',gh+'reel-maker')]),
 head('~/stack'),img('stack','Tech stack'),
 head('~/education'),'B.Tech, Computer Science (Full Stack Web Development) · JECRC University, Jaipur · 2022 – 2026 · CGPA 8.0/10',
 link(mail,img('footer','Have an idea? Email me'))])+'\n'
open('README.md','w').write(md)
