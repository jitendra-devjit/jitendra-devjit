import random, html
random.seed(7)
G='#00ff9c';C='#00e5ff';P='#ff2bd6';BG='#05080d'
F="font-family='Fira Code,Consolas,Menlo,monospace'"
E=html.escape
def svg(w,h,body,css=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><style>{css}</style><clipPath id='r'><rect width='{w}' height='{h}' rx='16'/></clipPath><g clip-path='url(#r)'><rect width='{w}' height='{h}' fill='{BG}'/>{body}</g></svg>"

# hero: matrix rain + glitch name + typed lines
def hero():
    b=''
    for x in range(10,900,22):
        d=random.uniform(3,8)
        col=''.join(f"<tspan x='{x}' dy='16' opacity='{(i+1)/14:.2f}'>{E(random.choice('01<>{}[]/=;$#'))}</tspan>" for i in range(14))
        b+=f"<text class='rain' style='animation-duration:{d:.1f}s;animation-delay:-{random.uniform(0,d):.1f}s' y='0' fill='{G}' font-size='13' {F}>{col}</text>"
    b=f"<g opacity='.6'>{b}</g><rect x='110' y='60' width='680' height='215' rx='14' fill='{BG}' opacity='.9' stroke='{G}' stroke-opacity='.5'/>"
    b+="<circle cx='132' cy='80' r='5' fill='#ff5f56'/><circle cx='150' cy='80' r='5' fill='#ffbd2e'/><circle cx='168' cy='80' r='5' fill='#27c93f'/>"
    for cls,col in (('g1',P),('g2',C),('',"#fff")):
        b+=f"<text class='{cls}' x='450' y='147' text-anchor='middle' font-size='50' font-weight='800' fill='{col}' {F}>JITENDRA DEVATWAL</text>"
    lines=[('$ whoami','#8b949e'),('> MERN Stack Developer · React Native · Jaipur',G),('> status: building things that ship 🚀',C)]
    for i,(t,col) in enumerate(lines):
        y=188+i*28
        b+=f"<svg x='110' y='{y-20}' width='680' height='28' viewBox='110 {y-20} 680 28'><text x='160' y='{y}' font-size='17' fill='{col}' {F}>{E(t)}</text><rect class='cv' style='animation-delay:{i*1.2}s' x='155' y='{y-18}' width='620' height='25' fill='{BG}'/></svg>"
    css=("@keyframes f{from{transform:translateY(-240px)}to{transform:translateY(320px)}}.rain{animation:f linear infinite}"
     "@keyframes gl{0%,88%,100%{transform:translate(0,0);opacity:0}89%{transform:translate(-7px,2px);opacity:.9}93%{transform:translate(6px,-2px);opacity:.9}97%{transform:translate(-3px,0);opacity:.9}}"
     ".g1{opacity:0;animation:gl 3.2s steps(1) infinite}.g2{opacity:0;animation:gl 3.2s steps(1) .12s infinite reverse}"
     "@keyframes t{to{transform:translateX(625px)}}.cv{animation:t 1.2s steps(40) forwards}")
    return svg(900,300,b,css)

# arcade: snake eats the stack
def arcade():
    W,H=900,260;D=16
    pts=[(60,70),(840,70),(840,135),(60,135),(60,200),(840,200),(840,235),(30,235),(30,70),(60,70)]
    seg=[((pts[i+1][0]-pts[i][0])**2+(pts[i+1][1]-pts[i][1])**2)**.5 for i in range(len(pts)-1)]
    L=sum(seg);path='M'+' L'.join(f'{x},{y}' for x,y in pts)
    b=''.join(f"<rect x='{x}' y='{y}' width='10' height='10' rx='2' fill='#14302a'/>" for x in range(12,890,18) for y in range(48,250,18))
    b+=f"<text x='20' y='30' font-size='16' font-weight='700' fill='{G}' {F}>▶ SNAKE EATS MY STACK</text><text class='bl' x='880' y='30' text-anchor='end' font-size='14' fill='{P}' {F}>INSERT CHAI TO CONTINUE ☕</text>"
    foods=[('React',150,70),('Node',330,70),('Express',520,70),('MongoDB',710,70),('JavaScript',700,135),('TypeScript',490,135),('Tailwind',280,135),('Next.js',120,135),('Expo',180,200),('Python',370,200),('C++',560,200),('Git',740,200)]
    for n,x,y in foods:
        d=0
        for i,s in enumerate(seg):
            (x1,y1),(x2,y2)=pts[i],pts[i+1]
            if y1==y2==y and min(x1,x2)<=x<=max(x1,x2): d+=abs(x-x1);break
            d+=s
        k=d/L*100;w=len(n)*9+20
        css_n=f"e{int(x)}{int(y)}"
        b+=f"<style>@keyframes {css_n}{{0%,{max(k-.3,0):.2f}%{{opacity:1}}{k:.2f}%,{min(k+7,99):.2f}%{{opacity:0}}100%{{opacity:1}}}}.{css_n}{{animation:{css_n} {D}s linear infinite}}</style>"
        b+=f"<g class='{css_n}'><rect x='{x-w/2}' y='{y-13}' width='{w}' height='26' rx='13' fill='#0d1f2a' stroke='{C}'/><text x='{x}' y='{y+5}' text-anchor='middle' font-size='13' fill='#e6fffa' {F}>{n}</text></g>"
    for i in range(26,-1,-1):
        col=P if i==0 else G
        r=12 if i==0 else max(9.5-i*.22,3.5)
        b+=f"<circle r='{r:.1f}' fill='{col}' opacity='{1-i*.025:.2f}'><animateMotion dur='{D}s' begin='-{D-i*13/L*D:.3f}s' repeatCount='indefinite' path='{path}'/></circle>"
    return svg(W,H,b,"@keyframes b{50%{opacity:.15}}.bl{animation:b 1s steps(1) infinite}")

def card(name,icon,title,tag,lines,tech,accent):
    b=f"<rect class='bd' x='3' y='3' width='424' height='244' rx='15' fill='{accent}' fill-opacity='.07' stroke='{accent}' stroke-width='5' pathLength='100'/><rect x='3' y='3' width='424' height='244' rx='15' fill='none' stroke='{accent}' stroke-opacity='.45' stroke-width='2'/>"
    b+=f"<text class='fl' x='22' y='58' font-size='38'>{icon}</text><text x='78' y='46' font-size='27' font-weight='700' fill='#fff' {F}>{E(title)}</text><text x='78' y='72' font-size='16' font-weight='700' fill='{accent}' {F}>{E(tag)}</text>"
    for i,t in enumerate(lines):
        b+=f"<text x='18' y='{115+i*34}' font-size='18' fill='#ffffff' {F}><tspan fill='{accent}'>▸ </tspan>{E(t)}</text>"
    b+=f"<line x1='22' y1='204' x2='408' y2='204' stroke='#30404f'/><text x='22' y='230' font-size='16' fill='#aebac7' {F}>{E(tech)}</text>"
    css="@keyframes s{to{stroke-dashoffset:-100}}.bd{stroke-dasharray:22 78;animation:s 3.5s linear infinite}@keyframes fl{50%{transform:translateY(-5px)}}.fl{animation:fl 2s ease-in-out infinite}"
    open(f'assets/{name}.svg','w').write(svg(430,250,b,css))

open('assets/hero.svg','w').write(hero());open('assets/arcade.svg','w').write(arcade())
card('rent','🏪','Rent Manager','PRIVATE',['Kiraya, bijli aur khata ek app me','WhatsApp statements','Meter photos, reminders, UPI page'],'React · Express · MongoDB',G)
card('clinic','🏥','Clinic System','PRIVATE · DEMO',['Online appointment booking','Staff dashboard + TV queue screen','AI chat assistant'],'React · Node · MongoDB · Gemini',C)
card('cafe','☕','Cafe Template','PRIVATE · DEMO',['Ek JSON badlo, naya cafe ready','Menu, bookings, cake orders','Admin panel'],'React · Tailwind · Express · MongoDB','#ffb000')
card('needykit','🧰','needykit','OPEN SOURCE →',['Tools, skills, plugins, repos','Sab ek searchable dashboard me'],'HTML · MIT',P)
card('reel','🎬','reel-maker','PUBLIC →',['Faceless Hinglish tech reels','Local web app'],'Python','#a78bfa')
card('chat','💬','Adda Chat','LIVE DEMO →',['Group chats, read receipts','Voice + video calls (WebRTC)','Voice notes, files, themes'],'MERN · Socket.io · WebRTC','#ff6b6b')
foot="<text class='p' x='450' y='62' text-anchor='middle' font-size='34' font-weight='800' fill='#00ff9c' "+F+">LET'S BUILD SOMETHING ⚡</text><rect class='l' x='150' y='88' width='600' height='4' rx='2' fill='#ff2bd6'/>"
open('assets/footer.svg','w').write(svg(900,120,foot,"@keyframes p{50%{opacity:.55}}.p{animation:p 2s ease-in-out infinite}@keyframes l{50%{transform:scaleX(.3)}}.l{transform-origin:450px 90px;animation:l 3s ease-in-out infinite}"))
gh='https://github.com/jitendra-devjit/'
img=lambda n,a,link=None:(f'<a href="{gh}{link}">' if link else '')+f'<img src="assets/{n}.svg" width="49%" alt="{a}" />'+('</a>' if link else '')
md=f'''<div align="center">

<img src="assets/hero.svg" width="100%" alt="Jitendra Devatwal, MERN Stack Developer" />

<img src="assets/arcade.svg" width="100%" alt="Snake eating my tech stack" />

## ⚡ FEATURED BUILDS ⚡

{img('rent','Shop Rent Manager: rent, bills, WhatsApp statements')}
{img('clinic','Clinic System: booking, queue screen, AI chat')}
{img('cafe','Cafe website template with admin panel')}
{img('needykit','needykit: searchable tools dashboard','needykit')}
{img('reel','reel-maker: faceless Hinglish reels','reel-maker')}
<a href="https://chat-app-frontend-gamma-rust.vercel.app"><img src="assets/chat.svg" width="49%" alt="Adda chat app, live demo" /></a>

<img src="assets/footer.svg" width="100%" alt="Let's build something" />

</div>
'''
open('README.md','w').write(md)
