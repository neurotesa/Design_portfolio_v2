"""skyro-prototype.html: one page with the merchant onboarding form and the SkyroCredit calculator,
with a guide on the left that explains each screen (same idea as the Bitlime prototype)."""
import re

SRC = '/home/claude/design_portfolio_v2/build/'
OUT = '/home/claude/design_portfolio_v2/skyro-prototype.html'

form = open(SRC + 'skyro-form-src.html', encoding='utf-8').read()
calc = open(SRC + 'skyro-calc-src.html', encoding='utf-8').read()

f_css = re.search(r'<style>([\s\S]*?)</style>', form).group(1)
f_body = re.search(r'<div class="skyro-stage">([\s\S]*?)</div>\s*<script>', form).group(1)
f_js = re.search(r'<script>([\s\S]*?)</script>', form).group(1)
f_body = f_body.replace('<p class="sk-hint" id="skHint">Choose an option, then tap “Let’s go!” — or use ‹ ›.</p>', '<p class="sk-hint" id="skHint">Choose an option on the screen, then tap “Let’s go!”</p>')

c_css = re.search(r'<style>([\s\S]*?)</style>', calc).group(1)
c_grid = re.search(r'(<div class="skycalc-grid">[\s\S]*?)\n</div>\s*<script>', calc).group(1)
c_js = re.search(r'<script>([\s\S]*?)</script>', calc).group(1)
c_js = re.sub(r'\s*// --- report height to parent[\s\S]*?setTimeout\(postHeight,300\);', '', c_js)


