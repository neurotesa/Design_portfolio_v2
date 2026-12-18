"""Favicon, language switch on case pages, and the Russian copy of the site in /ru/."""
import re, os, json, sys
sys.path.insert(0, '/home/claude/ru')
import ru_dict

PAGES = ['index', 'about', 'bitlime', 'atria', 'lenovo', 'uula', 'akiva', 'skyro', 'sber']
CASEPAGES = ['bitlime', 'atria', 'lenovo', 'uula', 'akiva', 'sber']

FAV = ('<link rel="icon" href="assets/favicon.ico" sizes="any">'
       '<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">'
       '<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">')

LSW_CSS = ("<style>.lsw{display:inline-flex;gap:2px;padding:3px;border-radius:999px;border:1px solid rgba(255,255,255,.14);"
           "background:rgba(255,255,255,.04);font:600 12px 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.02em;vertical-align:middle}"
           ".lsw span,.lsw a{padding:6px 10px;border-radius:999px;color:#8A8983 !important;text-decoration:none;line-height:1}"
           ".lsw a:hover{color:#F2F1EC !important}.lsw .on{background:#F2F1EC;color:#111 !important}"
           "@media (max-width:760px){.lswrap ~ *{display:none !important}}</style>")


MAILBOX = """<style>
#mailbox{position:fixed;inset:0;z-index:1100;background:rgba(7,8,12,.72);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);display:none;align-items:center;justify-content:center;padding:20px}
#mailbox.on{display:flex;animation:lbIn .2s ease}
#mailbox .card{position:relative;width:min(440px,100%);box-sizing:border-box;background:#14151B;border:1px solid rgba(255,255,255,.1);border-radius:24px;padding:28px;color:#F2F1EC;font-family:'Archivo',system-ui,sans-serif;box-shadow:0 30px 80px rgba(0,0,0,.5)}
#mailbox .lab{font:400 11px 'JetBrains Mono',monospace;text-transform:uppercase;letter-spacing:.04em;color:#8A8983}
#mailbox .addr{font-size:clamp(18px,5vw,24px);font-weight:600;letter-spacing:-.02em;margin:10px 0 22px;word-break:break-all;user-select:all}
#mailbox .row{display:flex;gap:8px;flex-wrap:wrap}
#mailbox .row > *{height:44px;padding:0 18px;border-radius:999px;border:0;display:inline-flex;align-items:center;font:600 14px 'Archivo',system-ui,sans-serif;cursor:pointer;text-decoration:none}
#mailbox .cp{background:#C8F04B;color:#111}
#mailbox .cp .t2{display:none}#mailbox .cp.done .t1{display:none}#mailbox .cp.done .t2{display:inline}
#mailbox .open{background:rgba(255,255,255,.08);color:#F2F1EC}
#mailbox .x{position:absolute;top:14px;right:14px;width:36px;height:36px;border-radius:50%;border:0;background:rgba(255,255,255,.08);color:#F2F1EC;font-size:22px;line-height:1;cursor:pointer}
</style>
<div id="mailbox" role="dialog" aria-modal="true" aria-label="Email"><div class="card"><button class="x" type="button" aria-label="Close">&times;</button>
<div class="lab">Email</div><div class="addr">volkova.workpost@gmail.com</div>
<div class="row"><button class="cp" type="button"><span class="t1">Copy</span><span class="t2">Copied</span></button><a class="open" href="mailto:volkova.workpost@gmail.com">Open mail app</a></div></div></div>
<script>
(function(){var m=document.getElementById('mailbox'),b=document.getElementById('mailbtn');if(!m||!b)return;
var cp=m.querySelector('.cp'),ad=m.querySelector('.addr').textContent;
function close(){m.classList.remove('on');cp.classList.remove('done');}
b.addEventListener('click',function(e){e.preventDefault();m.classList.add('on');});
m.addEventListener('click',function(e){if(e.target===m||e.target.closest('.x'))close();});
document.addEventListener('keydown',function(e){if(e.key==='Escape')close();});
cp.addEventListener('click',function(){
 function ok(){cp.classList.add('done');setTimeout(function(){cp.classList.remove('done');},1800);}
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(ad).then(ok,fallback);}else fallback();
 function fallback(){var r=document.createRange();r.selectNodeContents(m.querySelector('.addr'));var s=getSelection();s.removeAllRanges();s.addRange(r);try{document.execCommand('copy');ok();}catch(e){}}
});})();
</script>"""


