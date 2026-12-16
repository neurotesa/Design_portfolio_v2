"""Generates project/Covers.dc.html: one unified series of 4:3 case covers."""
B = '/_blob/'
CW, CHh = 800, 600


def phone(pos, w, rot, img, alt, z=1, filt=''):
    r = w * 0.17
    return (
        f'<div style="position:absolute;{pos};width:{w}px;transform:rotate({rot}deg);z-index:{z};border-radius:{r:.1f}px;padding:{w*0.022:.1f}px;'
        'background:linear-gradient(135deg,#5A5F6B,#24272F 30%,#3A3E48 60%,#1A1C22);'
        'box-shadow:0 0 0 1px rgba(255,255,255,0.12),0 30px 60px rgba(0,0,0,0.55)">'
        f'<div style="border-radius:{r-w*0.022:.1f}px;padding:{w*0.018:.1f}px;background:#000">'
        f'<div style="position:relative;aspect-ratio:393/852;border-radius:{r-w*0.04:.1f}px;overflow:hidden;background:#0A1226">{img}'
        f'<span aria-hidden="true" style="position:absolute;left:50%;top:{w*0.035:.1f}px;transform:translateX(-50%);width:32%;height:{w*0.09:.1f}px;border-radius:999px;background:#000"></span>'
        '</div></div></div>')


def pic(src, alt, filt=''):
    return f'<img src="{src}" alt="{alt}" style="width:100%;height:100%;object-fit:cover;object-position:top;display:block{filt}">'


def card(pos, w, h, rot, inner, radius=22, z=1, border='rgba(255,255,255,0.14)'):
    return (f'<div style="position:absolute;{pos};width:{w}px;height:{h}px;transform:rotate({rot}deg);z-index:{z};border-radius:{radius}px;overflow:hidden;'
            f'box-shadow:0 0 0 1px {border},0 40px 80px rgba(0,0,0,0.55)">{inner}</div>')


def cover(key, accent, glow, line1, line2, pill_small, pill_big, visual, pill_fg='#0A0A0A'):
    return (
        f'<div style="display:flex;flex-direction:column;gap:14px">'
        f'<span class="mono" style="color:#8A8983">{key}</span>'
        f'<div data-cover="{key}" style="position:relative;width:{CW}px;height:{CHh}px;border-radius:28px;overflow:hidden;background:#07080C">'
        f'<div aria-hidden="true" style="position:absolute;inset:0;background:{glow}"></div>'
        '<div aria-hidden="true" style="position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 120%,rgba(0,0,0,0),rgba(0,0,0,0.25))"></div>'
        + visual +
        f'<div style="position:absolute;left:48px;top:48px;z-index:5;max-width:420px;font-family:\'Manrope\',sans-serif;font-weight:500;letter-spacing:-0.05em;line-height:1;font-size:42px;color:#EEF2FF">'
        f'{line1}<br><span style="color:{accent}">{line2}</span></div>'
        f'<div style="position:absolute;left:48px;bottom:44px;z-index:5;padding:14px 18px;border-radius:20px;background:{accent};color:{pill_fg};font-family:\'Archivo\',sans-serif;box-shadow:0 20px 40px rgba(0,0,0,0.35)">'
        f'<div style="font-size:12px;font-weight:500;opacity:0.8">{pill_small}</div>'
        f'<div style="font-size:20px;font-weight:800;letter-spacing:-0.02em">{pill_big}</div></div>'
        '</div></div>')


def glow(c1, c2):
    return (f'radial-gradient(70% 70% at 85% 80%,{c1},rgba(0,0,0,0) 70%),'
            f'radial-gradient(50% 45% at 10% 0%,{c2},rgba(0,0,0,0) 70%)')


covers = []

# Bitlime
covers.append(cover('Bitlime', '#C8F04B', glow('rgba(43,80,230,0.75)', 'rgba(200,240,75,0.14)'),
                    'Easy to start.', 'Nothing left out.', 'My role · end to end', 'Research → UI → Code',
                    phone('left:400px;top:150px', 190, -7, pic(B+'2ff627c0e60749c93d09e026a9ffa9bc', 'Bitlime trading pair screen', ';filter:brightness(0.85)'), '')
                    + phone('left:560px;top:60px', 220, 5, pic(B+'0cecc9ac', 'x'), '', z=2).replace(B+'0cecc9ac', B+'0cecc9aca58338a48d449b2058e11e7b')))