def scope(css, pre):
    out = []
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}|(@media[^{]+)\{((?:[^{}]*\{[^{}]*\})*)\s*\}', css):
        if m.group(3):
            out.append(m.group(3) + '{' + scope(m.group(4), pre) + '}')
            continue
        sels = [s.strip() for s in m.group(1).split(',')]
        sels = [s if s.startswith('.skycalc') else pre + ' ' + s for s in sels if s]
        out.append(','.join(sels) + '{' + m.group(2) + '}')
    return '\n'.join(out)


c_css = re.sub(r'/\*.*?\*/', '', c_css)
c_css = scope(c_css, '.skycalc')
# the page provides the background and the title
c_css = c_css.replace('background:#0A0A0B;', 'background:none;').replace('padding:48px 20px;', 'padding:0;')

# markers on the calculator
marks = [
    ('<div class="amount-row">', 1), ('<div class="toggle" role="tablist">', 2), ('<div class="rows" id="rows">', 3),
    ('<div class="phone-field">', 4), ('<p class="safe">', 5),
]
for tag, n in marks:
    c_grid = c_grid.replace(tag, tag[:-1] + f' data-mk="{n}">', 1)
c_grid = c_grid.replace('<p class="safe" data-mk="5">🛡 ', '<p class="safe" data-mk="5">')

STEPS = [
    ('1', 'Role', 'Skyro employee or merchant: one tap decides the wording and fields of the whole flow.'),
    ('2', 'About you', 'An employee is asked for the BD manager, team and endorsement source. A merchant gets the same step in plain words, without internal fields.'),
    ('3', 'Your store', 'The business type drives the form: sole proprietor, corporation or partnership. The next two steps show only what applies to it.'),
    ('4', 'Almost there', 'Last details about the business. One column, every field full width; the date opens the phone’s own picker.'),
    ('5', 'Representative', 'The owner for a sole proprietor, an authorised representative for a corporation or partnership. Different labels and documents for each.'),
    ('6', 'Documents', 'Every document has its own slot with an “Attach files” button that opens the camera or files. Before, files dropped into the wrong section were a top reason for rejection.'),
    ('7', 'Agreements', 'The template to download sits right next to the slot for the signed copy, so nobody hunts for the PMA in an email.'),
    ('8', 'Review', 'Every section folds into one line with a check. An incomplete one is red and opens with a tap, so the form can’t be sent with a gap.'),
    ('9', 'Done', 'The last screen says what happens next and how long it takes: verification, then approval, three to five business days.'),
]
# form screen key -> guide step
KEY2STEP = {'1': 0, '11': 0, '12': 0, '2_1': 1, '2_2': 1, '3': 2, '4': 3, '5_1': 4, '5_2': 4, '5_3': 4, '6_1': 5, '6_2': 5, '6_3': 5, '7': 6, '9_1': 7, '9_2': 7, '10': 8}

CALC = [
    ('Amount you can feel', 'A slider instead of an input: people try amounts and watch the payment change, which explains an unfamiliar credit line faster than text.'),
    ('Two ways to pay', 'Pay in 45 days at 0% or split into installments. One toggle, and the months appear only when they matter.'),
    ('The whole price, live', 'Payment, due date, interest and cashback update with every move. The 1% cashback is green: the reason to try it.'),
    ('One field to start', 'The application starts with a phone number. Everything else is asked later, after the code.'),
    ('No hidden fees, next to the button', 'The fear of a catch is strongest at the moment of applying, so the promise sits right under the button.'),
]

NUMS = ['', '1', '2', '3', '4', '5', '6', '7', '']
steps_html = ''.join(f'<li data-s="{i}"><span class="n">{NUMS[i] or ("&#10003;" if i else "&#8226;")}</span><span class="t">{t}</span></li>' for i, (_, t, _x) in enumerate(STEPS))
calc_html = ''.join(f'<li data-mk="{i + 1}"><span class="n">{i + 1}</span><div><b>{t}</b><p>{d}</p></div></li>' for i, (t, d) in enumerate(CALC))
NOTES = [d for (_, _, d) in STEPS]

import json
PAGE = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="assets/favicon.ico?v=2" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png?v=2"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png?v=2">
<title>Skyro — interactive prototype</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
html,body{{margin:0;background:#0A0A0B;color:#F2F2F0}}
body{{font-family:'Poppins',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;-webkit-font-smoothing:antialiased;
 background:radial-gradient(900px 600px at 78% 8%,rgba(93,165,253,.20),transparent 60%),radial-gradient(700px 500px at 6% 92%,rgba(93,165,253,.08),transparent 60%),#0A0A0B no-repeat;min-height:100vh}}
.top{{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:20px clamp(16px,4vw,48px)}}
.brand{{display:flex;align-items:center;gap:10px;font-weight:700;font-size:22px;letter-spacing:-.02em;color:#5DA5FD;text-decoration:none}}
.brand small{{font-weight:500;font-size:13px;color:#8A8A90;letter-spacing:0}}
.seg{{display:inline-flex;gap:4px;padding:4px;border-radius:999px;background:#141416;border:1px solid #26262A}}
.seg button{{border:0;background:none;color:#A6A6AC;font:600 14px 'Poppins',sans-serif;padding:10px 18px;border-radius:999px;cursor:pointer;white-space:nowrap}}
.seg button[aria-selected=true]{{background:#5DA5FD;color:#fff}}
.links{{display:flex;gap:8px}}
.links a{{color:#F2F2F0;text-decoration:none;font:600 13px 'Poppins',sans-serif;padding:9px 16px;border-radius:999px;background:#141416;border:1px solid #26262A}}
.links a:hover{{background:#1B1B1E}}
.wrap{{display:grid;grid-template-columns:minmax(300px,380px) minmax(0,1fr);gap:clamp(24px,5vw,80px);align-items:center;max-width:1320px;margin:0 auto;padding:8px clamp(16px,4vw,48px) 48px;min-height:calc(100vh - 100px);box-sizing:border-box}}
.guide .eb{{font-size:13px;font-weight:600;color:#5DA5FD;letter-spacing:.02em}}
.guide h1{{font-size:clamp(28px,2.7vw,38px);line-height:1.05;font-weight:700;letter-spacing:-.03em;margin:12px 0 0}}
.guide h1 span{{color:#5DA5FD}}
.guide .lead{{font-size:15px;line-height:1.6;color:#A6A6AC;margin:14px 0 0}}
.now{{margin-top:24px;padding:18px 20px;border-radius:18px;background:#141416;border:1px solid #26262A}}
.now .k{{font-size:12px;font-weight:600;color:#8A8A90;text-transform:uppercase;letter-spacing:.06em}}
.now .t{{font-size:18px;font-weight:600;margin-top:6px;letter-spacing:-.01em}}
.now p{{margin:6px 0 0;font-size:14px;line-height:1.55;color:#C9C9CE}}
ol.steps{{list-style:none;margin:20px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px 14px}}
ol.steps li{{display:flex;align-items:center;gap:10px;font-size:13.5px;color:#6E6E74;transition:color .2s}}
ol.steps .n{{width:24px;height:24px;flex:none;border-radius:50%;display:grid;place-items:center;font-size:12px;font-weight:600;background:#141416;border:1px solid #26262A}}
ol.steps li.done{{color:#A6A6AC}}ol.steps li.done .n{{background:rgba(93,165,253,.14);border-color:transparent;color:#5DA5FD}}
ol.steps li.on{{color:#F2F2F0}}ol.steps li.on .n{{background:#5DA5FD;border-color:#5DA5FD;color:#fff}}
.restart{{margin-top:20px;background:none;border:0;padding:0;color:#8A8A90;font:600 13px 'Poppins',sans-serif;cursor:pointer;display:inline-flex;align-items:center;gap:8px}}
.restart:hover{{color:#F2F2F0}}
ol.notes{{list-style:none;margin:24px 0 0;padding:0;display:flex;flex-direction:column;gap:6px}}
ol.notes li{{display:flex;gap:12px;padding:12px 14px;border-radius:14px;cursor:default;transition:background .15s}}
ol.notes li:hover,ol.notes li.on{{background:#141416}}
ol.notes .n,.mk{{width:24px;height:24px;flex:none;border-radius:50%;display:grid;place-items:center;font-size:12px;font-weight:700;background:#5DA5FD;color:#fff}}
ol.notes b{{font-size:15px;font-weight:600}}
ol.notes p{{margin:4px 0 0;font-size:13.5px;line-height:1.5;color:#A6A6AC}}
.foot{{margin-top:22px;font-size:12px;color:#6E6E74}}
.stage{{display:flex;justify-content:center}}
[hidden]{{display:none!important}}
.skyro-stage{{min-height:0!important;padding:0!important;background:none!important}}
.calcbox{{width:100%;max-width:920px}}
.calcbox h2{{font-weight:800;font-size:clamp(26px,3vw,36px);letter-spacing:-.02em;text-align:center;margin:0 0 28px}}
.calcbox h2 b{{color:#5DA5FD}}
.skycalc [data-mk]{{position:relative;transition:box-shadow .2s;border-radius:12px}}
.skycalc [data-mk]::before{{content:attr(data-mk);position:absolute;left:-29px;top:50%;transform:translateY(-50%);width:22px;height:22px;border-radius:50%;background:#5DA5FD;color:#fff;font:700 11px 'Poppins',sans-serif;display:grid;place-items:center;box-shadow:0 0 0 3px #F8F8F8;z-index:2}}
.skycalc .pcard [data-mk]::before{{left:auto;right:-29px}}
.skycalc [data-mk].hl{{box-shadow:0 0 0 8px rgba(93,165,253,.14),0 0 0 9px rgba(93,165,253,.7)}}
@media (max-width:1000px){{.wrap{{grid-template-columns:minmax(0,1fr);min-height:0}}.stage{{order:2}}ol.steps{{grid-template-columns:1fr}}.top{{flex-wrap:wrap}}.links{{display:none}}}}
@media (max-width:700px){{ol.steps{{display:none}}.skycalc [data-mk]::before{{left:auto;right:-10px;top:-10px;transform:none}}}}
{f_css}
{c_css}

/* calculator: built for the landing, so it gets the full desktop width */
.wrap.calc{{grid-template-columns:minmax(0,1fr);max-width:1160px;align-items:start;align-content:start;gap:36px}}
.wrap.calc #gCalc{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px 56px;align-items:end}}
.wrap.calc #gCalc .eb{{grid-column:1/-1}}
.wrap.calc #gCalc h1{{margin:0}}
.wrap.calc #gCalc .lead{{margin:0}}
.wrap.calc .calcbox{{max-width:none}}
.wrap.calc .skycalc-grid{{max-width:none;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:32px}}
.wrap.calc ol.notes{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin:0}}
.wrap.calc ol.notes li{{flex-direction:column;gap:10px;background:#141416;border:1px solid #26262A;padding:16px}}
.wrap.calc ol.notes li.on{{border-color:rgba(93,165,253,.6)}}
@media (max-width:1000px){{.wrap.calc ol.notes{{order:3}}.wrap.calc #gCalc{{grid-template-columns:minmax(0,1fr)}}.wrap.calc ol.notes{{grid-template-columns:repeat(2,minmax(0,1fr))}}.wrap.calc .skycalc-grid{{grid-template-columns:minmax(0,1fr)}}}}
@media (max-width:600px){{.wrap.calc ol.notes{{grid-template-columns:minmax(0,1fr)}}}}
</style></head>
<body>
<header class="top">
  <a class="brand" href="skyro.html">Skyro <small>Interactive prototype</small></a>
  <div class="seg" role="tablist" aria-label="Prototype">
    <button type="button" role="tab" id="tabForm" aria-selected="true">Merchant onboarding</button>
    <button type="button" role="tab" id="tabCalc" aria-selected="false">Credit calculator</button>
  </div>
  <div class="links"><a href="skyro.html">Case study</a><a href="index.html">All cases</a></div>
</header>
<main class="wrap">
  <section class="guide" id="gForm">
    <div class="eb">Merchant onboarding · mobile</div>
    <h1>One long form,<br><span>one topic per screen</span></h1>
    <p class="lead">Merchants used to fill one long Airtable form on a phone, between other tasks. Now each screen is one topic, and the form changes with the business type. Walk the whole flow on the phone.</p>
    <div class="now"><div class="k" id="gNowK"></div><div class="t" id="gNowT"></div><p id="gNowP"></p></div>
    <ol class="steps" id="gSteps">{steps_html}</ol>
    <button type="button" class="restart" id="gRestart"><svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Start over</button>
    <p class="foot">Demo screens. Nothing you choose is sent anywhere.</p>
  </section>
  <section class="guide" id="gCalc" hidden>
    <div class="eb">SkyroCredit landing · web</div>
    <h1>The price first,<br><span>the form after</span></h1>
    <p class="lead">SkyroCredit is an unfamiliar product: a credit line paid by QR, not a card or a loan. The calculator lets people try it before they apply. Move the slider and switch the payment type.</p>
  </section>
  <div class="stage" id="sForm"><div class="skyro-stage">{f_body}</div></div>
  <div class="stage" id="sCalc" hidden><div class="calcbox"><div class="skycalc">{c_grid}</div></div></div>
  <ol class="notes" id="gNotes" hidden>{calc_html}</ol>
</main>
<script>{f_js}</script>
<script>{c_js}</script>
<script>
(function(){{
  const NOTES={json.dumps(NOTES, ensure_ascii=False)}, K2S={json.dumps(KEY2STEP)}, NAMES={json.dumps([t for (_, t, _x) in STEPS])};
  const $=id=>document.getElementById(id), lis=[...document.querySelectorAll('#gSteps li')];
  function guide(){{
    const f=flowArr(), key=i===0?'1':f[i], s=K2S[key]??0;
    $('gNowK').textContent=s===0?'Before the steps':s===8?'After sending':'Step '+s+' of 7'; $('gNowT').textContent=NAMES[s]; $('gNowP').textContent=NOTES[s];
    lis.forEach((li,n)=>{{li.classList.toggle('on',n===s);li.classList.toggle('done',n<s);}});
  }}
  const _render=render; render=function(a){{_render(a);guide();}};
  guide();
  const ph=document.querySelector('.sk-phone');
  function fit(){{const k=innerWidth>1000?Math.min(1,(innerHeight-190)/868):1;ph.style.zoom=k<1?k:'';}}
  fit(); addEventListener('resize',fit);
  $('gRestart').addEventListener('click',()=>{{role=null;bt=null;i=0;render('prev');}});
  function show(which){{
    const calc=which==='calc';
    $('tabForm').setAttribute('aria-selected',!calc); $('tabCalc').setAttribute('aria-selected',calc);
    $('gForm').hidden=calc; $('sForm').hidden=calc; $('gCalc').hidden=!calc; $('sCalc').hidden=!calc; $('gNotes').hidden=!calc; document.querySelector('.wrap').classList.toggle('calc',calc);
    history.replaceState(null,'',calc?'#calculator':'#form');
  }}
  $('tabForm').addEventListener('click',()=>show('form')); $('tabCalc').addEventListener('click',()=>show('calc'));
  if(location.hash==='#calculator') show('calc');
  document.querySelectorAll('#gNotes li').forEach(li=>{{
    const el=document.querySelector('.skycalc [data-mk="'+li.dataset.mk+'"]');
    li.addEventListener('mouseenter',()=>{{el&&el.classList.add('hl');li.classList.add('on');}});
    li.addEventListener('mouseleave',()=>{{el&&el.classList.remove('hl');li.classList.remove('on');}});
    el&&el.addEventListener('mouseenter',()=>li.classList.add('on')); el&&el.addEventListener('mouseleave',()=>li.classList.remove('on'));
  }});
  // arrow keys only drive the form while it is visible
  document.addEventListener('keydown',e=>{{if(!$('sForm').hidden)return; if(e.key==='ArrowRight'||e.key==='ArrowLeft')e.stopImmediatePropagation();}},true);
}})();
</script>
</body></html>
'''
open(OUT, 'w', encoding='utf-8').write(PAGE)
print('skyro-prototype', len(PAGE) // 1024, 'KB')
