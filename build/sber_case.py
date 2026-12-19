"""Generates the Sber case board (canvas) and its Russian strings."""
import json

B = json.load(open('/home/claude/sber_blobs.json'))
img = lambda n: '/_blob/' + B[n]
T = {}  # EN -> RU


def t(en, ru):
    T[en] = ru
    return en


from PIL import Image as _I
_H = {}


def _h(n):
    if n not in _H:
        im = _I.open(f'/home/claude/design_portfolio_v2/assets/sber/{n}.webp'); _H[n] = im.height / im.width * 375
    return _H[n]


def phone(n, h=None, cls='', scroll=False):
    """iPhone 8 body around a 375x667 screen. scroll=True slowly scrolls a long screen."""
    H = _h(n)
    view = 667 if not n.startswith('before') else 375 * 568 / 320
    anim = ''
    if scroll and H > view + 20:
        anim = f' class="run" style="--end:{-(1 - view / H) * 100:.2f}%"'
    return f'<div class="dev"><i class="spk"></i><i class="cam"></i><div class="scr"><img src="{img(n)}" alt=""{anim}></div><i class="home"></i></div>'


def item(title, ru_title, text, ru_text):
    return f'<div><div class="it">{t(title, ru_title)}</div><p class="p" style="font-size:16px">{t(text, ru_text)}</p></div>'


HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Sber — case study</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@300;400;500;600&amp;display=swap" rel="stylesheet">
<style>
body{margin:0;background:#07080C}
a{color:#3FCB5A}a:hover{color:#fff}
.card{border:1px solid transparent;border-radius:16px;background:linear-gradient(160deg,#14151d,#0e0f15) padding-box,linear-gradient(135deg,rgba(255,255,255,.34) 0%,rgba(255,255,255,.07) 22%,rgba(255,255,255,.04) 60%,rgba(33,160,56,.32) 100%) border-box;box-shadow:0 20px 40px rgba(0,0,0,.35)}
.lbl{font-size:14px;color:#8D93A5;letter-spacing:0.01em}
.h{margin:0;font-weight:500;letter-spacing:-0.035em;line-height:1.05;color:#F2F3F7}
.p{margin:0;font-size:18px;line-height:1.6;max-width:720px;color:#B4B9C8}
.it{font-size:20px;color:#F2F3F7;margin-bottom:6px;letter-spacing:-0.01em}
.dev{position:relative;aspect-ratio:423/867;border-radius:14% / 6.8%;background:linear-gradient(145deg,#2b2d33,#111216 55%,#1c1d22);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.16),inset 0 0 0 5px #0b0b0e,0 30px 70px rgba(0,0,0,.5)}
.dev .scr{position:absolute;left:5.67%;right:5.67%;top:11.53%;bottom:11.53%;overflow:hidden;background:#fff;border-radius:1px}
.dev .scr img{display:block;width:100%;height:auto}
.dev .scr img.run{animation:devscroll 18s ease-in-out 1.5s infinite alternate}
@keyframes devscroll{0%,8%{transform:translateY(0)}92%,100%{transform:translateY(var(--end))}}
.dev .spk{position:absolute;top:5.4%;left:50%;width:18%;height:.75%;transform:translateX(-50%);border-radius:9px;background:#050507;box-shadow:inset 0 1px 1px rgba(255,255,255,.08)}
.dev .cam{position:absolute;top:5.15%;left:31%;width:2.6%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 40% 40%,#2a3550,#050507 60%)}
.dev .home{position:absolute;bottom:2.9%;left:50%;width:15.5%;aspect-ratio:1;transform:translateX(-50%);border-radius:50%;background:#0d0e11;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.12)}
@media (prefers-reduced-motion:reduce){.dev .scr img.run{animation:none}}
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.pill{display:inline-flex;align-items:center;justify-content:center;height:48px;padding:0 22px;border-radius:10px;font:400 15px 'Onest',sans-serif;text-decoration:none}
.pri{background:linear-gradient(135deg,#3FCB5A,#1A8F33);color:#fff;box-shadow:0 8px 24px rgba(0,0,0,.35)}.pri:hover{color:#fff;filter:brightness(1.06)}
.acc{color:#3FCB5A}
.stat{font-size:clamp(40px,4.4vw,72px);font-weight:500;letter-spacing:-0.04em;line-height:1;color:#3FCB5A}
.q{font-size:20px;line-height:1.45;color:#F2F3F7;padding:14px 0;border-top:1px solid rgba(255,255,255,.08)}
.cap{font-size:14px;color:#8D93A5;margin-top:14px}
.big{display:inline-flex;align-items:center;justify-content:center;padding:13px 32px 15px;border-radius:999px;background:#21A038;color:#fff;text-decoration:none;font-size:24px;font-weight:500;letter-spacing:-.02em;line-height:1;box-shadow:0 20px 60px rgba(0,0,0,.35)}.big:hover{color:#fff;filter:brightness(1.08)}
@media (max-width:900px){.g2,.g3,.g4,.two{grid-template-columns:minmax(0,1fr)!important}.wm{font-size:120px!important}.hideM{display:none!important}.big{font-size:18px;padding:12px 22px 14px}}
</style>
</helmet>
<div style="font-family:'Onest',sans-serif;letter-spacing:0.012em;color:#ECEEF4;background:radial-gradient(1100px 700px at 18% -6%,rgba(33,160,56,.24),transparent 60%),radial-gradient(800px 560px at 95% 2%,rgba(10,110,50,.22),transparent 60%),#07080C;padding:24px max(clamp(16px,6vw,96px),calc((100% - 1240px) / 2)) 96px;box-sizing:border-box;position:relative;overflow:hidden;display:flex;flex-direction:column;gap:96px">
'''

blocks = []

# b0 hero
blocks.append(f'''<div aria-hidden="true" class="wm" style="position:absolute;left:50%;top:96px;transform:translateX(-50%);font-size:clamp(140px,24vw,360px);font-weight:500;letter-spacing:-0.06em;line-height:0.85;pointer-events:none;white-space:nowrap"><span style="display:block;color:rgba(255,255,255,0.045);-webkit-text-stroke:1px rgba(255,255,255,0.1)">Sber</span><span style="position:absolute;inset:0;color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,0.75);-webkit-mask-image:linear-gradient(135deg,#000 0%,transparent 38%);mask-image:linear-gradient(135deg,#000 0%,transparent 38%)">Sber</span><span style="position:absolute;inset:0;color:transparent;-webkit-text-stroke:1.5px rgba(63,203,90,0.75);-webkit-mask-image:linear-gradient(135deg,transparent 62%,#000 100%);mask-image:linear-gradient(135deg,transparent 62%,#000 100%)">Sber</span></div><header style="position:relative;display:flex;justify-content:space-between;align-items:center;font-size:14px"><a href="Main.dc.html" style="color:#B4B9C8;text-decoration:none">All cases</a><span style="color:#8D93A5">{t('Outside Digital · Fintech · iOS', 'Outside Digital · Финтех · iOS')}</span></header><section style="position:relative;padding-top:clamp(24px,calc(14vw - 40px),170px);display:flex;flex-direction:column;align-items:center;text-align:center;gap:22px"><h1 class="h" style="font-size:clamp(40px,6vw,88px)">{t('A brokerage account', 'Брокерский счёт,')}<br>{t('you can read at a glance', 'понятный с одного взгляда')}</h1><p style="margin:0;font-size:20px;line-height:1.5;color:#B4B9C8;max-width:680px">{t('Redesign of the brokerage account card and the asset card in SberInvestor, the mobile terminal for Sber’s retail investors.', 'Редизайн карточки брокерского счёта и карточки актива в СберИнвесторе — мобильном терминале для частных инвесторов Сбера.')}</p><a class="big" href="sber-prototype.html" style="margin-top:8px">{t('Open interactive prototype', 'Открыть интерактивный прототип')}</a><div style="display:flex;justify-content:center;align-items:flex-start;gap:clamp(16px,3vw,40px);margin-top:40px;width:100%"><div class="hideM" style="width:clamp(180px,22vw,290px);margin-top:70px">{phone('invest', 560, 'fade')}</div><div style="width:clamp(220px,24vw,310px)">{phone('account', scroll=True)}</div><div class="hideM" style="width:clamp(180px,22vw,290px);margin-top:70px">{phone('stock', 560, 'fade')}</div></div></section><section class="g4" style="position:relative"><div><div class="lbl">{t('Role', 'Роль')}</div><div style="font-size:18px;margin-top:8px;line-height:1.4">{t('Product designer. The account card and the asset card were mine from brief to handoff', 'Продуктовый дизайнер. Карточка счёта и карточка актива — моя зона от постановки задачи до передачи в разработку')}</div></div><div><div class="lbl">{t('Team', 'Команда')}</div><div style="font-size:18px;margin-top:8px;line-height:1.4">{t('Outside Digital, about six people: art director, project manager, developers', 'Outside Digital, около шести человек: арт-директор, менеджер проекта, разработчики')}</div></div><div><div class="lbl">{t('Product', 'Продукт')}</div><div style="font-size:18px;margin-top:8px;line-height:1.4">{t('SberInvestor for iOS, built on Sber’s design system', 'СберИнвестор для iOS, на дизайн-системе Сбера')}</div></div><div><div class="lbl">{t('Results', 'Результаты')}</div><div style="font-size:18px;margin-top:8px;line-height:1.4">{t('+28% account top-ups, +17% trades, CSAT +9 pp', '+28% пополнений счёта, +17% сделок, CSAT +9 п. п.')}</div></div></section>''')

# b1 problem
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center"><span class="lbl">{t('The problem', 'Проблема')}</span><h2 class="h" style="font-size:clamp(34px,5vw,72px)">{t('Key screens did not help', 'Ключевые экраны не помогали')}<br>{t('people decide', 'принять решение')}</h2></div><div class="g2"><article class="card" style="padding:32px"><div class="it">{t('Brokerage account card', 'Карточка брокерского счёта')}</div><p class="p" style="font-size:16px">{t('Low conversion to top-ups. The portfolio was split by market: stock, currency, derivatives and over-the-counter, each on its own screen. Seeing the whole picture took four or more transitions and keeping numbers in your head.', 'Низкая конверсия в пополнение. Портфель был разбит по рынкам: фондовый, валютный, срочный, внебиржевой — каждый на отдельном экране. Чтобы увидеть картину целиком, нужно было сделать 4+ перехода и держать цифры в голове.')}</p></article><article class="card" style="padding:32px"><div class="it">{t('Asset card', 'Карточка актива')}</div><p class="p" style="font-size:16px">{t('Low conversion to trades. The screen did not give enough to judge an instrument, so people went to Google Finance, Investing.com or Tinkoff to decide whether to buy or sell.', 'Низкая конверсия в сделку. Экрана не хватало, чтобы оценить инструмент: за решением «купить или продать» пользователи уходили в Google Finance, Investing.com и Тинькофф.')}</p></article></div><div class="g4">{phone('before1')}{phone('before2')}{phone('before4', 568, 'fade')}{phone('before3')}</div><div class="cap" style="text-align:center;margin-top:-16px">{t('Before: one screen per market, weak hierarchy, a red label as the only warning.', 'До: отдельный экран на каждый рынок, слабая иерархия, красная надпись как единственное предупреждение.')}</div></section>''')

# b2 approach
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center"><span class="lbl">{t('Approach', 'Подход')}</span><h2 class="h" style="font-size:clamp(34px,5vw,72px)">{t('Three questions', 'Три вопроса')}<br>{t('for every screen', 'на каждый экран')}</h2><p class="p" style="text-align:center">{t('For both screens I wrote down the questions a person opens them with, then built the hierarchy top-down around those questions, not around markets or asset types.', 'Для обоих экранов я сформулировала вопросы, с которыми человек их открывает, и выстроила иерархию сверху вниз вокруг этих вопросов, а не вокруг рынков и типов активов.')}</p></div><div class="g2"><article class="card" style="padding:32px"><div class="lbl" style="margin-bottom:10px">{t('Account card', 'Карточка счёта')}</div><div class="q">{t('How much money do I have?', 'Сколько у меня денег?')}</div><div class="q">{t('Am I earning or losing?', 'Я зарабатываю или теряю?')}</div><div class="q">{t('What exactly pulls it up or down?', 'Что именно тянет вверх или вниз?')}</div></article><article class="card" style="padding:32px"><div class="lbl" style="margin-bottom:10px">{t('Asset card', 'Карточка актива')}</div><div class="q">{t('What is this instrument, and is it worth my attention?', 'Что это за инструмент и стоит ли он внимания?')}</div><div class="q">{t('Do I hold it, and at what price?', 'Есть ли он у меня и по какой цене?')}</div><div class="q">{t('Buy or sell?', 'Купить или продать?')}</div></article></div><article class="card" style="padding:28px 32px"><div class="it">{t('Where my part ended', 'Где заканчивалась моя часть')}</div><p class="p" style="font-size:16px;max-width:none">{t('Our team owned the brokerage account cells, the account card and the asset card. The Investments showcase, money withdrawal (the CIB team), help pages on the website and closing an IIS (planned for Q3) belonged to other teams: my flows link into them and are marked that way in the file.', 'Наша команда отвечала за ячейки брокерских счетов, карточку счёта и карточку актива. Витрина инвестиций, вывод денег (команда CIB), страницы помощи на сайте и закрытие ИИС (запланировано на Q3) — зоны других команд: мои флоу ведут в них, и в файле это помечено.')}</p></article></section>''')

# b3 account card
items3 = ''.join([
    item('One screen instead of four', 'Один экран вместо четырёх', 'All assets on one screen, grouped by instrument type. People think in stocks and bonds, not in stock and over-the-counter markets: that split is exchange architecture they do not need.', 'Все активы на одном экране, сгруппированы по типу инструмента. Человек думает категориями «акции» и «облигации», а не «фондовый» и «внебиржевой рынок»: это техническая архитектура биржи, которая ему не нужна.'),
    item('Group order', 'Порядок групп', 'Currency, stocks, bonds, funds, derivatives: from simple to complex, from mass to specialised. Most people find theirs at the top and never scroll down to futures.', 'Валюта, акции, облигации, фонды, срочный рынок: от простого к сложному, от массового к специальному. Большинство находит своё наверху и не листает до фьючерсов.'),
    item('Portfolio chart', 'График портфеля', 'Open by default on the first visit, three periods and three fixed reference lines. The state is remembered between sessions. Dynamics is the second question after the amount, and a line answers it faster than a number.', 'Раскрыт по умолчанию при первом заходе, три периода и три фиксированные опорные линии. Состояние запоминается между сессиями. Динамика — второй вопрос после суммы, и линия отвечает на него быстрее, чем число.'),
    item('Top up without commission', 'Пополнить без комиссии', 'Two actions right on the account: top up and answers. In UX tests people were anxious about hidden fees on top-up, so “without commission” is a UX decision, not marketing.', 'Два действия прямо на счёте: пополнить и ответы на вопросы. На UX-тестах пополнение вызывало тревогу из-за скрытых комиссий, поэтому «без комиссии» — UX-решение, а не маркетинг.'),
])
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center"><span class="lbl">{t('Brokerage account card', 'Карточка брокерского счёта')}</span><h2 class="h" style="font-size:clamp(34px,5vw,72px)">{t('The whole portfolio,', 'Весь портфель')}<br>{t('one scroll', 'в одной прокрутке')}</h2></div><div class="two" style="display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:56px;align-items:start"><div>{phone('account', scroll=True)}</div><div style="display:flex;flex-direction:column;gap:32px;padding-top:12px">{items3}<div class="g2" style="margin-top:8px">{phone('account_collapsed', 330, 'fade')}{phone('topup', 330)}</div><div class="cap" style="margin-top:0">{t('Chart collapsed, and the top-up form with the account and market already filled in.', 'Свёрнутый график и форма пополнения с уже подставленными счётом и площадкой.')}</div></div></div></section>''')

# b4 hard states
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center"><span class="lbl">{t('Hard states', 'Сложные состояния')}</span><h2 class="h" style="font-size:clamp(34px,5vw,72px)">{t('Margin requirement', 'Маржинальное требование')}<br>{t('and position closure', 'и закрытие позиций')}</h2><p class="p" style="text-align:center">{t('Before, a red label under the market name was the only signal: people saw it but did not know what to do. Now there are two levels. An orange banner on the account, visible on opening, and a separate screen that explains each market with a direct “Top up account”.', 'Раньше единственным сигналом была красная надпись под названием рынка: человек её видел, но не понимал, что делать. Теперь уровней два: оранжевый баннер на счёте, заметный сразу при открытии, и отдельный экран с объяснением по каждому рынку и прямой кнопкой «Пополнить счёт».')}</p></div><div class="g4">{phone('margin', 560, 'fade')}{phone('margin_details', 560, 'fade')}{phone('closing', 560, 'fade')}{phone('closing_details', 560)}</div><div class="g2"><div class="item">{item('Orange, not red', 'Оранжевый, а не красный', 'Red means an error, orange means a warning. The difference in how it feels changes how fast and how well people react.', 'Красный — ошибка, оранжевый — предупреждение. Разница в восприятии влияет на скорость и качество реакции.')}</div><div class="item">{item('Legal text stays whole', 'Юридический текст целиком', 'The bank’s notice cannot be shortened, so the task was to fit it in without breaking the screen: one person needs only the banner, another needs the full explanation.', 'Уведомление банка нельзя сокращать, поэтому задача была встроить его, не ломая экран: одному достаточно баннера с кнопкой, другому нужно полное объяснение.')}</div></div></section>''')

# b5 asset card
items5 = ''.join([
    item('Tabs follow the instrument', 'Табы под тип инструмента', 'Stock: overview, metrics, analytics, dividends. Bond: overview, coupons, order book, news, history. Beginners stay on the overview, experienced investors go deeper.', 'Акция: обзор, показатели, аналитика, дивиденды. Облигация: обзор, купоны, стакан, новости, история. Новичок остаётся на обзоре, опытный инвестор идёт глубже.'),
    item('Order book line under the chart', 'Стакан прямо под графиком', 'The best bid and ask right now, without leaving the card. It answers “at what price can I actually buy or sell”.', 'Лучшие цены покупки и продажи прямо сейчас, без перехода в отдельный раздел. Одна строка отвечает на вопрос «по какой цене я реально куплю или продам».'),
    item('Market data apart from mine', 'Рынок отдельно от моей позиции', 'Market data sits under the chart, the person’s position in its own “Asset in portfolio” block. “What is Gazprom worth?” and “what is my Gazprom worth?” are different questions.', 'Рыночные данные — под графиком, позиция человека — в отдельном блоке «Актив в портфеле». «Сколько стоит Газпром?» и «сколько стоит мой Газпром?» — разные вопросы.'),
    item('Day statistics', 'Статистика дня', 'The day’s low and high with a marker for the current price. Where the price sits in the range is visible without comparing numbers.', 'Минимум и максимум дня с отметкой текущей цены. Положение цены в диапазоне видно без сравнения чисел.'),
    item('Rubles or percent for bonds', 'Рубли или проценты для облигаций', 'Bonds trade as a percent of par, beginners think in rubles. One toggle next to the price serves both.', 'Облигации торгуются в процентах от номинала, а новичок думает в рублях. Один переключатель рядом с ценой закрывает обе потребности.'),
    item('Sell and Buy are equal', '«Продать» и «Купить» на равных', 'Before, Buy was a green button and Sell a text link: the interface pushed to buy. Now two equal buttons are fixed at the bottom, within thumb reach on any tab.', 'Раньше «Купить» была зелёной кнопкой, а «Продать» — текстовой ссылкой: интерфейс подталкивал к покупке. Теперь две равные кнопки закреплены внизу, в зоне большого пальца на любом табе.'),
])
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center"><span class="lbl">{t('Asset card', 'Карточка актива')}</span><h2 class="h" style="font-size:clamp(34px,5vw,72px)">{t('Enough to decide', 'Достаточно, чтобы решить')}<br>{t('without leaving the app', 'не выходя из приложения')}</h2></div><div class="g4">{phone('stock', scroll=True)}{phone('bond', scroll=True)}{phone('fund', 600, 'fade')}{phone('currency', 600, 'fade')}</div><div class="cap" style="text-align:center;margin-top:-16px">{t('Stock, bond, fund and currency: one structure, blocks adapted to the instrument.', 'Акция, облигация, фонд и валюта: одна структура, блоки под тип инструмента.')}</div><div class="g3">{items5}</div><div class="g4">{phone('metrics', 520, 'fade')}{phone('coupons', 520)}{phone('book', 520)}{phone('news', 520)}</div><div class="cap" style="text-align:center;margin-top:-16px">{t('Metrics, coupons, order book and news tabs.', 'Табы «Показатели», «Купоны», «Стакан» и «Новости».')}</div></section>''')

def shot(n, cap, ru, dark=False):
    return f'<figure style="margin:0"><div style="border-radius:16px;overflow:hidden;background:{"#111" if dark else "#fff"};box-shadow:0 0 0 1px rgba(255,255,255,.08)"><img src="{img(n)}" alt="" style="display:block;width:100%;height:auto"></div><figcaption class="cap" style="margin-top:10px">{t(cap, ru)}</figcaption></figure>'


bars = ''.join([
    shot('bar_guest', 'Not signed in: Sign in, and an alert that quotes are delayed by 15 minutes', 'Не авторизован: «Войти» и алерт о задержке котировок на 15 минут'),
    shot('bar_noacc', 'No brokerage account: Open account leads to Sber Online', 'Нет брокерского счёта: «Открыть счёт» ведёт в СБОЛ'),
    shot('bar_buy', 'Not in the portfolio: only Buy', 'Инструмента нет в портфеле: только «Купить»'),
    shot('bar_both', 'In the portfolio: Sell and Buy, equal', 'Инструмент есть в портфеле: «Продать» и «Купить» на равных'),
    shot('bar_sellonly', 'The broker restricted buying: only Sell, the reason in an alert on top', 'Брокер ограничил покупку: только «Продать», причина в алерте сверху'),
    shot('bar_complex', 'Complex instrument, test not passed: How to buy?', 'Сложный инструмент, тест не пройден: «Как купить?»'),
])
alerts = ''.join([
    shot('alert_start', 'Countdown to the start of trading', 'Отсчёт до начала торгов'),
    shot('alert_end', 'Countdown to the end of trading', 'Отсчёт до конца торгов'),
    shot('alert_other', 'Trading unavailable, with the reason', 'Торги недоступны, с причиной'),
    shot('alert_start_d', 'Dark theme', 'Тёмная тема', True),
    shot('alert_end_d', 'Dark theme', 'Тёмная тема', True),
    shot('alert_other_d', 'Dark theme', 'Тёмная тема', True),
])
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center"><span class="lbl">{t('Edge states', 'Граничные состояния')}</span><h2 class="h" style="font-size:clamp(34px,5vw,72px)">{t('The action bar knows', 'Кнопки знают,')}<br>{t('who is looking', 'кто смотрит')}</h2><p class="p" style="text-align:center">{t('The bottom of the asset card changes with the person’s situation. If an instrument is not traded right now, there is no button at all: an alert on top says why, so nobody taps into an order that cannot go through.', 'Низ карточки актива меняется в зависимости от ситуации человека. Если инструмент сейчас не торгуется, кнопки нет вовсе: алерт сверху объясняет причину, чтобы никто не нажимал на заявку, которая не пройдёт.')}</p></div><div class="g3">{bars}</div><div class="g3">{alerts}</div><div class="g3"><div>{item('Tabs that fail politely', 'Табы, которые честно падают', 'Each tab has its own error: no internet, or another reason with a Refresh button. The rest of the card stays usable.', 'У каждого таба своя ошибка: нет интернета или другая причина с кнопкой «Обновить». Остальная карточка продолжает работать.')}</div><div>{item('Filled icons mean “you set this”', 'Закрашенная иконка — «вы это включили»', 'If the asset is in favorites or has a price alert, the star or the bell in the header is filled.', 'Если актив в избранном или на него стоит уведомление о цене, звезда или колокольчик в шапке закрашены.')}</div><div>{item('A choice that sticks', 'Выбор запоминается', 'Rubles or percent for a bond is saved and used everywhere bonds appear, not only on this card.', 'Выбор «в рублях или в процентах» для облигаций сохраняется и работает везде, где показаны облигации, а не только в этой карточке.')}</div></div></section>''')

blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center"><span class="lbl">{t('Dark theme and the chart', 'Тёмная тема и график')}</span><h2 class="h" style="font-size:clamp(34px,5vw,72px)">{t('Readable in both themes', 'Читается в обеих темах')}</h2><p class="p" style="text-align:center">{t('Every account and chart state was drawn in light and dark. The portfolio chart opens full screen in landscape, with month, quarter and half-year, and the value marker placed so it never sits on the edge of the plot.', 'Каждое состояние счёта и графика нарисовано в светлой и тёмной теме. График портфеля раскрывается на весь экран в горизонтальной ориентации с периодами месяц, квартал, полгода, а метка стоимости ставится так, чтобы не упираться в край области графика.')}</p></div><div class="two" style="display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:40px;align-items:center"><div>{phone('account_dark', scroll=True)}</div><div>{shot('chart_land', 'Full-screen portfolio chart in landscape', 'Полноэкранный график портфеля в горизонтальной ориентации')}</div></div></section>''')

# b6 results
blocks.append(f'''<section style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center"><span class="lbl">{t('Results', 'Результаты')}</span><h2 class="h" style="font-size:clamp(34px,5vw,72px)">{t('What changed after release', 'Что изменилось после релиза')}</h2></div><div class="g3"><article class="card" style="padding:32px"><div class="stat">+28%</div><p class="p" style="font-size:16px;margin-top:14px">{t('account top-up conversion: the “Top up without commission” button removed a step and the anxiety around it', 'конверсия в пополнение счёта: кнопка «Пополнить без комиссии» убрала лишний шаг и тревогу вокруг действия')}</p></article><article class="card" style="padding:32px"><div class="stat">+17%</div><p class="p" style="font-size:16px;margin-top:14px">{t('conversion to trades from the asset card: a shorter path from “opened” to “done”', 'конверсия в сделку из карточки актива: путь от «открыл» до «совершил» стал короче')}</p></article><article class="card" style="padding:32px"><div class="stat">+9 pp</div><p class="p" style="font-size:16px;margin-top:14px">{t('CSAT of the investment section, from a survey built into the section', 'CSAT раздела инвестиций по встроенному опросу')}</p></article></div><div class="g3"><div>{item('Fewer support questions', 'Меньше обращений', 'People asked less about navigation and where to find data.', 'Пользователи реже спрашивали про навигацию и поиск данных в разделе.')}</div><div>{item('People stay in the app', 'Остаются в приложении', 'Instead of leaving for external services, people explore the instruments inside the product.', 'Вместо внешних сервисов пользователи изучают инструменты внутри продукта.')}</div><div>{item('Faster to the target action', 'Быстрее к целевому действию', 'Extra steps between opening an account and completing a trade are gone.', 'Убраны лишние шаги между открытием счёта и завершением сделки.')}</div></div></section>''')

# b7 footer
blocks.append(f'''<section style="display:flex;flex-direction:column;align-items:center;gap:20px;text-align:center"><h2 class="h" style="font-size:clamp(30px,4vw,56px)">{t('Try the screens yourself', 'Попробуйте сами')}</h2><a class="big" href="sber-prototype.html">{t('Open interactive prototype', 'Открыть интерактивный прототип')}</a></section><section style="border-top:1px solid rgba(255,255,255,.08);padding-top:48px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap"><div><div class="lbl">{t('Next case', 'Следующий кейс')}</div><a href="LenovoCase.dc.html" style="display:block;font-size:clamp(40px,6vw,88px);font-weight:500;letter-spacing:-0.05em;margin-top:8px;text-decoration:none;color:#F2F3F7">Lenovo</a></div><a href="Main.dc.html" class="pill pri">All cases</a></section>''')

t('Sber — case study', 'Сбер — кейс')
t('Brokerage app · iOS', 'Брокерское приложение · iOS')
t('Brokerage app · HTML · CSS · JavaScript', 'Брокерское приложение · HTML · CSS · JavaScript')
t('Fintech · Brokerage app', 'Финтех · Брокерское приложение')

TAIL = '''
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"from":{"editor":null,"default":0},"to":{"editor":null,"default":99},"$preview":{"width":1440,"height":9000}}'>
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

body = ''.join(f'\n<sc-if value="{{{{b{i}}}}}" hint-placeholder-val="{{{{true}}}}">\n{b}\n</sc-if>\n' for i, b in enumerate(blocks))
open('/home/claude/canvas/project/SberCase.dc.html', 'w').write(HEAD + body + TAIL)
json.dump(T, open('/home/claude/ru/sber_ru.json', 'w'), ensure_ascii=False, indent=0)
print('blocks', len(blocks), 'strings', len(T))


PROTO_RU = {
    'Case study': 'Кейс',
    'SberInvestor: account and asset cards': 'СберИнвестор: карточки счёта и актива',
    'A clickable prototype assembled from the final screens. Start in Sber Online’s Investments tab and open any account.': 'Кликабельный прототип из финальных экранов. Начните с вкладки «Инвестиции» в Сбербанк Онлайн и откройте любой счёт.',
    'Open the first brokerage account: the whole portfolio on one screen': 'Откройте первый брокерский счёт: весь портфель на одном экране',
    'Tap “Top up without commission” or “Answers”': 'Нажмите «Пополнить без комиссии» или «Ответы на вопросы»',
    'Open a stock, a bond, a fund or the dollar position': 'Откройте акцию, облигацию, фонд или доллары',
    'Switch the asset card tabs: metrics, coupons, order book, news': 'Переключайте табы карточки: показатели, купоны, стакан, новости',
    'Go back and open the account with a margin requirement': 'Вернитесь и откройте счёт с маржинальным требованием',
    'The home button takes you back to the start': 'Кнопка «Домой» возвращает в начало',
    'Start over': 'Начать заново',
    'Show tap areas': 'Показать зоны нажатия',
    'Tapping outside a tap area highlights where you can go.': 'Нажатие мимо активной зоны подсвечивает, куда можно перейти.',
}


def ru_images(out='/home/claude/design_portfolio_v2/'):
    """The Russian case shows the Russian screens: swap each English screen for its Russian render."""
    f = out + 'ru/sber.html'
    s = open(f, encoding='utf-8').read()
    for n, i in B.items():
        if n.startswith('before'):
            continue
        s = s.replace(f'../assets/{i}.webp', f'../assets/sber/{n}.webp')
    open(f, 'w', encoding='utf-8').write(s)


def proto_ru(out='/home/claude/design_portfolio_v2/'):
    s = open(out + 'sber-prototype.html', encoding='utf-8').read()
    for en, ru in PROTO_RU.items():
        s = s.replace('>' + en + '<', '>' + ru + '<')
    s = s.replace('<html lang="en">', '<html lang="ru">').replace('href="sber.html"', 'href="sber.html"')
    s = s.replace('<span class="btn on" style="cursor:default">EN</span><a class="btn" href="ru/sber-prototype.html">RU</a>', '<a class="btn" href="../sber-prototype.html">EN</a><span class="btn on" style="cursor:default">RU</span>')
    s = s.replace('href="assets/', 'href="../assets/')
    s = s.replace("const A = (RU ? '../' : '') + 'assets/sber/en/'", "const A = '../assets/sber/'")
    s = s.replace('<title>SberInvestor — interactive prototype</title>', '<title>СберИнвестор — интерактивный прототип</title>')
    open(out + 'ru/sber-prototype.html', 'w', encoding='utf-8').write(s)