def lsw_en(page):
    return f'<div class="lsw" data-page="{page}"><span class="on">EN</span><a href="ru/{page}">RU</a></div>'


def lsw_ru(page):
    return f'<div class="lsw" data-page="{page}"><a href="../{page}">EN</a><span class="on">RU</span></div>'


def keyframes(words, name='heroType'):
    """Same rhythm as the English typer: type, hold, erase, short pause."""
    TY, HOLD, DEL, PAUSE = 0.13, 1.73, 0.07, 0.42
    steps, t = [], 0.0
    for w in words:
        for i in range(1, len(w) + 1):
            steps.append((t, w[:i])); t += TY
        t += HOLD - TY
        for i in range(len(w) - 1, -1, -1):
            steps.append((t, w[:i])); t += DEL
        t += PAUSE
    total = t
    body = ''.join('%.2f%%{content:"%s"}' % (100 * a / total, s) for a, s in steps) + '100%{content:""}'
    return '@keyframes %s{%s}' % (name, body), total


def merged():
    src = json.load(open('/home/claude/ru/src.json'))
    d = dict(ru_dict.NAV)
    d.update(json.load(open('/home/claude/ru/sber_ru.json')))
    for p, vals in ru_dict.PAGES.items():
        for en, ru in zip(src[p], vals):
            if ru is not None:
                d[en] = ru
    return d


SPLIT_SCRIPTS = re.compile(r'(<script\b[\s\S]*?</script>|<style\b[\s\S]*?</style>)', re.I)
ENT = re.compile(r'(&[a-zA-Z#0-9]+;|&)')


def tr_text(html, D):
    def node(m):
        raw = m.group(1)
        st = raw.strip()
        if not st:
            return m.group(0)
        if st in D:
            return '>' + raw.replace(st, D[st]) + '<'
        parts = ENT.split(raw)
        if len(parts) > 1:
            out = []
            for p in parts:
                ps = p.strip()
                out.append(p.replace(ps, D[ps]) if ps and ps in D else p)
            return '>' + ''.join(out) + '<'
        return m.group(0)
    chunks = SPLIT_SCRIPTS.split(html)
    for i in range(0, len(chunks), 2):
        chunks[i] = re.sub(r'>([^<]+)<', node, chunks[i])
    return ''.join(chunks)


