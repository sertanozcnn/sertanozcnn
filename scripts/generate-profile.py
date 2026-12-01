"""Generate the self-contained SVG artwork used by the GitHub profile."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
COLORS = {'bg':'#11141b', 'panel':'#1b202a', 'line':'#343b48', 'text':'#f4f0e9', 'muted':'#b7bfcd', 'amber':'#f1c18a', 'lilac':'#c59af3', 'blue':'#acd9f9', 'green':'#c2ed8e'}

def text(x, y, value, size=20, color='text', weight=400, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{COLORS[color]}" font-weight="{weight}" {extra}>{escape(value)}</text>'

def svg(name, w, h, title, body):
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
  .signal {{ stroke-dasharray: 8 800; animation: signal 4.8s cubic-bezier(.4,0,.2,1) 1; }}
  @keyframes drift {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-7px); }} }}
  @keyframes signal {{ from {{ stroke-dashoffset: 800; }} to {{ stroke-dashoffset: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .float, .signal {{ animation: none; }} }}
</style>
<g clip-path="url(#frame)">
<rect width="{w}" height="{h}" fill="{COLORS['bg']}"/>
{body}
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="23.5" fill="none" stroke="{COLORS['line']}"/>
</svg>
'''
    (ASSETS / name).write_text(content)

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
<g transform="translate(206 115) rotate(8)">
<rect width="91" height="155" rx="17" fill="{COLORS['bg']}" stroke="{COLORS['muted']}"/>
<rect x="8" y="9" width="75" height="137" rx="11" fill="{COLORS['panel']}"/>
<rect x="29" y="16" width="34" height="4" rx="2" fill="{COLORS['line']}"/>
<rect x="18" y="39" width="55" height="42" rx="8" fill="url(#thread)" opacity=".8"/>
<path d="M20 99 H69 M20 111 H55 M20 123 H63" stroke="{COLORS['muted']}" stroke-width="3" stroke-linecap="round" opacity=".5"/>
</g></g>'''

for mobile in (False, True):
    w,h = (480,570) if mobile else (960,400)
    x = 32 if mobile else 52
    body = f'<ellipse cx="{w*.12}" cy="0" rx="400" ry="280" fill="url(#warm)"/><ellipse cx="{w}" cy="{h}" rx="460" ry="360" fill="url(#cool)"/>'
    body += text(x,47 if mobile else 51,'SERTAN ÖZCAN / DEVELOPER',12,'amber',500,'class="mono"')
    body += text(x,109 if mobile else 132,'From interface',40 if mobile else 52,'text',600,'letter-spacing="-1.5"')
    body += text(x,158 if mobile else 193,'to infrastructure.',40 if mobile else 52,'text',600,'letter-spacing="-1.5"')
    body += text(x,204 if mobile else 246,'Mobile apps. Web experiences. Solid backends.',16 if mobile else 18,'muted')
    body += text(x,238 if mobile else 324,'BASED IN TÜRKİYE',11,'muted',500,'class="mono"')
    body += illustration(88,274,.94) if mobile else illustration(619,70,.94)
    svg('hero-mobile.svg' if mobile else 'hero.svg',w,h,'Sertan Özcan — full-stack developer based in Türkiye',body)

for mobile in (False, True):
    w,h = (480,468) if mobile else (960,260)
    body = f'<ellipse cx="{w}" cy="0" rx="440" ry="290" fill="url(#cool)"/>'
    body += text(32,44,'ONE PRODUCT. EVERY LAYER.',12,'lilac',500,'class="mono"')
    rows = [('01','Mobile','React Native · Expo','NativeWind · EAS Build','amber'),('02','Web','React · Next.js · TypeScript','Tailwind CSS · WordPress','blue'),('03','Backend','NestJS · Spring Boot','Prisma · PostgreSQL · Docker','green')]
    for i,(n,title,a,b,c) in enumerate(rows):
        x,y = (32,94+i*130) if mobile else (32+i*310,105)
        body += text(x,y,n,12,c,500,'class="mono"')
        body += text(x+38,y+2,title,25,'text',500)
        body += text(x,y+39,a,16,'muted') + text(x,y+67,b,16,'muted')
        if i<2:
            body += f'<path d="M32 {y+95} H448" stroke="{COLORS["line"]}"/>' if mobile else f'<path d="M{x+287} 84 V212" stroke="{COLORS["line"]}"/>'
    svg('layers-mobile.svg' if mobile else 'layers.svg',w,h,'Mobile, web and backend toolbox',body)
svg('closing.svg',960,120,'Let’s build something that works beautifully.',f'<ellipse cx="800" cy="80" rx="500" ry="260" fill="url(#warm)"/>'+text(40,54,'Thoughtful interfaces.',28,'text',500)+text(40,89,'Dependable systems.',23,'amber',400)+'<path d="M735 84 C785 84 785 37 842 37 H902 M888 23 L902 37 L888 51" fill="none" stroke="url(#thread)" stroke-width="2"/>')
print('Generated 5 SVG assets.')
