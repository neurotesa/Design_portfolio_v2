"""Shared nav for the field home page and the About page."""

CASES = [
    ("Bitlime", "bitlime.html", "Crypto · Mobile · Code"),
    ("Spedia", None, "EdTech · Audit · Redesign"),
    ("Lenovo", "lenovo.html", "E-commerce · Web"),
    ("Sber", "sber.html", "Fintech · Brokerage app"),
    ("Atria", "atria.html", "Pet project · Web · Code"),
    ("UULA", "uula.html", "EdTech · 3D · Motion"),
    ("Skyro", "skyro.html", "Fintech · Onboarding"),
    ("Akiva", "akiva.html", "AI tool · n8n"),
]

PROTOS = [
    ("Atria", "atria-try.html", "Chart builder · HTML · CSS · JavaScript"),
    ("Bitlime", "https://siavolkova.github.io/Bitlime/", "Crypto app · React · TypeScript · Tailwind"),
    ("Sber", "sber-prototype.html", "Brokerage app · HTML · CSS · JavaScript"),
    ("Skyro", "skyro-prototype.html", "Onboarding form · HTML · CSS · JavaScript"),
]

NAV_CSS = """
.gnav{position:fixed;top:0;left:0;right:0;height:64px;display:flex;align-items:center;justify-content:space-between;padding:0 28px;z-index:50;background:rgba(10,10,12,.55);backdrop-filter:blur(18px) saturate(1.4);-webkit-backdrop-filter:blur(18px) saturate(1.4);border-bottom:1px solid rgba(255,255,255,.08);font-family:'Archivo',system-ui,sans-serif;box-sizing:border-box}
.gnav .me{font-weight:800;letter-spacing:-.02em;font-size:18px;color:#F2F1EC;text-decoration:none}
.gnav .links{display:flex;gap:4px;align-items:center}
.gnav .links > a,.gnav .dd > button{color:#F2F1EC;text-decoration:none;font:500 14px 'Archivo',sans-serif;padding:8px 14px;border-radius:999px;background:none;border:0;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.gnav .links > a:hover,.gnav .dd > button:hover,.gnav .dd.open > button{background:rgba(255,255,255,.08)}
.gnav .links > a.cta{background:#C8F04B;color:#111}
.gnav .dd{position:relative}
.gnav .dd > button svg{transition:transform .2s ease}
.gnav .dd.open > button svg{transform:rotate(180deg)}
.gnav .menu{position:absolute;top:calc(100% + 10px);left:-8px;width:max-content;min-width:340px;max-width:calc(100vw - 40px);background:rgba(20,21,27,.97);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border:1px solid rgba(255,255,255,.1);color:#F2F1EC;border-radius:20px;padding:10px;box-shadow:0 30px 80px rgba(0,0,0,.3);opacity:0;transform:translateY(-6px);pointer-events:none;transition:.2s}
.gnav .dd.open .menu{opacity:1;transform:none;pointer-events:auto}
.gnav .menu a,.gnav .menu span.soon{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:10px 12px;border-radius:12px;color:#F2F1EC;text-decoration:none}
.gnav .menu a:hover{background:rgba(242,241,236,.08)}
.gnav .menu b{font-size:18px;font-weight:800;letter-spacing:-.02em}
.gnav .menu i{font:normal 10px 'JetBrains Mono',monospace;text-transform:uppercase;letter-spacing:.02em;color:#8A8983;text-align:right;white-space:nowrap}
.gnav .menu span.soon{opacity:.45}
.gnav .burger{display:none;width:44px;height:44px;border-radius:999px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);align-items:center;justify-content:center;cursor:pointer}
.msheet{position:fixed;inset:64px 0 0 0;z-index:49;background:rgba(10,10,12,.96);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);padding:20px 20px 40px;overflow:auto;display:none;font-family:'Archivo',system-ui,sans-serif;color:#F2F1EC;box-sizing:border-box}
.msheet.open{display:block}
.msheet .grp{font:400 11px 'JetBrains Mono',monospace;text-transform:uppercase;letter-spacing:.04em;color:#8A8983;margin:8px 0 6px}
.msheet a,.msheet span.soon{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:13px 0;border-bottom:1px solid rgba(255,255,255,.08);color:#F2F1EC;text-decoration:none}
.msheet b{font-size:24px;font-weight:800;letter-spacing:-.02em}
.msheet i{font:normal 10px 'JetBrains Mono',monospace;text-transform:uppercase;color:#8A8983;text-align:right;white-space:nowrap}
.msheet span.soon{opacity:.45}
.msheet .row{display:flex;gap:8px;margin-top:24px;flex-wrap:wrap}
.msheet .row a{border:0;padding:0 18px;height:44px;border-radius:999px;align-items:center;background:rgba(255,255,255,.08);font-size:15px;font-weight:600}
.msheet .row a.cta{background:#C8F04B;color:#111}
.gnav .rgt{display:flex;align-items:center;gap:8px}
.lsw{display:inline-flex;gap:2px;padding:3px;border-radius:999px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.04);font:600 12px 'JetBrains Mono',monospace;letter-spacing:.02em}
.lsw span,.lsw a{padding:6px 10px;border-radius:999px;color:#8A8983;text-decoration:none;line-height:1}
.lsw a:hover{color:#F2F1EC}
.lsw .on{background:#F2F1EC;color:#111}
@media (max-width:760px){.gnav{padding:0 16px}.gnav .links{display:none}.gnav .burger{display:inline-flex}.gnav .me{font-size:17px}}
"""


