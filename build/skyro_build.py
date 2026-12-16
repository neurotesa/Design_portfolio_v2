import re,sys
sys.path.insert(0,'/home/claude/deploy')
from shell import NAV_CSS, nav_html, NAV_JS
def build(out):
    s=open('/home/claude/design_portfolio_v2/build/skyro-case.html',encoding='utf-8').read()
    s=re.sub(r'--font-display:[^;]*;',"--font-display:'Onest',sans-serif;",s)
    s=re.sub(r'--font-body:[^;]*;',"--font-body:'Onest',sans-serif;",s)
    s=s.replace('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Inter:wght@400;500;600&display=swap','https://fonts.googleapis.com/css2?family=Onest:wght@300;400;500;600;700&family=Archivo:wght@500;800&family=JetBrains+Mono:wght@400&display=swap')
    i=s.find('<header class="nav">'); j=s.find('</header>',i)+9
    nav=nav_html(page='skyro.html')
    s=s[:i]+nav+s[j:]
    st_i=s.find('<style>'); st_j=s.find('</style>',st_i); st=s[st_i:st_j]
    def fix(m):
        r=m.group(0)
        if 'var(--font-display)' in r:
            r=re.sub(r'font-weight:\s*(600|700|800)','font-weight:500',r)
            r=re.sub(r'letter-spacing:\s*-?0\.0[0-3]\d*em','letter-spacing:-0.04em',r)
        return r
    s=s[:st_i]+re.sub(r'[^{}]+\{[^}]*\}',fix,st)+s[st_j:]
    s=s.replace('</style>',NAV_CSS+'\nbody{padding-top:64px}\n.gnav .lang-switch{margin-right:4px}\n</style>',1)
    s=s.replace('</body>',NAV_JS+'\n</body>')
    open(out,'w',encoding='utf-8').write(s)
