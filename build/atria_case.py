"""Generates the Atria case board (canvas) and its Russian strings.

The case is about information architecture: how thousands of astrological
signals were sorted into six areas of life and fitted on one screen per year.
"""
import json

B = json.load(open('/home/claude/atria_blobs.json'))
img = lambda n: '/_blob/' + B[n]
T = {}  # EN -> RU


def t(en, ru):
    T[en] = ru
    return en


ACC = '#3B82F6'
ACC2 = '#60A5FA'

HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Atria — case study</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@300;400;500;600&amp;display=swap" rel="stylesheet">
<style>
body{margin:0;background:#0A0D13}
a{color:#60A5FA}a:hover{color:#fff}
.card{border:1px solid rgba(255,255,255,.07);border-radius:16px;background:#11151D;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.lbl{font-size:14px;color:#8A93A6;letter-spacing:0.01em}
.h{margin:0;font-weight:500;letter-spacing:-0.035em;line-height:1.05;color:#F3F5F9}
.p{margin:0;font-size:18px;line-height:1.6;max-width:720px;color:#AEB6C6}
.it{font-size:20px;color:#F3F5F9;margin-bottom:6px;letter-spacing:-0.01em}
.num{font-size:14px;color:#60A5FA}
.shot{display:block;width:100%;height:auto;border-radius:12px;box-shadow:0 0 0 1px rgba(255,255,255,.08)}
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.pill{display:inline-flex;align-items:center;justify-content:center;height:48px;padding:0 22px;border-radius:10px;font:400 15px 'Onest',sans-serif;text-decoration:none}
.pri{background:#3B82F6;color:#fff;box-shadow:0 8px 24px rgba(59,130,246,.3)}.pri:hover{color:#fff;filter:brightness(1.08)}
.sec{color:#ECEEF4;background:#161B24;border:1px solid rgba(255,255,255,.11)}.sec:hover{color:#fff}
.big{display:inline-flex;align-items:center;justify-content:center;padding:13px 32px 15px;border-radius:999px;background:#3B82F6;color:#fff;text-decoration:none;font-size:24px;font-weight:500;letter-spacing:-.02em;line-height:1;box-shadow:0 20px 60px rgba(59,130,246,.3)}
.big:hover{color:#fff;filter:brightness(1.08)}
.stat{font-size:clamp(36px,4vw,64px);font-weight:500;letter-spacing:-0.04em;line-height:1;color:#60A5FA}
.cap{font-size:14px;color:#8A93A6;margin-top:12px;line-height:1.5}
.row{display:grid;grid-template-columns:200px minmax(0,1fr) minmax(0,1.2fr);gap:24px;padding:18px 0;border-top:1px solid rgba(255,255,255,.07);align-items:baseline}
.row4{grid-template-columns:160px minmax(0,1fr) 170px minmax(0,1fr)}
.row b{font-weight:500;color:#F3F5F9;font-size:18px}
.row span{color:#AEB6C6;font-size:16px;line-height:1.55}
.sw{display:inline-block;width:12px;height:12px;border-radius:4px;margin-right:10px;vertical-align:-1px}
.chip{display:inline-flex;align-items:center;padding:8px 14px;border-radius:10px;background:#161B24;border:1px solid rgba(255,255,255,.07);color:#C7CEDC;font-size:14px}
.ph{border-radius:28px;overflow:hidden;box-shadow:0 0 0 1px rgba(255,255,255,.12),0 30px 70px rgba(0,0,0,.5);background:#0A0D13}
.ph img{display:block;width:100%;height:auto}
.step{display:flex;flex-direction:column;gap:10px;padding:24px;border-radius:14px;background:#141922;border:1px solid rgba(255,255,255,.07)}
.step .n{width:32px;height:32px;border-radius:10px;display:grid;place-items:center;background:rgba(59,130,246,.15);color:#60A5FA;font-size:15px;font-weight:500}
.lv{padding:22px;border-radius:14px;background:#141922;border:1px solid rgba(255,255,255,.07);display:flex;flex-direction:column;gap:8px}
.lv .k{font-size:13px;color:#60A5FA;letter-spacing:.02em;text-transform:uppercase}
.q{font-size:20px;line-height:1.4;color:#F3F5F9;letter-spacing:-0.01em}
.sky{font-family:ui-monospace,Menlo,monospace;font-size:14px;color:#8A93A6}
@media (max-width:900px){.g2,.g3,.g4,.two{grid-template-columns:minmax(0,1fr)!important}.wm{font-size:120px!important}.hideM{display:none!important}.big{font-size:18px;padding:12px 22px 14px}.row,.row4{grid-template-columns:minmax(0,1fr);gap:6px}.st5{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
</style>
</helmet>
<div style="font-family:'Onest',sans-serif;letter-spacing:0.012em;color:#ECEEF4;background:radial-gradient(1100px 700px at 70% -6%,rgba(59,130,246,.16),transparent 60%),#0A0D13;padding:24px max(clamp(16px,6vw,96px),calc((100% - 1240px) / 2)) 96px;box-sizing:border-box;position:relative;overflow:hidden;display:flex;flex-direction:column;gap:clamp(72px,9vw,140px)">
'''


def head(label, ru_label, title, ru_title, text=None, ru_text=None):
    p = f'<p class="p" style="text-align:center">{t(text, ru_text)}</p>' if text else ''
    return (f'<div style="display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center">'
            f'<span class="lbl">{t(label, ru_label)}</span><h2 class="h" style="font-size:clamp(34px,5vw,72px)">{title_br(title, ru_title)}</h2>{p}</div>')


def title_br(en, ru):
    """Titles may hold one line break: each line is its own text node, translated separately."""
    if '|' in en:
        a, b = en.split('|'); ra, rb = ru.split('|')
        return f'{t(a, ra)}<br>{t(b, rb)}'
    return t(en, ru)


def item(title, ru_title, text, ru_text):
    return f'<div><div class="it">{t(title, ru_title)}</div><p class="p" style="font-size:16px">{t(text, ru_text)}</p></div>'


def shot(n, alt, ru_alt, cap=None, ru_cap=None, extra=''):
    c = f'<figcaption class="cap">{t(cap, ru_cap)}</figcaption>' if cap else ''
    return f'<figure style="margin:0{extra}"><img class="shot" src="{img(n)}" alt="{t(alt, ru_alt)}">{c}</figure>'


blocks = []

# b0 hero ---------------------------------------------------------------
blocks.append(f'''<div aria-hidden="true" class="wm" style="position:absolute;left:50%;top:96px;transform:translateX(-50%);font-size:clamp(140px,24vw,360px);font-weight:500;letter-spacing:-0.06em;line-height:0.85;pointer-events:none;white-space:nowrap"><span style="display:block;color:rgba(255,255,255,0.045);-webkit-text-stroke:1px rgba(255,255,255,0.1)">Atria</span><span style="position:absolute;inset:0;color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,0.75);-webkit-mask-image:linear-gradient(135deg,#000 0%,transparent 38%);mask-image:linear-gradient(135deg,#000 0%,transparent 38%)">Atria</span><span style="position:absolute;inset:0;color:transparent;-webkit-text-stroke:1.5px rgba(96,165,250,0.8);-webkit-mask-image:linear-gradient(135deg,transparent 62%,#000 100%);mask-image:linear-gradient(135deg,transparent 62%,#000 100%)">Atria</span></div>
<header style="position:relative;display:flex;justify-content:space-between;align-items:center;font-size:14px"><a href="Main.dc.html" style="color:#B4B9C8;text-decoration:none">All cases</a><span style="color:#8A93A6">{t('Personal project · Web · Code', 'Личный проект · Веб · Код')}</span></header>
<section style="position:relative;padding-top:clamp(24px,calc(14vw - 40px),170px);display:flex;flex-direction:column;align-items:center;text-align:center;gap:22px">
<h1 class="h" style="font-size:clamp(40px,6vw,88px)">{title_br('A natal chart,|read like a dashboard', 'Натальная карта,|которую читаешь как дашборд')}</h1>
<p style="margin:0;font-size:20px;line-height:1.5;color:#AEB6C6;max-width:700px">{t('Thousands of astrological signals for twelve years, sorted into six areas of life and fitted on one screen per year. Every coloured segment answers a real question and explains itself on hover.', 'Тысячи астрологических сигналов на двенадцать лет, разложенные по шести сферам жизни и уложенные в один экран на год. Каждый цветной отрезок отвечает на живой вопрос и сам объясняет себя по наведению.')}</p>
<div style="display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:8px"><a class="big" href="atria-try.html">{t('Build your own chart', 'Построить свою карту')}</a></div>
<div class="card" style="margin-top:28px;width:100%;overflow:hidden;padding:0;border-radius:20px"><img src="{img('year')}" alt="{t('My year page: six life lanes for 2026 with matrix, solar return and forecast bands on top', 'Страница «Мой год»: шесть дорожек по сферам жизни на 2026 год, сверху полосы матрицы, соляра и прогноза')}" style="display:block;width:100%;height:auto"></div>
</section>
<section class="g4" style="position:relative">
<div><div class="lbl">{t('Role', 'Роль')}</div><div style="font-size:18px;margin-top:8px;line-height:1.4">{t('Product, information design and code, end to end', 'Продукт, информационный дизайн и код целиком')}</div></div>
<div><div class="lbl">{t('Built with', 'Сделано с')}</div><div style="font-size:18px;margin-top:8px;line-height:1.4">{t('Claude Code, plain HTML and JS, no server', 'Claude Code, чистый HTML и JS, без сервера')}</div></div>
<div><div class="lbl">{t('What it does', 'Что делает')}</div><div style="font-size:18px;margin-top:8px;line-height:1.4">{t('Profile, My year, Globe and six readings from one birth date', 'Профиль, «Мой год», глобус и шесть разборов по одной дате рождения')}</div></div>
<div><div class="lbl">{t('Languages', 'Языки')}</div><div style="font-size:18px;margin-top:8px;line-height:1.4">{t('English and Russian, about 800 phrases written for each', 'Английский и русский, около 800 фраз написаны под каждый')}</div></div>
</section>''')

# b1 problem -------------------------------------------------------------
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px">
{head('The problem', 'Проблема', 'The data was right,|the question was wrong', 'Данные были верные,|вопрос — нет', 'The first version drew what happens in the sky: one curve per planet. Saturn for pressure, Neptune for fog, Jupiter for luck. It was accurate and still useless for a decision, because nobody asks what Saturn is doing. People ask when to change jobs, whether this is a good year to move, when to expect someone new.', 'Первая версия рисовала то, что происходит на небе: по кривой на планету. Сатурн — давление, Нептун — туман, Юпитер — удача. Всё было точно и всё равно бесполезно для решения: никто не спрашивает, что делает Сатурн. Спрашивают, когда менять работу, стоит ли переезжать в этом году, когда ждать нового человека.')}
<div class="two" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:start">
{shot('before', 'Old year chart: one curve per planet over 2026', 'Старый график года: по кривой на планету за 2026', 'Before: 2026 for the same person. Five curves, seven legend toggles, and the reader has to translate every peak into life themes alone.', 'Было: 2026 год того же человека. Пять кривых, семь переключателей легенды, и каждый пик читатель переводит в темы жизни сам.')}
{shot('chart', 'New year chart: six life lanes over 2026', 'Новый график года: шесть дорожек по сферам жизни за 2026', 'After: the same year and the same calculations, sorted by area of life. Work, money, home, love, study and energy, each with a short label in plain words.', 'Стало: тот же год и те же расчёты, разложенные по сферам жизни. Работа, деньги, дом, любовь, учёба и силы, у каждого отрезка короткая подпись простыми словами.')}
</div>
</section>''')

# b2 the core decision ---------------------------------------------------
rows = [
    ('#3B82F6', 'Work', 'Работа', 'Career point (MC), Sun, Moon, Mercury, rulers of the 6th and 10th houses', 'Точка карьеры (MC), Солнце, Луна, Меркурий, управители 6-го и 10-го домов', 'Is it a good time to look for a job, ask for a raise, negotiate?', 'Хорошее ли время искать работу, просить повышение, договариваться?'),
    ('#22C55E', 'Money', 'Деньги', 'Venus, Jupiter, rulers of the 2nd and 8th houses', 'Венера, Юпитер, управители 2-го и 8-го домов', 'Will income grow, is it safe to make a big purchase?', 'Будет ли расти доход, можно ли делать крупную покупку?'),
    ('#EAB308', 'Home and moving', 'Дом и переезд', 'Home point (IC), Moon, Venus, ruler of the 4th house', 'Точка дома (IC), Луна, Венера, управитель 4-го дома', 'When to look for a flat or move to another city?', 'Когда искать жильё или переезжать в другой город?'),
    ('#EF4444', 'Love', 'Любовь', 'Venus, partner point (Dsc), meeting point (Vertex), rulers of the 5th and 7th houses', 'Венера, точка партнёра (Дсц), точка встреч (Вертекс), управители 5-го и 7-го домов', 'When to expect someone new, when is a relationship tested?', 'Когда ждать нового человека, когда отношения проходят проверку?'),
    ('#A855F7', 'Study, papers, abroad', 'Учёба, документы, заграница', 'Mercury, Jupiter, rulers of the 3rd and 9th houses', 'Меркурий, Юпитер, управители 3-го и 9-го домов', 'When do exams, visas and paperwork go easier?', 'Когда легче проходят экзамены, визы и бумаги?'),
    ('#F97316', 'Energy and mood', 'Силы и настроение', 'Sun, Moon, Mars, personal point (Asc), Chiron, ruler of the 1st house', 'Солнце, Луна, Марс, личная точка (Асц), Хирон, управитель 1-го дома', 'When to start something new, when to save strength?', 'Когда начинать новое, а когда беречь силы?'),
]
rows_html = ''.join(f'<div class="row"><b><i class="sw" style="background:{c}"></i>{t(a, ra)}</b><span>{t(b, rb)}</span><span style="color:#F3F5F9">{t(q, rq)}</span></div>' for c, a, ra, b, rb, q, rq in rows)
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px">
{head('The key decision', 'Главное решение', 'Group by area of life,|not by planet', 'Группировать по сферам жизни,|а не по планетам', 'I started from the questions, not from the data. Six areas cover almost everything people ask an astrologer. Then every point of the birth chart got a list of areas it speaks for, with a weight: the Sun counts fully for energy and half for work, Venus counts for love, money and a little for home. A planet touching that point now feeds those areas.', 'Я начала с вопросов, а не с данных. Шесть сфер покрывают почти всё, что спрашивают у астролога. Потом каждой точке натальной карты достался список сфер, за которые она отвечает, с весом: Солнце целиком считается за силы и наполовину за работу, Венера — за любовь, деньги и немного за дом. Планета, которая сейчас касается этой точки, кормит эти сферы.')}
<div class="card" style="padding:clamp(20px,3vw,40px)">
<div class="row" style="border-top:0;padding-top:0"><span class="lbl">{t('Area of life', 'Сфера жизни')}</span><span class="lbl">{t('What feeds it in the chart', 'Что её питает в карте')}</span><span class="lbl">{t('The question it answers', 'На какой вопрос отвечает')}</span></div>
{rows_html}
</div>
<div class="g2">
{item('Houses add precision', 'Дома добавляют точности', 'With a birth time, the ruler of each house joins its area: if Mars rules the 10th house, Mars transits start to count for work. This makes two charts with the same planets read differently, as they should.', 'Если известно время рождения, управитель каждого дома добавляется к его сфере: если Марс управляет 10-м домом, транзиты к Марсу начинают считаться для работы. Поэтому две карты с одинаковыми планетами читаются по-разному, как и должно быть.')}
{item('No birth time, no guessing', 'Нет времени — нет догадок', 'Without the time, the angles and houses drop out instead of being made up. The lanes keep working from the planets alone, and the readings that need the time say so.', 'Без времени рождения углы и дома отключаются, а не выдумываются. Дорожки продолжают работать по одним планетам, а разборы, которым нужно время, прямо об этом говорят.')}
</div>
</section>''')

# b3 pipeline ------------------------------------------------------------
steps = [
    ('Collect', 'Собрать', 'Every day for twelve years: five slow planets against up to fourteen chart points in five aspects, plus the lunar node, eclipses and Jupiter and Saturn passing through the houses. About 500 pairs, checked 4,400 times.', 'Каждый день на двенадцать лет: пять медленных планет против четырнадцати точек карты в пяти аспектах, плюс лунный узел, затмения и проход Юпитера и Сатурна по домам. Около 500 пар, проверенных 4400 раз.'),
    ('Sort', 'Разложить', 'Each contact goes to the areas of the point it touches, with the point’s weight and a sign: support, pressure, or a turning point that is neither good nor bad. Strength fades with the orb and grows when the planet stands still.', 'Каждый контакт уходит в сферы той точки, которой касается, с её весом и знаком: поддержка, давление или поворот, который ни хорош, ни плох. Сила падает с орбисом и растёт, когда планета стоит на месте.'),
    ('Decide', 'Решить', 'For each day and area the sum becomes one of four states: favourable, important change, tense or hard. Everything under a threshold is treated as a calm day. Periods shorter than five days are dropped, so the lanes don’t flicker.', 'Для каждого дня и сферы сумма превращается в одно из четырёх состояний: благоприятно, важные перемены, напряжённо или трудно. Всё ниже порога считается спокойным днём. Отрезки короче пяти дней отбрасываются, чтобы дорожки не мерцали.'),
    ('Name', 'Назвать', 'Each period gets the words of its strongest cause: not “Saturn trine MC” but “a firm position”. All the causes stay attached to it for the tooltip, so the label is short and the reason is one hover away.', 'Каждый отрезок получает слова своей самой сильной причины: не «Сатурн в трине к MC», а «прочное место». Все причины остаются привязаны к нему для подсказки: подпись короткая, а объяснение в одном наведении.'),
]
steps_html = ''.join(f'<div class="step"><span class="n">{i + 1}</span><div class="it" style="margin:4px 0 0">{t(a, ra)}</div><p class="p" style="font-size:16px">{t(b, rb)}</p></div>' for i, (a, ra, b, rb) in enumerate(steps))
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px">
{head('From signals to segments', 'От сигналов к отрезкам', 'Two million checks,|one coloured segment', 'Два миллиона проверок,|один цветной отрезок', 'The hard part was deciding what not to show. Four steps take the raw sky and leave only what changes a decision.', 'Самое сложное было решить, что не показывать. Четыре шага берут сырое небо и оставляют только то, что меняет решение.')}
<div class="g4">{steps_html}</div>
<div class="card" style="padding:clamp(20px,3vw,32px);display:flex;flex-wrap:wrap;gap:12px;align-items:center">
<span class="lbl" style="margin-right:8px">{t('Four states, one colour each', 'Четыре состояния, у каждого свой цвет')}</span>
<span class="chip"><i class="sw" style="background:#22C55E"></i>{t('Favourable: what to plan', 'Благоприятно: что планировать')}</span>
<span class="chip"><i class="sw" style="background:#EAB308"></i>{t('Important change, not necessarily bad', 'Важные перемены, не обязательно плохие')}</span>
<span class="chip"><i class="sw" style="background:#F97316"></i>{t('Tense', 'Напряжённо')}</span>
<span class="chip"><i class="sw" style="background:#EF4444"></i>{t('Hard', 'Трудно')}</span>
</div>
</section>''')

# b4 anatomy ------------------------------------------------------------
layers = [
    ('Context', 'Контекст', 'Matrix year, age arcanum, solar return, forecast', 'Год матрицы, возрастной аркан, соляр, прогноз', 'one year', 'один год', 'What is this year about?', 'О чём этот год?'),
    ('Six lanes', 'Шесть дорожек', 'Work, money, home, love, study, energy', 'Работа, деньги, дом, любовь, учёба, силы', 'weeks to months', 'недели и месяцы', 'When is it good or hard for this area?', 'Когда этой сфере хорошо, а когда трудно?'),
    ('Turns', 'Переломы', 'Progressions and directions', 'Прогрессии и дирекции', 'six months to a year', 'от полугода до года', 'What is slowly changing underneath?', 'Что медленно меняется под всем этим?'),
    ('Stage', 'Этап', 'The house of the progressed Moon', 'Дом прогрессивной Луны', 'two to three years', 'два-три года', 'What is my attention circling around?', 'Вокруг чего крутится внимание?'),
    ('Dots', 'Точки', 'Exact transits and eclipses', 'Точные транзиты и затмения', 'a single day', 'один день', 'Which dates should I mark?', 'Какие даты отметить в календаре?'),
]
lay_html = ''.join(f'<div class="row row4"><b>{t(a, ra)}</b><span>{t(b, rb)}</span><span style="color:#60A5FA">{t(c, rc)}</span><span style="color:#F3F5F9">{t(q, rq)}</span></div>' for a, ra, b, rb, c, rc, q, rq in layers)
stats = [('4', 'context bands', 'полосы контекста'), ('22', 'periods in six lanes', 'отрезка в шести дорожках'), ('11', 'slow turns', 'медленных переломов'), ('26', 'dated events', 'событий с датой'), ('70', 'explanations on hover', 'объяснений по наведению')]
stats_html = ''.join(f'<div><div class="stat">{n}</div><div class="cap" style="margin-top:10px;font-size:15px">{t(a, ra)}</div></div>' for n, a, ra in stats)
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px">
{head('One year, one screen', 'Один год — один экран', 'Five time scales|on one axis', 'Пять масштабов времени|на одной оси', 'Astrology works on very different clocks: an exact transit lasts a day, a progression a year, a life stage three years. Instead of separate pages, each scale got its own layer on the same time axis, from the slowest at the top to single days at the bottom.', 'Астрология живёт на очень разных часах: точный транзит длится день, прогрессия — год, этап жизни — три года. Вместо отдельных страниц у каждого масштаба свой слой на одной оси времени: сверху самое медленное, внизу отдельные дни.')}
<div class="card" style="padding:clamp(16px,2vw,24px)"><img class="shot" src="{img('chart')}" alt="{t('Year chart with context bands, six lanes, turns, stage and event dots', 'График года: полосы контекста, шесть дорожек, переломы, этап и точки событий')}" style="box-shadow:none"></div>
<div class="card" style="padding:clamp(20px,3vw,40px)">
<div class="row row4" style="border-top:0;padding-top:0"><span class="lbl">{t('Layer', 'Слой')}</span><span class="lbl">{t('Source', 'Источник')}</span><span class="lbl">{t('Time scale', 'Масштаб')}</span><span class="lbl">{t('Question', 'Вопрос')}</span></div>
{lay_html}
</div>
<div style="display:flex;flex-direction:column;gap:20px"><span class="lbl">{t('What fits into 2026 for the demo chart', 'Что помещается в 2026 год демо-карты')}</span><div class="st5" style="display:grid;gap:24px;grid-template-columns:repeat(5,minmax(0,1fr))">{stats_html}</div></div>
</section>''')

# b5 reading depth --------------------------------------------------------
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px">
{head('Progressive disclosure', 'Постепенное раскрытие', 'Three depths|of reading', 'Три глубины|чтения', 'A dense screen stays calm when each element can be read at the depth the person needs right now, and not deeper.', 'Плотный экран остаётся спокойным, когда каждый элемент можно прочитать на той глубине, которая нужна прямо сейчас, и не глубже.')}
<div class="g3">
<div class="lv"><span class="k">{t('Glance', 'Взгляд')}</span><div class="q">{t('Colour and length', 'Цвет и длина')}</div><p class="p" style="font-size:16px">{t('A long green bar in work and a red one in energy is the whole year in two seconds, before reading a word.', 'Длинный зелёный отрезок в работе и красный в силах — это весь год за две секунды, ещё до чтения.')}</p></div>
<div class="lv"><span class="k">{t('Label', 'Подпись')}</span><div class="q">{t('Two to four plain words', 'Два-четыре простых слова')}</div><p class="p" style="font-size:16px">{t('“a firm position”, “sudden housing changes”. The label appears only when it fits the segment, so nothing overlaps.', '«прочное место», «внезапные перемены с жильём». Подпись появляется, только если помещается в отрезок, поэтому ничего не налезает.')}</p></div>
<div class="lv"><span class="k">{t('Hover', 'Наведение')}</span><div class="q">{t('Dates, advice, reason', 'Даты, совет, причина')}</div><p class="p" style="font-size:16px">{t('Exact dates, what to plan or avoid, and the astrology behind it for those who want to check.', 'Точные даты, что планировать или чего избегать, и астрология за этим для тех, кто хочет проверить.')}</p></div>
</div>
<div class="card" style="padding:clamp(16px,2vw,24px)"><img class="shot" src="{img('tip')}" alt="{t('Tooltip on a work period: dates, what is favourable and the chart reason', 'Подсказка на отрезке работы: даты, что благоприятно и причина по карте')}" style="box-shadow:none"></div>
<div class="card two" style="padding:clamp(24px,3vw,40px);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:32px;align-items:center">
<div style="display:flex;flex-direction:column;gap:14px"><span class="lbl">{t('A dictionary instead of jargon', 'Словарь вместо жаргона')}</span><h3 class="h" style="font-size:clamp(26px,2.8vw,40px)">{t('About 800 phrases, written by hand', 'Около 800 фраз, написанных вручную')}</h3><p class="p" style="font-size:16px">{t('For every planet, sign of contact, chart point and area of life there is its own short phrase, in English and Russian, with feminine and masculine forms in Russian. The same Saturn contact reads “a firm position” for work and “a serious relationship” for love.', 'Для каждой планеты, знака контакта, точки карты и сферы жизни есть своя короткая фраза на английском и русском, в русском — в женском и мужском роде. Один и тот же контакт Сатурна для работы читается как «прочное место», а для любви — как «серьёзные отношения».')}</p></div>
<div style="display:flex;flex-direction:column;gap:12px">
<div class="step" style="padding:18px"><span class="sky">{t('In the sky', 'На небе')}</span><div class="q">{t('Saturn trine MC, Jupiter conjunct MC', 'Сатурн в трине к MC, Юпитер в соединении с MC')}</div></div>
<div class="step" style="padding:18px;border-color:rgba(59,130,246,.35)"><span class="sky" style="color:#60A5FA">{t('In Atria', 'В Atria')}</span><div class="q">{t('Work: a firm position. A good time to look for work, go to interviews, ask for a raise.', 'Работа: прочное место. Хорошее время искать работу, ходить на собеседования, просить повышение.')}</div></div>
</div>
</div>
</section>''')

# b6 below the chart ---------------------------------------------------------
qs = [
    ('What is this year like?', 'Какой это год?', 'The forecast band above the lanes names the main good, hard and turning theme of the year. The chart answers it, so there is no separate summary card.', 'Полоса прогноза над дорожками называет главную хорошую, трудную и переломную тему года. На это отвечает сам график, поэтому отдельной карточки итогов нет.'),
    ('When should I act?', 'Когда действовать?', 'Windows for work, moving and meeting a partner. The strongest window of each kind is starred.', 'Окна для работы, переезда и встречи партнёра. Самое сильное окно каждого вида отмечено звёздочкой.'),
    ('Which days?', 'В какие дни?', 'The luckiest and the hardest days of the year, each with its reason.', 'Самые удачные и самые тяжёлые дни года, у каждого своя причина.'),
    ('What exactly happens?', 'Что именно происходит?', 'The full log, month by month, for those who want every date.', 'Полный журнал по месяцам для тех, кому нужна каждая дата.'),
]
qs_html = ''.join(f'<div><div class="num" style="margin-bottom:10px">0{i + 1}</div><div class="it">{t(a, ra)}</div><p class="p" style="font-size:16px">{t(b, rb)}</p></div>' for i, (a, ra, b, rb) in enumerate(qs))
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px">
{head('Below the chart', 'Под графиком', 'From the broad question|to the exact date', 'От общего вопроса|к точной дате', 'The old page was a 30,000-pixel scroll through every event of seventeen years. Now one year tab drives everything below the chart, and the blocks follow the order in which people actually ask.', 'Старая страница была прокруткой на 30 000 пикселей через все события семнадцати лет. Теперь всё под графиком управляется одной вкладкой года, а блоки идут в том порядке, в каком люди на самом деле спрашивают.')}
<div class="g4">{qs_html}</div>
<div class="two" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:start">
{shot('blocks', 'Year tabs, windows, luckiest and hardest days', 'Вкладки лет, окна, лучшие и тяжёлые дни')}
{shot('months', 'Events by month with a reason for each', 'События по месяцам, у каждого своя причина')}
</div>
</section>''')

# b7 rest of the product -------------------------------------------------------
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px">
{head('The rest of the product', 'Остальной продукт', 'Same rules|on every page', 'Те же правила|на каждой странице', 'The profile is the entry point: two pictures, the matrix and the birth chart, each opening its reading. The globe answers “where” the way the year answers “when”. Every page keeps the same panel, the same colours and the same plain words.', 'Профиль — точка входа: две картинки, матрица и натальная карта, каждая открывает свой разбор. Глобус отвечает на «где» так же, как год отвечает на «когда». На каждой странице та же панель, те же цвета и те же простые слова.')}
<div class="g2">
{shot('profile', 'Profile with the destiny matrix and the birth chart', 'Профиль с матрицей судьбы и натальной картой', 'Profile: two charts, six readings below', 'Профиль: две картинки, под ними шесть разборов')}
{shot('globe', 'Globe with planet lines and cities', 'Глобус с линиями планет и городами', 'Globe: where each planet rises, sets or culminates, with the meaning of every line', 'Глобус: где каждая планета восходит, заходит или в зените, со смыслом каждой линии')}
{shot('matrix', 'Destiny matrix reading', 'Разбор матрицы судьбы', 'A reading: short sections, one idea each', 'Разбор: короткие разделы, по одной мысли в каждом')}
{shot('city', 'City and country reading', 'Разбор «Город и страна»', 'City and country: where life goes easier', 'Город и страна: где жизнь идёт легче')}
</div>
<div style="display:flex;justify-content:center;gap:clamp(16px,4vw,48px);flex-wrap:wrap">
<figure style="margin:0;width:clamp(200px,24vw,300px)"><div class="ph"><img src="{img('m_year')}" alt="{t('My year on a phone', '«Мой год» на телефоне')}"></div><figcaption class="cap" style="text-align:center">{t('On a phone the panel becomes a row of tabs, the chart keeps all six lanes', 'На телефоне панель становится строкой вкладок, а в графике остаются все шесть дорожек')}</figcaption></figure>
<figure style="margin:0;width:clamp(200px,24vw,300px)"><div class="ph"><img src="{img('m_profile')}" alt="{t('Profile on a phone', 'Профиль на телефоне')}"></div><figcaption class="cap" style="text-align:center">{t('Profile: the two charts stack, the readings follow', 'Профиль: две картинки друг под другом, за ними разборы')}</figcaption></figure>
</div>
</section>''')

# b8 how it's built --------------------------------------------------------------
rules = [('Placidus houses', 'Дома Плацидуса'), ('Orbs 3° for Jupiter and Saturn, 2° for the outer planets', 'Орбисы 3° для Юпитера и Сатурна, 2° для высших планет'), ('A standing planet counts ×1.3', 'Стоящая планета весит ×1,3'), ('Eclipses within 3° of a chart point', 'Затмения в пределах 3° от точки карты'), ('Periods under 5 days are dropped', 'Отрезки короче 5 дней отбрасываются'), ('Solar returns for the birthplace', 'Соляры на место рождения'), ('Progressed Moon for life stages', 'Прогрессивная Луна для этапов жизни')]
rules_html = ''.join(f'<span class="chip">{t(a, ra)}</span>' for a, ra in rules)
built = [('Runs in', 'Работает в', 'the browser', 'браузере'), ('Server', 'Сервер', 'none', 'нет'), ('Result', 'Результат', 'one HTML file', 'один HTML-файл'), ('Languages', 'Языки', 'EN and RU', 'EN и RU')]
built_html = ''.join(f'<div class="card" style="padding:22px"><div class="lbl">{t(a, ra)}</div><div style="font-size:22px;font-weight:500;letter-spacing:-0.02em;margin-top:8px">{t(b, rb)}</div></div>' for a, ra, b, rb in built)
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:28px">
<span class="lbl">{t('How it’s built', 'Как это сделано')}</span>
<h2 class="h" style="font-size:clamp(34px,5vw,72px)">{title_br('Everything is calculated|on your device', 'Всё считается|на вашем устройстве')}</h2>
<p class="p">{t('I designed and built Atria with Claude Code. Birth data never leaves the browser: positions come from an astronomy library, the chart is calculated on the spot, and the result can be downloaded as one HTML file that works offline.', 'Atria я спроектировала и собрала с Claude Code. Данные рождения не покидают браузер: положения планет берутся из астрономической библиотеки, карта считается на месте, а результат можно скачать одним HTML-файлом, который работает без интернета.')}</p>
<div class="g4">{built_html}</div>
<div class="card" style="padding:24px"><div class="lbl" style="margin-bottom:12px">{t('Calculation rules', 'Правила расчёта')}</div><div style="display:flex;flex-wrap:wrap;gap:8px">{rules_html}</div></div>
</section>
<section class="card" style="padding:clamp(28px,4vw,56px);display:flex;flex-direction:column;gap:16px">
<span class="lbl">{t('Honest note', 'Честно')}</span>
<p style="margin:0;font-size:clamp(20px,2vw,26px);line-height:1.45;letter-spacing:-0.01em;max-width:900px">{t('Astrology isn’t proven science. The lanes show how classical rules read a chart, not what will happen, and turning those rules into weights and thresholds is my interpretation. The design problem is real either way: a lot of layered data, and a person who wants a plain answer.', 'Астрология — не доказанная наука. Дорожки показывают, как карту читают классические правила, а не что случится, и перевод этих правил в веса и пороги — моя интерпретация. Задача дизайна настоящая в любом случае: много слоёв данных и человек, которому нужен простой ответ.')}</p>
</section>''')

# b9 footer -----------------------------------------------------------------------
blocks.append(f'''<section style="display:flex;flex-direction:column;align-items:center;gap:20px;text-align:center"><h2 class="h" style="font-size:clamp(30px,4vw,56px)">{t('Try it on your own chart', 'Попробуйте на своей карте')}</h2><p class="p" style="text-align:center">{t('Enter a birth date, time and city. Nothing is sent or stored.', 'Введите дату, время и город рождения. Ничего не отправляется и не сохраняется.')}</p><div style="display:flex;gap:12px;flex-wrap:wrap;justify-content:center;align-items:center"><a class="big" href="atria-try.html">{t('Build your own chart', 'Построить свою карту')}</a><a class="pill sec" href="https://github.com/siavolkova/Atria" target="_blank" rel="noopener">GitHub</a></div></section>
<section style="border-top:1px solid rgba(255,255,255,.08);padding-top:48px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap"><div><div class="lbl">{t('Next case', 'Следующий кейс')}</div><a href="Bitlime.dc.html" style="display:block;font-size:clamp(40px,6vw,88px);font-weight:500;letter-spacing:-0.05em;margin-top:8px;text-decoration:none;color:#F3F5F9">Bitlime</a></div><a href="Main.dc.html" class="pill pri">All cases</a></section>''')

t('Atria — case study', 'Atria — кейс')
t('All cases', 'Все кейсы')

TAIL = '''
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"from":{"editor":null,"default":0},"to":{"editor":null,"default":99},"$preview":{"width":1440,"height":11000}}'>
class Component extends DCLogic {
  renderVals() {
    const a = this.props.from ?? 0, z = this.props.to ?? 99;
    const v = {};
    for (let i = 0; i < %d; i++) v['b' + i] = i >= a && i <= z;
    return v;
  }
}
</script>
</body>
</html>
''' % len(blocks)

MOBILE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Atria case — mobile</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{margin:0;background:#0A0D13}
</style>
</helmet>
<div style="width:390px;background:#0A0D13">
<dc-import name="AtriaCase" from="{{a}}" to="{{z}}" hint-size="390px,%dpx"></dc-import>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":390,"height":%d}}'>
class Component extends DCLogic {
  renderVals() { return { a: 0, z: 99 }; }
}
</script>
</body>
</html>
'''


def ru_images(out='/home/claude/design_portfolio_v2/'):
    """The Russian case shows the Russian screens."""
    f = out + 'ru/atria.html'
    s = open(f, encoding='utf-8').read()
    for n, i in B.items():
        if n in ('logo',):
            continue
        s = s.replace(f'../assets/{i}.webp', f'../assets/atria/ru_{n}.webp')
    open(f, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    import sys
    mh = int(sys.argv[1]) if len(sys.argv) > 1 else 16000
    body = ''.join(f'\n<sc-if value="{{{{b{i}}}}}" hint-placeholder-val="{{{{true}}}}">\n{b}\n</sc-if>\n' for i, b in enumerate(blocks))
    open('/home/claude/canvas/project/AtriaCase.dc.html', 'w', encoding='utf-8').write(HEAD + body + TAIL)
    open('/home/claude/canvas/project/AtriaCaseMobile.dc.html', 'w', encoding='utf-8').write(MOBILE % (mh, mh))
    json.dump(T, open('/home/claude/ru/atria_ru.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('blocks', len(blocks), 'strings', len(T))