def lsw(page):
    return f'<div class="lsw" data-page="{page}"><span class="on">EN</span><a href="ru/{page}">RU</a></div>'


def _items(lst):
    out = []
    for name, href, tags in lst:
        if href:
            out.append(f'<a href="{href}"><b>{name}</b><i>{tags}</i></a>')
        else:
            out.append(f'<span class="soon"><b>{name}</b><i>Soon</i></span>')
    return out


def nav_html(about_href="about.html", page="index.html"):
    items = _items(CASES)
    protos = _items(PROTOS)
    chev = '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M6 9l6 6 6-6" stroke="#F2F1EC" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
    return (
        '<nav class="gnav">'
        '<a class="me" href="index.html">Anastasia Volkova</a>'
        '<div class="links">'
        '<div class="dd"><button type="button" aria-expanded="false">Cases'
        '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M6 9l6 6 6-6" stroke="#F2F1EC" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button>'
        f'<div class="menu">{"".join(items)}</div></div>'
        f'<div class="dd"><button type="button" aria-expanded="false">Prototypes{chev}</button>'
        f'<div class="menu">{"".join(protos)}</div></div>'
        f'<a href="{about_href}#about">About</a>'
        f'<a href="{about_href}#experience">Experience</a>'
        f'<a href="{about_href}#contact" class="cta">Contact</a>'
        '</div>'
        '<div class="rgt">' + lsw(page) +
        '<button class="burger" type="button" aria-label="Menu" aria-expanded="false">'
        '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 8h16M4 16h16" stroke="#F2F1EC" stroke-width="2" stroke-linecap="round"/></svg></button></div>'
        '</nav>'
        '<div class="msheet" aria-label="Menu"><div class="grp">Cases</div>'
        + "".join(items) + '<div class="grp" style="margin-top:22px">Prototypes</div>' + "".join(protos) +
        f'<div class="row"><a href="{about_href}#about">About</a><a href="{about_href}#experience">Experience</a><a href="{about_href}#contact" class="cta">Contact</a></div></div>'
    )


NAV_JS = """<script>
(function(){var dds=[].slice.call(document.querySelectorAll('.gnav .dd'));
function closeAll(x){dds.forEach(function(d){if(d!==x){d.classList.remove('open');d.querySelector('button').setAttribute('aria-expanded','false');}});}
dds.forEach(function(dd){var b=dd.querySelector('button');
b.addEventListener('click',function(e){e.stopPropagation();closeAll(dd);var o=dd.classList.toggle('open');b.setAttribute('aria-expanded',o);});});
document.addEventListener('click',function(e){if(!e.target.closest('.gnav .dd'))closeAll(null);});
document.addEventListener('keydown',function(e){if(e.key==='Escape')closeAll(null);});
var bg=document.querySelector('.gnav .burger'),sh=document.querySelector('.msheet');
if(bg&&sh){bg.addEventListener('click',function(){var o=sh.classList.toggle('open');bg.setAttribute('aria-expanded',o);});
sh.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){sh.classList.remove('open');bg.setAttribute('aria-expanded','false');});});}})();
</script>"""