def run(OUT):
    D = merged()
    # ---- English pages: favicon + language switch on case pages
    for p in PAGES:
        f = OUT + p + '.html'
        s = open(f, encoding='utf-8').read()
        if 'favicon.ico' not in s:
            s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + FAV, 1)
            if 'favicon.ico' not in s:
                s = re.sub(r'(<head[^>]*>)', r'\1\n' + FAV, s, 1)
        if p in CASEPAGES and 'class="lsw"' not in s:
            s = re.sub(r'(<a href="index.html"[^>]*>All cases</a>)',
                       lambda m: '<span class="lswrap" style="display:inline-flex;align-items:center;gap:16px">' + m.group(1) + lsw_en(p + '.html') + '</span>', s, 1)
            s = s.replace('</head>', LSW_CSS + '\n</head>', 1)
        # the home page's top bar, fixed, on every case page; it carries the language switch, so the one in the hero goes
        if p in CASEPAGES and 'class="gnav"' not in s:
            from shell import NAV_CSS, nav_html, NAV_JS
            s = s.replace('</head>', '<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&display=swap" rel="stylesheet">\n<style>' + NAV_CSS + '\nbody{padding-top:64px}\n.lswrap{display:none !important}\n</style>\n</head>', 1)
            s = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + '\n' + nav_html(page=p + '.html'), s, 1)
            s = s.replace('</body>', NAV_JS + '\n</body>', 1)
        open(f, 'w', encoding='utf-8').write(s)

    # ---- Atria: build-your-own-chart page
    f = OUT + 'atria.html'
    t = open(f, encoding='utf-8').read()
    for a_, b_ in [('<a href="#" class="pill pri">Try the live demo</a>', '<a href="atria-try.html" class="pill pri">Build your own chart</a>'),
                   ('<a href="#" class="pill pri">Open Atria</a>', '<a href="atria-try.html" class="pill pri">Build your chart</a>'),
                   ('>See it live<', '>Try it on your own chart<'),
                   ('<a href="#" class="pill sec">GitHub</a>', '<a href="https://github.com/siavolkova/atria" target="_blank" rel="noopener" class="pill sec">GitHub</a>'),
                   ('>The demo runs on a fictional birth chart.<', '>Enter a birth date, time and city. The chart is calculated in your browser: nothing is sent or stored. English and Russian.<')]:
        t = t.replace(a_, b_)
    open(f, 'w', encoding='utf-8').write(t)

    # ---- Bitlime: live prototype, Storybook, repo; stack chips match the real build
    f = OUT + 'bitlime.html'
    t = open(f, encoding='utf-8').read()
    B = 'https://siavolkova.github.io/Bitlime/'
    # Storybook is being redone: the pill says "In progress" on tap instead of opening it
    t = re.sub(r'<a href="#"( class="pill"[^>]*)>Storybook</a>',
               lambda m: '<button type="button"' + m.group(1).replace('class="pill"', 'class="pill soon"')[:-1] + ';cursor:pointer;font:inherit"><span class="soon-a">Storybook</span><span class="soon-b" hidden>In progress</span></button>', t)
    t = t.replace('</body>', '<script>document.querySelectorAll(".soon").forEach(function(b){b.addEventListener("click",function(){var a=b.querySelector(".soon-a"),c=b.querySelector(".soon-b");a.hidden=true;c.hidden=false;clearTimeout(b._t);b._t=setTimeout(function(){a.hidden=false;c.hidden=true},1800)})})</script>\n</body>', 1)
    t = t.replace('documented in Storybook.</p>', 'a Storybook for them is in progress.</p>')
    for lbl, url in [('Open live app', B), ('GitHub', 'https://github.com/siavolkova/Bitlime')]:
        t = re.sub(r'<a href="#"( class="pill"[^>]*)>' + lbl + '</a>', lambda m: f'<a href="{url}" target="_blank" rel="noopener"{m.group(1)}>{lbl}</a>', t)
    t = t.replace('>Next.js</span>', '>Vite</span>').replace('>Radix UI</span>', '>Lucide</span>').replace('>Vercel</span>', '>GitHub Pages</span>')
    open(f, 'w', encoding='utf-8').write(t)

    # ---- Big "open the prototype" button on cases that have one; first screen fits the viewport
    ARROW = '<span class="pc-ar"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
    def cta(href, label, sub, bg, fg, ext=False, ac=None):
        tgt = ' target="_blank" rel="noopener"' if ext else ''
        return f'<a class="proto-cta" href="{href}"{tgt} style="background:{bg};color:{fg}"><b>{label}</b></a>'
    PC_CSS = ('<style>.proto-cta{display:inline-flex;align-items:center;justify-content:center;text-align:center;padding:13px 32px 15px;border-radius:999px;'
              'text-decoration:none;box-shadow:0 20px 60px rgba(0,0,0,.35);transition:transform .2s}'
              '.proto-cta:hover{transform:translateY(-2px) scale(1.015)}'
              '.proto-cta b{font-size:24px;font-weight:500;line-height:1;letter-spacing:-.02em}'
              '@media (max-width:600px){.proto-cta{padding:12px 22px 14px}.proto-cta b{font-size:17px;white-space:nowrap}}</style>')

    # Atria: shorter top, big button to the chart builder, screenshot fits the viewport
    f = OUT + 'atria.html'
    t = open(f, encoding='utf-8').read()
    t = t.replace('<section style="position:relative;padding-top:clamp(30px,calc(17vw - 40px),200px);display:flex;flex-direction:column;align-items:center;text-align:center;gap:24px">',
                  '<section style="position:relative;padding-top:clamp(24px,5svh,64px);display:flex;flex-direction:column;align-items:center;text-align:center;gap:20px">', 1)
    t = t.replace('<h1 class="h" style="font-size:clamp(40px,6vw,88px)">A natal chart,', '<h1 class="h" style="font-size:clamp(36px,min(5.4vw,8svh),80px)">A natal chart,', 1)
    t = t.replace('<a href="atria-try.html" class="pill pri">Build your own chart</a>', cta('atria-try.html', 'Build your own chart', 'Runs in the browser · EN / RU', 'linear-gradient(135deg,#8C86F0,#5A6CF0)', '#FFFFFF', ac='#5A6CF0'), 1)
    t = t.replace('<div class="card" style="margin-top:32px;width:100%;overflow:hidden;padding:0;border-radius:20px">', '<div class="card" style="margin-top:12px;width:100%;overflow:hidden;padding:0;border-radius:20px;height:max(300px,calc(100svh - 470px))">', 1)
    t = t.replace('</head>', PC_CSS + '<style>section .card>img:first-child{width:100%;height:100%;object-fit:cover;object-position:top}</style>\n</head>', 1)
    open(f, 'w', encoding='utf-8').write(t)

    # Skyro: two big buttons above the landing embed
    f = OUT + 'skyro.html'
    t = open(f, encoding='utf-8').read()
    t = t.replace('<iframe class="land-embed" src="skyro-landing.html"',
                  '<div class="pc-row">' + cta('skyro-prototype.html', 'Open interactive prototype', 'Onboarding form · mobile', '#4ADE80', '#0B0C10') +
                  cta('skyro-landing.html', 'Open the landing', 'Live page · desktop and mobile', 'rgba(255,255,255,.08)', '#F2F3F7', ac='#0B0C10') + '</div>\n    <iframe class="land-embed" src="skyro-landing.html"', 1)
    t = t.replace('</head>', PC_CSS + '<style>.pc-row{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}.landing-intro{padding-top:40px}</style>\n</head>', 1)
    open(f, 'w', encoding='utf-8').write(t)

    # ---- CV download
    CVA = 'href="assets/Anastasia_Volkova_CV.pdf" download="Anastasia_Volkova_CV.pdf"'
    for p in ('index', 'about'):
        f = OUT + p + '.html'
        t = open(f, encoding='utf-8').read()
        t = t.replace('<a class="btn" href="#">Download CV</a>', f'<a class="btn" {CVA}>Download CV</a>')
        t = t.replace('<a href="#" class="lnk">Download CV</a>', f'<a {CVA} class="lnk">Download CV</a>')
        t = t.replace('<a href="#" class="lnk">CV</a>', f'<a {CVA} class="lnk">CV</a>')
        open(f, 'w', encoding='utf-8').write(t)

    # ---- contact links + email pop-up on About
    f = OUT + 'about.html'
    a = open(f, encoding='utf-8').read()
    a = a.replace('<a href="mailto:volkova.workpost@gmail.com" class="lnk code">Email</a>',
                  '<a href="mailto:volkova.workpost@gmail.com" class="lnk code" id="mailbtn">Email</a>')
    a = a.replace('<a href="#" class="lnk">Telegram</a>', '<a href="https://t.me/siavolkova" target="_blank" rel="noopener" class="lnk">Telegram</a>')
    a = a.replace('<a href="#" class="lnk">LinkedIn</a>', '<a href="https://www.linkedin.com/in/siavolkova/" target="_blank" rel="noopener" class="lnk">LinkedIn</a>')
    a = a.replace('<a href="#" class="lnk">GitHub</a>', '<a href="https://github.com/siavolkova" target="_blank" rel="noopener" class="lnk">GitHub</a>')
    if 'id="mailbox"' not in a:
        a = a.replace('</body>', MAILBOX + '\n</body>', 1)
    open(f, 'w', encoding='utf-8').write(a)

    # ---- Russian copy
    R = OUT + 'ru/'
    os.makedirs(R, exist_ok=True)
    kf_ru, dur = keyframes(['пишет код', 'строит системы', 'делает моушен'])
    for p in PAGES:
        s = open(OUT + p + '.html', encoding='utf-8').read()
        s = s.replace('<html lang="en">', '<html lang="ru">', 1)
        s = s.replace(lsw_en(p + '.html'), lsw_ru(p + '.html'))
        # paths one level up
        s = re.sub(r'''(["'(`])assets/''', r'\1../assets/', s)
        s = re.sub(r'''(["'])(skyro-(?:landing|prototype|uikit|calculator)\.html|atria-try\.html)''', r'\1../\2', s)
        # Archivo has no Cyrillic: Onest instead
        s = re.sub(r'family=Archivo:wght@[0-9;]+', 'family=Onest:wght@400;500;600;700;800;900', s)
        s = s.replace("'Archivo'", "'Onest'")
        if p == 'index':
            s = re.sub(r'<h1>Product designer<br><span style="white-space:nowrap">who ships ',
                       '<h1>Дизайнер, который<br><span style="white-space:nowrap">', s, 1)
            s = s.replace('</head>', '<style>#hero h1{font-size:54px}@media (max-width:760px){#hero h1{font-size:clamp(22px,7.2vw,30px)}}</style>\n</head>', 1)
            s = re.sub(r'@keyframes heroType\{.*?\}\}', kf_ru, s, 1, flags=re.S)
            s = re.sub(r'animation:heroType [0-9.]+s', 'animation:heroType %.2fs' % dur, s)
            s = s.replace('.typer::before{content:"code"', '.typer::before{content:"пишет код"')
            # captions inside the tile data
            m = re.search(r'const TILES = (\[.*?\]);', s)
            tiles = json.loads(m.group(1))
            for t in tiles:
                t['t'] = D.get(t['t'], t['t'])
            s = s[:m.start(1)] + json.dumps(tiles, ensure_ascii=False) + s[m.end(1):]
            s = s.replace("'Case soon'", "'Кейс скоро'").replace('alt="${t.c} cover"', 'alt="${t.c}, обложка"')
            s = s.replace('aria-label="Case wall: drag to explore"', 'aria-label="Стена кейсов: потяните, чтобы смотреть"')
        if p == 'skyro':
            s = s.replace("applyLang('en');", "applyLang('ru');")
        s = tr_text(s, D)
        open(R + p + '.html', 'w', encoding='utf-8').write(s)
    print('ru built')


def favicons(OUT):
    """Every page of the site gets the site's favicon, child pages included (prototypes, builders, RU copies)."""
    for root, dirs, files in os.walk(OUT):
        dirs[:] = [d for d in dirs if d not in ('build', 'assets', '.git', 'node_modules')]
        for fn in files:
            if not fn.endswith('.html'):
                continue
            f = os.path.join(root, fn)
            s = open(f, encoding='utf-8').read()
            if 'favicon' in s:
                continue
            rel = os.path.relpath(root, OUT)
            pre = '' if rel == '.' else '../' * (rel.count(os.sep) + 1)
            fav = FAV.replace('href="assets/', 'href="' + pre + 'assets/')
            s2 = re.sub(r'(<head[^>]*>)', lambda m: m.group(1) + '\n' + fav, s, 1)
            if s2 != s:
                open(f, 'w', encoding='utf-8').write(s2)
                print('favicon +', os.path.relpath(f, OUT))