# Spedia
covers.append(cover('Spedia', '#B8A6FF', glow('rgba(120,90,255,0.55)', 'rgba(184,166,255,0.16)'),
                    'A K12 learning app,', 'audited and redesigned', 'UX audit · Redesign', 'Onboarding → Lessons',
                    card('left:390px;top:120px', 470, 470, 6, pic(B+'e1867505be3ab53dfc76ea389174cbac', 'Spedia 3D learning objects'), radius=28)))

# Lenovo
covers.append(cover('Lenovo', '#FF5A6E', glow('rgba(255,70,100,0.45)', 'rgba(255,90,110,0.12)'),
                    'Buying a laptop,', 'without the guesswork', 'Catalog · Configurator · Checkout', 'Expected conversion +8–12%',
                    '<div style="position:absolute;right:-60px;bottom:-40px;width:620px;height:520px;'
                    f'background:url({B}54afd44d23b55d08477bb624bcd31e76) center/cover no-repeat;'
                    '-webkit-mask-image:radial-gradient(75% 75% at 60% 55%,#000 55%,transparent 100%);mask-image:radial-gradient(75% 75% at 60% 55%,#000 55%,transparent 100%)"></div>',
                    pill_fg='#fff'))

# Sber — a generic brokerage UI drawn in markup, no bank branding
bars = ''.join(f'<span style="flex:1;align-self:flex-end;height:{h}%;border-radius:2px;background:{"#21C26B" if up else "#FF5A6E"}"></span>'
               for h, up in [(40, 1), (52, 1), (46, 0), (60, 1), (55, 0), (68, 1), (74, 1), (70, 0), (82, 1), (88, 1)])
sber_ui = (
    '<div style="width:100%;height:100%;background:#0E1412;color:#EAF4EE;font-family:\'Archivo\',sans-serif;padding:46px 16px 16px;box-sizing:border-box;display:flex;flex-direction:column;gap:12px">'
    '<div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:11px;color:#8FA79A">Portfolio</span><span style="font-size:11px;color:#8FA79A">USD</span></div>'
    '<div><div style="font-size:26px;font-weight:800;letter-spacing:-0.03em">$12,480.20</div><div style="font-size:11px;color:#21C26B;margin-top:2px">+ $184.10 · 1.5% today</div></div>'
    '<div style="background:#16201B;border-radius:14px;padding:12px;display:flex;flex-direction:column;gap:10px">'
    '<div style="display:flex;justify-content:space-between;align-items:center"><span style="display:flex;gap:8px;align-items:center"><span style="width:26px;height:26px;border-radius:50%;background:#2A3A32;display:inline-flex;align-items:center;justify-content:center;font-size:10px;font-weight:800">AA</span><span><span style="display:block;font-size:12px;font-weight:700">Index fund</span><span style="display:block;font-size:10px;color:#8FA79A">Low risk · for beginners</span></span></span><span style="font-size:12px;font-weight:700;color:#21C26B">+4.2%</span></div>'
    f'<div style="display:flex;gap:3px;height:60px">{bars}</div>'
    '<div style="display:flex;gap:6px"><span style="flex:1;text-align:center;padding:8px 0;border-radius:10px;background:#21C26B;color:#06120B;font-size:12px;font-weight:800">Buy</span><span style="flex:1;text-align:center;padding:8px 0;border-radius:10px;background:#2A3A32;font-size:12px;font-weight:700">Sell</span></div></div>'
    '<div style="font-size:11px;color:#8FA79A">History</div>'
    '<div style="display:flex;justify-content:space-between;font-size:11px"><span>Bought · Index fund</span><span style="color:#8FA79A">$250</span></div>'
    '<div style="display:flex;justify-content:space-between;font-size:11px"><span>Dividend</span><span style="color:#21C26B">+$12.40</span></div>'
    '</div>')
covers.append(cover('Sber', '#21C26B', glow('rgba(33,194,107,0.45)', 'rgba(33,194,107,0.12)'),
                    'Investing that makes', 'sense to beginners', 'Drop-off · time to action', '−17% · −20%',
                    phone('left:500px;top:70px', 230, 4, sber_ui, '', z=2)))

