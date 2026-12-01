"""Generate the self-contained SVG artwork used by the GitHub profile."""
from pathlib import Path
from html import escape
import re
import xml.etree.ElementTree as ET
from profile_typography import outline_svg

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
COLORS = {'bg':'#11141b', 'panel':'#1b202a', 'line':'#343b48', 'text':'#f4f0e9', 'muted':'#b7bfcd', 'amber':'#f1c18a', 'lilac':'#c59af3', 'blue':'#acd9f9', 'green':'#c2ed8e'}

def text(x, y, value, size=20, color='text', weight=400, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{COLORS[color]}" font-weight="{weight}" {extra}>{escape(value)}</text>'

def icon(name, x, y, size=32):
    source = ET.fromstring((ASSETS / 'icons' / f'{name}.svg').read_text())
    source.set('x', str(x))
    source.set('y', str(y))
    source.set('width', str(size))
    source.set('height', str(size))
    source.set('aria-hidden', 'true')
    data = ET.tostring(source, encoding='unicode')
    # Isolate upstream gradient/clip identifiers when icons share a document.
    for ident in re.findall(r' id="([^" ]+)"', data):
        data = data.replace(f'id="{ident}"', f'id="{name}-{ident}"').replace(f'#{ident})', f'#{name}-{ident})').replace(f'href="#{ident}"', f'href="#{name}-{ident}"')
    return data

def svg(name, w, h, title, body, framed=True):
    background = f'<rect width="{w}" height="{h}" fill="{COLORS["bg"]}"/>' if framed else ''
    border = f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="23.5" fill="none" stroke="{COLORS["line"]}"/>' if framed else ''
    content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">Original profile artwork for Sertan Özcan. Decorative motion stops when reduced motion is preferred.</desc>
<defs>
  <radialGradient id="warm"><stop stop-color="{COLORS['amber']}" stop-opacity=".22"/><stop offset="1" stop-color="{COLORS['amber']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="cool"><stop stop-color="{COLORS['lilac']}" stop-opacity=".2"/><stop offset="1" stop-color="{COLORS['lilac']}" stop-opacity="0"/></radialGradient>
  <linearGradient id="thread"><stop stop-color="{COLORS['amber']}"/><stop offset=".5" stop-color="{COLORS['lilac']}"/><stop offset="1" stop-color="{COLORS['blue']}"/></linearGradient>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="24"/></clipPath>
</defs>
<style>
  text {{ font-family: 'Schibsted Grotesk', 'Segoe UI', Arial, sans-serif; }}
  .mono {{ font-family: 'SFMono-Regular', Consolas, monospace; letter-spacing: 2px; }}
  .float {{ animation: drift 12s cubic-bezier(.4,0,.2,1) infinite; }}
  .signal {{ stroke-dasharray: 12 800; animation: signal 7s cubic-bezier(.4,0,.2,1) infinite; }}
  .breathe {{ animation: breathe 9s ease-in-out infinite; }}
  @keyframes breathe {{ 0%,100% {{ opacity: .45; transform: translateX(0); }} 50% {{ opacity: .85; transform: translateX(16px); }} }}
  @keyframes drift {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-7px); }} }}
  @keyframes signal {{ from {{ stroke-dashoffset: 800; }} to {{ stroke-dashoffset: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .float, .signal, .breathe {{ animation: none; }} }}
</style>
<g clip-path="url(#frame)">
{background}
{body}
</g>
{border}
</svg>
'''
    (ASSETS / name).write_text(outline_svg(content))

def illustration(x, y, scale=1):
    return f'''<g transform="translate({x} {y}) scale({scale})">
<path d="M0 145 C70 145 65 45 155 45 S230 190 320 145" fill="none" stroke="url(#thread)" stroke-width="1.5" opacity=".5"/>
<path class="signal" d="M0 145 C70 145 65 45 155 45 S230 190 320 145" fill="none" stroke="{COLORS['amber']}" stroke-width="3"/>
<g class="float">
<rect x="60" y="32" width="170" height="184" rx="15" fill="{COLORS['panel']}" stroke="{COLORS['line']}"/>
<path d="M60 69 H230" stroke="{COLORS['line']}"/>
<circle cx="78" cy="51" r="3" fill="{COLORS['amber']}"/>
<circle cx="90" cy="51" r="3" fill="{COLORS['lilac']}"/>
<circle cx="102" cy="51" r="3" fill="{COLORS['green']}"/>
{text(80,105,'</>',28,'amber',500)}
<path d="M82 130 H191 M82 145 H159 M82 160 H182" stroke="{COLORS['muted']}" stroke-width="3" stroke-linecap="round" opacity=".5"/>
<rect x="80" y="180" width="70" height="18" rx="9" fill="{COLORS['amber']}" fill-opacity=".15"/>
{text(89,193,'BUILD',9,'amber',500,'class="mono"')}
</g>
<g transform="translate(206 120)">
<rect width="105" height="128" rx="12" fill="{COLORS['bg']}" stroke="{COLORS['muted']}"/>
<path d="M0 43H105M0 85H105" stroke="{COLORS['line']}"/>
<path d="M17 21H60M17 64H60M17 106H60" stroke="{COLORS['muted']}" stroke-width="3" stroke-linecap="round"/>
<circle cx="85" cy="21" r="4" fill="{COLORS['amber']}"/>
<circle cx="85" cy="64" r="4" fill="{COLORS['blue']}"/>
<circle cx="85" cy="106" r="4" fill="{COLORS['green']}"/>
</g></g>'''

for mobile in (False, True):
    w,h = (480,570) if mobile else (960,400)
    x = 32 if mobile else 52
    body = f'<ellipse cx="{w*.12}" cy="0" rx="400" ry="280" fill="url(#warm)"/><ellipse cx="{w}" cy="{h}" rx="460" ry="360" fill="url(#cool)"/>'
    body += text(x,47 if mobile else 51,'SERTAN ÖZCAN / DEVELOPER',12,'amber',500,'class="mono"')
    body += text(x,109 if mobile else 132,'Sertan Özcan',43 if mobile else 58,'text',600,'letter-spacing="-1.5"')
    body += text(x,158 if mobile else 193,'Full-stack developer.',35 if mobile else 43,'text',600,'letter-spacing="-1.5"')
    body += text(x,204 if mobile else 246,'Software. Integrations. AI & automation.',16 if mobile else 18,'muted')
    body += text(x,238 if mobile else 324,'SERTANOZCAN.DEV  /  TÜRKİYE',11,'muted',500,'class="mono"')
    body += illustration(88,274,.94) if mobile else illustration(619,70,.94)
    body += '<g class="breathe"><path d="M-40 365 C220 240 320 500 620 350 S900 180 1050 320" fill="none" stroke="url(#thread)" stroke-width="2" opacity=".5"/></g>'
    bx,by = (58,350) if mobile else (620,270)
    for j,brand in enumerate(['react','python','typescript']):
        xx,yy=bx+j*74,by+(j%2)*27
        body += f'<g class="float"><rect x="{xx}" y="{yy}" width="49" height="49" rx="13" fill="{COLORS["text"]}"/>' + icon(brand,xx+10,yy+10,29) + '</g>'
    svg('hero-mobile.svg' if mobile else 'hero.svg',w,h,'Sertan Özcan — full-stack developer based in Türkiye',body)

for mobile in (False, True):
    w,h = (480,520) if mobile else (960,280)
    body = f'<ellipse cx="0" cy="{h*.4}" rx="{w*.85}" ry="{h*1.3}" fill="url(#cool)"/>'
    body += text(32,44,'ONE PRODUCT. EVERY LAYER.',12,'lilac',500,'class="mono"')
    rows = [
        ('01','Frontend',['Next.js · React · React Native','TypeScript · JavaScript','Tailwind CSS · Responsive UI'],'amber'),
        ('02','Backend',['Node.js · NestJS · Express.js','Python · Java · REST API','PostgreSQL · MySQL · Prisma'],'blue'),
        ('03','ERP',['Odoo 18 · Python · QWeb','Custom modules · Integrations','Automation · XML'],'green'),
    ]
    for i,(n,title,lines,c) in enumerate(rows):
        x,y = (32,94+i*145) if mobile else (32+i*310,105)
        body += text(x,y,n,12,c,500,'class="mono"')
        body += text(x+38,y+2,title,25,'text',600)
        for j,line in enumerate(lines):
            body += text(x,y+39+j*28,line,16,'muted')
    svg('expertise-mobile.svg' if mobile else 'expertise.svg',w,h,'Frontend, backend and ERP skills',body)
svg('closing.svg',960,120,'Let’s build something that works beautifully.',f'<ellipse cx="800" cy="80" rx="500" ry="260" fill="url(#warm)"/>'+text(40,54,'Thoughtful interfaces.',28,'text',500)+text(40,89,'Dependable systems.',23,'amber',400)+'<path d="M735 84 C785 84 785 37 842 37 H902 M888 23 L902 37 L888 51" fill="none" stroke="url(#thread)" stroke-width="2"/>')
# Social link artwork: 24px icon grid, self-contained image links in README.
for name,label,accent in [('portfolio','Portfolio','amber'),('linkedin','LinkedIn','blue'),('github','GitHub','lilac'),('mail','Email','green')]:
    if name in ['github','linkedin']:
        mark=f'<rect x="17" y="17" width="30" height="30" rx="7" fill="{COLORS["text"]}"/>'+icon(name,21,21,22)
    else:
        shape='<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12H21"/>' if name=='portfolio' else '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M3 7l9 6 9-6"/>'
        mark=f'<g transform="translate(20 20)" fill="none" stroke="{COLORS[accent]}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{shape}</g>'
    body=mark+text(60,39,label,20,'text',500)+f'<path d="M170 39l12-12m-10 0h10v10" fill="none" stroke="{COLORS[accent]}" stroke-width="2"/>'
    svg(f'link-{name}.svg',210,64,label,body)

brands=[('typescript','TypeScript'),('react','React'),('nextjs','Next.js'),('nestjs','NestJS'),('nodejs','Node.js'),('java','Java'),('express','Express'),('python','Python'),('mysql','MySQL'),('postgresql','PostgreSQL'),('docker','Docker'),('git','Git'),('wordpress','WordPress'),('linux','Linux'),('tailwindcss','Tailwind'),('prisma','Prisma')]
for mobile in (False,True):
    w,h=(480,568) if mobile else (960,328)
    body=f'<ellipse cx="{w}" cy="0" rx="440" ry="290" fill="url(#warm)"/>'+text(30,44,'THE TOOLS BEHIND THE BUILD',12,'amber',500,'class="mono"')
    columns=4 if mobile else 8
    for i,(name,label) in enumerate(brands):
        x,y=30+(i%columns)*116,76+(i//columns)*120
        body+=f'<rect x="{x+16}" y="{y}" width="62" height="62" rx="17" fill="{COLORS["text"]}"/>'+icon(name,x+29,y+13,36)+text(x+47,y+86,label,13,'muted',500,'text-anchor="middle"')
    svg('toolbox-mobile.svg' if mobile else 'toolbox.svg',w,h,'Technology toolbox for web, backend and ERP development',body)

# Borderless section titles with a faint left-to-right color wash.
for name,label,color in [('about','About me','amber'),('toolbox','My toolbox','blue'),('activity','On GitHub','lilac'),('contributions','Contributions, with a twist','green')]:
    body=f'<defs><linearGradient id="wash"><stop stop-color="{COLORS[color]}" stop-opacity=".10"/><stop offset=".8" stop-color="{COLORS[color]}" stop-opacity="0"/></linearGradient></defs><rect width="480" height="48" fill="url(#wash)"/>'+text(14,32,label,24,'text',600,'letter-spacing="-.7"')
    svg(f'section-{name}.svg',480,48,label,body,framed=False)
print('Generated 15 profile SVG assets.')
