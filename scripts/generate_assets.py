#!/usr/bin/env python3
"""Generate original, self-contained SVGs. Run from any directory; stdlib only."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'assets'
ROOT.mkdir(exist_ok=True)
THEMES = {
    'dark': dict(bg='#111820', end='#0d131b', border='#344253', text='#edf2f8', muted='#b9c7d9', blue='#8bb5ff', accent='#6096ff'),
    'light': dict(bg='#f5f8fd', end='#ffffff', border='#c8d4e5', text='#18283e', muted='#425570', blue='#2458a9', accent='#366fd0'),
}
ICONS = {
 'code': '<path d="m10 7-8 9 8 9m12-18 8 9-8 9M19 3l-6 26"/>',
 'rocket': '<path d="M12 21 7 16C14 3 22 2 30 2c0 8-1 16-14 23l-5-5M7 16H2l4-8h10M16 25v5l8-4V16M7 24l-4 5 6-3"/><circle cx="22" cy="10" r="3"/>',
 'link': '<path d="m13 10 5-5a7 7 0 0 1 10 10l-5 5M19 22l-5 5A7 7 0 0 1 4 17l5-5m2 9 10-10"/>',
 'focus': '<circle cx="16" cy="16" r="12"/><circle cx="16" cy="16" r="7"/><path d="m16 16 13-13m-6 0h6v6"/>',
 'stack': '<path d="m3 10 13-7 13 7-13 7Zm0 7 13 7 13-7M3 24l13 7 13-7"/>',
 'work': '<rect x="3" y="9" width="26" height="21" rx="3"/><path d="M10 9V5h12v4M3 16h26"/>',
 'java': '<path d="M7 18h16v6c0 6-16 6-16 0Zm16 1h3c5 0 4 7-3 7M5 30h23M14 14c-7-6 9-6 4-13m3 14c-5-4 7-5 4-10"/>',
 'python': '<path d="M16 3H9a5 5 0 0 0-5 5v7h13v3H3v6a5 5 0 0 0 5 5h6V16h3V3h-1Z" fill="#5089bc" stroke="none"/><path d="M18 29h6a5 5 0 0 0 5-5v-7H16v-3h14V8a5 5 0 0 0-5-5h-6v13h-3v13Z" fill="#f2cd60" stroke="none"/><circle cx="10" cy="8" r="1" fill="white" stroke="none"/><circle cx="24" cy="24" r="1" fill="#18283e" stroke="none"/>',
 'typescript': '<rect x="2" y="2" width="28" height="28" rx="3" fill="#3178c6" stroke="none"/><text x="6" y="24" font-size="15" fill="white" stroke="none" font-weight="700">TS</text>',
 'react': '<ellipse cx="16" cy="16" rx="15" ry="6"/><ellipse cx="16" cy="16" rx="15" ry="6" transform="rotate(60 16 16)"/><ellipse cx="16" cy="16" rx="15" ry="6" transform="rotate(120 16 16)"/><circle cx="16" cy="16" r="2" fill="currentColor" stroke="none"/>',
 'fastapi': '<circle cx="16" cy="16" r="14" fill="#269f92" stroke="none"/><path d="m18 5-10 13h7l-1 9 10-14h-7Z" fill="white" stroke="none"/>',
 'sql': '<ellipse cx="16" cy="6" rx="11" ry="4"/><path d="M5 6v20c0 6 22 6 22 0V6M5 16c0 6 22 6 22 0"/>',
 'portfolio': '<path d="M18 3h11v11M29 3 14 18M14 7H5v22h22v-9"/>',
 'github': '<path d="M16 2a14 14 0 0 0-4 27v-5c-4 1-5-2-5-2-1-2-2-2-2-2 3-1 3 2 7 1-4-1-6-3-6-7 0-2 1-4 2-5-1-2 0-4 0-4 3 0 5 2 5 2 2-1 5-1 7 0 0 0 2-2 5-2 0 0 1 2 0 4 1 1 2 3 2 5 0 4-2 6-6 7 1 1 1 2 1 3v5A14 14 0 0 0 16 2Z" fill="currentColor" stroke="none"/>',
 'contact': '<rect x="2" y="6" width="28" height="21" rx="3"/><path d="m3 8 13 10L29 8"/>',
}
def icon(name,x,y,size,color):
 return f'<g transform="translate({x} {y}) scale({size/32})" color="{color}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>'
def svg(name,theme,w,h,title,body):
 c=THEMES[theme]
 content=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><defs><linearGradient id="surface" x2="1" y2="1"><stop stop-color="{c['bg']}"/><stop offset="1" stop-color="{c['end']}"/></linearGradient></defs><g font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Arial,sans-serif">{body}</g></svg>'''
 (ROOT/f'{name}-{theme}.svg').write_text(content+'\n')
for theme,c in THEMES.items():
 for name in ['code','rocket','link']:
  svg('section-'+name,theme,32,32,'',icon(name,1,1,30,c['accent']))
 # Illustration: original layered glass-like code tiles, without filters or external content.
 body=f'''<defs><linearGradient id="tile" x2="1" y2="1"><stop stop-color="#436ed2"/><stop offset="1" stop-color="#101d39"/></linearGradient><radialGradient id="glow"><stop stop-color="#3569c8" stop-opacity=".25"/><stop offset="1" stop-color="#3569c8" stop-opacity="0"/></radialGradient></defs><ellipse cx="132" cy="137" rx="130" ry="126" fill="url(#glow)"/><path d="m82 106 113 18q12 2 9 16l-21 86q-3 11-15 8L62 207Z" fill="{c['bg']}" stroke="{c['border']}"/><path d="m64 63 122 17q13 2 10 17l-21 94q-3 12-16 9L49 177Z" fill="url(#tile)" stroke="#4568b2"/><path d="m39 33 107-27q17-4 16 14l-9 112q-1 14-15 18l-108 27q-17 4-15-13L27 50q1-13 12-17Z" fill="url(#tile)" stroke="#87abff" stroke-width="1.5"/><g fill="none" stroke="#a9c5ff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="m66 68-17 20 14 12m52-45 15 13-18 20M98 51 80 112"/></g>'''
 svg('code',theme,240,250,'Layered blue code tiles',body)
 cards=[('focus','Focus',['Java · SQL','Backend Engineering']),('stack','Experience with',['Python · TypeScript','React · FastAPI']),('work','Open to',['Internships','Trainee & Junior Roles'])]
 for name,title,lines in cards:
  body=f'<rect x=".75" y=".75" width="248.5" height="114.5" rx="12" fill="url(#surface)" stroke="{c["border"]}" stroke-width="1.5"/>'+icon(name,18,22,30,c['accent'])+f'<text x="62" y="37" font-size="17" font-weight="650" fill="{c["blue"]}">{title}</text>'
  for i,line in enumerate(lines): body+=f'<text x="62" y="{65+i*22}" font-size="15" fill="{c["text"]}">{escape(line)}</text>'
  svg('card-'+name,theme,250,116,title+': '+', '.join(lines),body)
 for name,label,color in [('java','Java','#d26653'),('python','Python',c['accent']),('typescript','TypeScript',c['accent']),('react','React','#48a9c0' if theme=='light' else '#79d3e9'),('fastapi','FastAPI',c['accent']),('sql','SQL',c['accent'])]:
  w=132 if name=='typescript' else 112
  body=f'<rect x=".5" y=".5" width="{w-1}" height="43" rx="10" fill="url(#surface)" stroke="{c["border"]}"/>'+icon(name,11,10,25,color)+f'<text x="44" y="28" font-size="14" fill="{c["text"]}">{label}</text>'
  svg('tech-'+name,theme,w,44,label,body)
 for name,label in [('portfolio','Portfolio'),('github','GitHub'),('contact','Contact')]:
  primary=name=='portfolio'
  fill='#2d5fc5' if primary else 'url(#surface)';color='#ffffff' if primary else c['text'];stroke='#537fe0' if primary else c['border']
  body=f'<rect x=".5" y=".5" width="179" height="47" rx="10" fill="{fill}" stroke="{stroke}"/>'+icon(name,24,12,24,color)+f'<text x="62" y="30" font-size="15" font-weight="600" fill="{color}">{label}</text>'
  svg('link-'+name,theme,180,48,label,body)

# Compact cards are selected by a width-only <picture> source. GitHub rewrites
# theme media conditions, so combining width and theme in one source is unsafe.
# Embedded SVG media follows the embedding element's color-scheme, including
# an explicitly selected GitHub theme that differs from the operating system.
compact_css = ':root{' + ';'.join(f'--card-{key}:{value}' for key,value in THEMES['light'].items()) + '}@media(prefers-color-scheme:dark){:root{' + ';'.join(f'--card-{key}:{value}' for key,value in THEMES['dark'].items()) + '}}'
for name,title,lines in cards:
 body = '<style>' + compact_css + '</style><defs><linearGradient id="compact-surface" x2="1" y2="1"><stop stop-color="var(--card-bg)"/><stop offset="1" stop-color="var(--card-end)"/></linearGradient></defs>'
 body += '<rect x=".75" y=".75" width="248.5" height="92.5" rx="12" fill="url(#compact-surface)" stroke="var(--card-border)" stroke-width="1.5"/>'
 body += icon(name,18,16,30,'var(--card-accent)')
 body += f'<text x="62" y="30" font-size="17" font-weight="650" fill="var(--card-blue)">{title}</text>'
 for i,line in enumerate(lines):
  body += f'<text x="62" y="{54+i*21}" font-size="15" fill="var(--card-text)">{escape(line)}</text>'
 svg('card-'+name+'-compact','light',250,94,title+': '+', '.join(lines),body)
 generated = ROOT / ('card-'+name+'-compact-light.svg')
 generated.replace(ROOT / ('card-'+name+'-compact.svg'))

print('Generated',len(list(ROOT.glob('*.svg'))),'original self-contained SVGs')