# Atria
covers.append(cover('Atria', '#A9A4FF', glow('rgba(98,92,190,0.6)', 'rgba(140,134,240,0.18)')
                    + f',url({B}ff352c59da5f8e9a14b74c65db3048b9) center/cover no-repeat',
                    'A natal chart,', 'read like a dashboard', 'My role · solo', 'Design → Code',
                    card('left:330px;top:190px', 560, 380, 0,
                         '<div style="display:flex;gap:6px;padding:10px 14px;background:#14151D;border-bottom:1px solid rgba(255,255,255,0.07)"><span style="width:9px;height:9px;border-radius:50%;background:#FF5F57"></span><span style="width:9px;height:9px;border-radius:50%;background:#FEBC2E"></span><span style="width:9px;height:9px;border-radius:50%;background:#28C840"></span></div>'
                         + f'<img src="{B}adc50021cdc897940a74c4ac1e458b7b" alt="Atria My year" style="width:100%;display:block">', radius=16)
                    + f'<div style="position:absolute;right:40px;top:60px;z-index:3;width:190px;height:190px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 1px rgba(255,255,255,0.22),0 0 0 8px rgba(20,21,29,0.85),0 30px 60px rgba(0,0,0,0.6)"><img src="{B}5a94464e028e44866d2d1ae231e03971" alt="Atria globe" style="width:104%;margin:-2%;display:block"></div>',
                    pill_fg='#0A0A0A'))

# UULA
covers.append(cover('UULA', '#FF9A4D', glow('rgba(255,140,60,0.45)', 'rgba(255,154,77,0.14)'),
                    '3D and motion for', 'a top edtech app', 'Lottie in onboarding', '+10–15% completion',
                    card('left:360px;top:110px', 500, 500, -5, pic(B+'a7be6c542dbf7e6da7eadde688780242', 'UULA app screens'), radius=28)))

# Skyro
covers.append(cover('Skyro', '#5EA2FF', glow('rgba(70,130,255,0.55)', 'rgba(94,162,255,0.14)'),
                    'Onboarding that adapts', 'to every business', 'Form components', 'Storybook · Code',
                    card('left:380px;top:110px', 480, 480, 5, pic(B+'8ccde2912d7eb086afdb023e0f73c454', 'Skyro onboarding screens'), radius=28)))

# Akiva
covers.append(cover('Akiva', '#4F8BFF', glow('rgba(60,110,255,0.55)', 'rgba(79,139,255,0.14)'),
                    'A marketing engine', 'built on AI agents', 'n8n · AI agents', '14× growth in a week',
                    card('left:380px;top:110px', 480, 480, -4, pic(B+'707cf0fe974a2c0732d323f7fe6460da', 'Akiva system'), radius=28),
                    pill_fg='#fff'))

# Motion
covers.append(cover('Motion', '#FF4FA3', glow('rgba(255,79,163,0.4)', 'rgba(255,79,163,0.12)'),
                    'Seven years', 'of motion design', 'After Effects · Lottie · 3D', 'Play showreel',
                    card('left:300px;top:170px', 560, 315, 0, pic(B+'216a211a01ed80aed8533065c5272e13', 'Showreel still'), radius=20)
                    + '<span style="position:absolute;left:580px;top:328px;z-index:4;transform:translate(-50%,-50%);width:76px;height:76px;border-radius:50%;background:rgba(242,241,236,0.95);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28"><path d="M8 5v14l11-7z" fill="#111"/></svg></span>'))

GRID_W = 3 * CW + 2 * 48 + 2 * 64
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Case covers</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500&amp;family=Archivo:wght@400;500;600;800;900&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#0B0C10}}
.mono{{font-family:'JetBrains Mono',monospace;font-size:12px;letter-spacing:0.02em;text-transform:uppercase}}
</style>
</helmet>
<div style="width:{GRID_W}px;box-sizing:border-box;padding:64px;background:#0B0C10;font-family:'Archivo',sans-serif;color:#F2F1EC">
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:40px"><h1 style="margin:0;font-size:56px;font-weight:800;letter-spacing:-0.04em">Case covers</h1><span class="mono" style="color:#8A8983">4:3 · one series · name on hover</span></div>
<div style="display:grid;grid-template-columns:repeat(3,{CW}px);gap:56px 48px">
{"".join(covers)}
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{GRID_W},"height":2230}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
open('/home/claude/canvas/project/Covers.dc.html', 'w').write(page)
print(GRID_W)
