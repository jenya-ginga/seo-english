# -*- coding: utf-8 -*-
"""Lesson 19 — English through differences in meaning (Pool No. 2): 15 pairs of easily confused forms and words.

Source: the team file "ПУЛ № 2. Английский через смысловые различия" (15 pairs, each with an "опора" question,
a one-line rule per form and short examples). The source examples are kept as they are; the Russian is made
gender-neutral. What is added: SEO-context examples, one typical mistake per pair where it is real, a reading
table for contractions and tricky words, a choose-the-form drill and client questions to answer aloud.
Grammar notes beyond the source are limited to rules that are standard (marked "Дополнительно").
"""
import os
from build import page, section, accordion, compare_card

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def e(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace("'", "&rsquo;")


def q(s):
    return "&ldquo;" + e(s) + "&rdquo;"


def pairs_list(pairs):
    items = "".join(f'<li><span class="en">{e(en)}</span><span class="ru">— {e(ru)}</span></li>' for en, ru in pairs)
    return f'<ul class="phrase-list">{items}</ul>'


def say_block(en, ru, label="скажите вслух"):
    return (f'<div class="example-block" style="margin-top:14px;"><span class="tag-role">{label}</span><br>'
            f'<span class="en">{q(en)}</span><span class="ru">— {e(ru)}</span></div>')


def table(headers, rows_html):
    th = "".join(f"<th>{h}</th>" for h in headers)
    return f'<div class="table-scroll"><table><thead><tr>{th}</tr></thead><tbody>{rows_html}</tbody></table></div>'


def seocell(pairs):
    """SEO example column: English sentence and its Russian translation under it"""
    return "".join(
        f'<span class="en" style="display:block; font-size:15px !important;">{e(en)}</span>'
        f'<span class="ru-sub" style="display:block; font-size:12.5px; margin-bottom:8px;">{e(ru)}</span>'
        for en, ru in pairs)


# ================================================================ the 15 pairs
# forms: [(FORM, meaning_ru, example_en, example_ru)]  — meanings and first examples are from the source
# more: extra source examples; seo: SEO-context examples; wrong/right: typical mistake; note: extra rule
PAIRS = [
  dict(title="SAW vs HAVE SEEN", sub="конкретное время или факт опыта",
    anchor="Есть конкретное время в прошлом или мы просто говорим о факте опыта?",
    forms=[("SAW", "событие произошло в определённое время в прошлом", "I saw him yesterday.", "Я видел его вчера."),
           ("HAVE SEEN", "факт того, что ты когда-либо это видел; когда именно, неважно", "I have seen him before.", "Я уже видел его раньше.")],
    more=[("Did you see this movie last week?", "Ты смотрел этот фильм на прошлой неделе?"),
          ("Have you seen this movie?", "Ты вообще смотрел этот фильм?")],
    seo=[("We saw a traffic drop on Monday.", "Мы увидели падение трафика в понедельник."),
         ("We have seen this issue on other projects.", "Мы уже встречали такую проблему на других проектах.")],
    wrong=("We have seen the drop yesterday.", "We saw the drop yesterday."),
    note="Слова «yesterday, last week, in March, on Monday, two days ago» всегда тянут за собой прошедшее простое (saw). Слова «ever, never, before, already» подходят к have seen.",
    remember="SAW = когда именно? HAVE SEEN = был ли такой опыт?",
    say=("We saw the problem on Monday, and we have seen it before.", "Мы увидели проблему в понедельник, и мы уже встречали её раньше.")),

  dict(title="DID vs HAVE DONE", sub="прошлое событие или результат сейчас",
    anchor="Рассказываем о прошлом событии или сообщаем о результате, актуальном сейчас?",
    forms=[("DID", "действие произошло в прошлом", "I did my homework yesterday.", "Я сделал домашнее задание вчера."),
           ("HAVE DONE", "действие уже выполнено, и результат важен сейчас", "I have done my homework.", "Я уже сделал домашнее задание.")],
    more=[("Did you finish the report yesterday?", "Ты закончил отчёт вчера?"),
          ("Have you finished the report?", "Ты уже закончил отчёт?")],
    seo=[("We did the audit in March.", "Мы сделали аудит в марте."),
         ("We have done the audit, and the report is ready.", "Мы сделали аудит, и отчёт готов.")],
    remember="DID = событие в прошлом. HAVE DONE = результат уже есть.",
    say=("We have finished the audit. We did it last week.", "Мы закончили аудит. Мы сделали его на прошлой неделе.")),

  dict(title="DID vs WAS DOING", sub="факт действия или процесс",
    anchor="Действие как событие или действие в процессе?",
    forms=[("DID", "просто факт совершения действия", "I cooked dinner yesterday.", "Я приготовил ужин вчера."),
           ("WAS DOING", "действие было в процессе в определённый момент прошлого", "I was cooking dinner at 7.", "Я готовил ужин в семь.")],
    seo=[("We published the article on Friday.", "Мы опубликовали статью в пятницу."),
         ("At 10 a.m. we were checking the redirects.", "В десять утра мы проверяли редиректы."),
         ("We were publishing the pages when the server went down.", "Мы публиковали страницы, когда сервер упал.")],
    note="Дополнительно: was doing часто описывает процесс, который прервало другое событие. Прерывающее событие стоит в прошедшем простом (went down).",
    remember="DID = сделали. WAS DOING = были в процессе.",
    say=("At noon we were checking the sitemap.", "В полдень мы проверяли карту сайта.")),

  dict(title="WAS vs HAVE BEEN", sub="прошлый период или опыт до настоящего",
    anchor="Прошлый период или жизненный опыт до настоящего?",
    forms=[("WAS", "состояние или местонахождение в прошлом", "I was in London last year.", "Я был в Лондоне в прошлом году."),
           ("HAVE BEEN", "опыт, который есть к настоящему моменту", "I have been to London.", "Я бывал в Лондоне.")],
    seo=[("I was on the call yesterday.", "Я был на звонке вчера."),
         ("I have been on calls with this client before.", "Я уже участвовал в звонках с этим клиентом.")],
    note="Дополнительно: have been с for или since говорит о состоянии, которое продолжается до сейчас: «The site has been in the top three since March» (сайт в топ-3 с марта и сейчас там).",
    remember="WAS = в прошлом, закончено. HAVE BEEN = был хотя бы раз или остаётся до сих пор.",
    say=("The page was in the top five last year. It has been there since March.", "Страница была в топ-5 в прошлом году. Она там с марта.")),

  dict(title="HAVE DONE vs HAVE BEEN DOING", sub="результат или длительность",
    anchor="Результат или продолжительность процесса?",
    forms=[("HAVE DONE", "действие завершено", "I have cleaned the house.", "Я убрал дом."),
           ("HAVE BEEN DOING", "действие продолжается или продолжалось до недавнего времени; важна его длительность", "I have been cleaning the house for two hours.", "Я убираюсь уже два часа.")],
    seo=[("We have updated the page.", "Мы обновили страницу."),
         ("We have been updating the pages for two hours.", "Мы обновляем страницы уже два часа.")],
    note="Вопрос «How long…?» и слова «for / since» чаще всего требуют have been doing.",
    remember="HAVE DONE = готово. HAVE BEEN DOING = как долго это идёт.",
    say=("We have been checking the links all morning. We have found three broken ones.", "Мы проверяем ссылки всё утро. Мы нашли три битых.")),

  dict(title="USED TO vs USUALLY", sub="привычка в прошлом или сейчас",
    anchor="Привычка в прошлом или привычка сейчас?",
    forms=[("USED TO", "раньше было привычно, сейчас уже не так", "I used to drink coffee.", "Раньше я пил кофе."),
           ("USUALLY", "обычно происходит сейчас", "I usually drink coffee.", "Я обычно пью кофе.")],
    seo=[("This page used to rank in the top five.", "Эта страница раньше была в топ-5."),
         ("Now we usually report once a month.", "Сейчас мы обычно отчитываемся раз в месяц.")],
    note="После used to идёт обычная форма глагола: used to rank, а не used to ranked. Usually ставим перед основным глаголом: we usually report.",
    remember="USED TO = раньше так было, теперь нет. USUALLY = так бывает обычно.",
    say=("We used to send weekly reports. Now we usually send them monthly.", "Раньше мы отправляли отчёты еженедельно. Сейчас мы обычно отправляем их раз в месяц.")),

  dict(title="WILL vs GOING TO", sub="решение сейчас или готовый план",
    anchor="Решение сейчас или намерение, которое уже было?",
    forms=[("WILL", "решение принято в момент разговора, обещание или прогноз", "I'll call him.", "Я ему позвоню (решил сейчас)."),
           ("GOING TO", "намерение или план уже существовали до разговора", "I'm going to call him.", "Я собираюсь ему позвонить (уже планировал).")],
    seo=[("OK, I'll check it now.", "Хорошо, я сейчас проверю."),
         ("We are going to launch the new section in January.", "Мы собираемся запустить новый раздел в январе."),
         ("We'll send the report by Friday.", "Мы отправим отчёт к пятнице.")],
    note="Дополнительно: going to также говорит о прогнозе по тому, что видно сейчас: «Rankings are rising, so traffic is going to grow». "
         "Про результаты работы клиенту лучше говорить «we expect», а не «we will»: обещание нельзя выполнить за поисковую систему (см. урок 18).",
    remember="WILL = решил сейчас или обещаю. GOING TO = уже собирался.",
    say=("I'll send you the link now. We are going to update the article next week.", "Я сейчас отправлю вам ссылку. Мы собираемся обновить статью на следующей неделе.")),

  dict(title="CAN vs COULD", sub="возможность сейчас или раньше, мягкая просьба",
    anchor="Возможность сейчас или возможность в прошлом / более мягкая просьба?",
    forms=[("CAN", "могу сейчас", "I can swim.", "Я умею плавать."),
           ("COULD", "мог раньше или мог бы при определённых условиях", "I could swim when I was five.", "Я умел плавать в пять лет.")],
    seo=[("We can fix this today.", "Мы можем исправить это сегодня."),
         ("Could you send us access to Search Console?", "Не могли бы вы отправить нам доступ к Search Console?"),
         ("Could we move the call to Friday?", "Можем ли мы перенести звонок на пятницу?")],
    note="Дополнительно: просьба с could звучит мягче и вежливее, чем с can. Для одного конкретного успешного случая в прошлом лучше was able to: «We were able to fix it yesterday».",
    remember="CAN = могу сейчас. COULD = мог раньше или прошу вежливо.",
    say=("Could you share the access, please? Then we can start today.", "Не могли бы вы дать доступ? Тогда мы сможем начать сегодня.")),

  dict(title="SAY vs TELL", sub="слова или получатель",
    anchor="SAY: акцент на словах. TELL: акцент на получателе информации.",
    forms=[("SAY", "сказать что-то", "She said something.", "Она что-то сказала."),
           ("TELL", "сказать кому-то что-то", "She told me something.", "Она мне что-то сказала.")],
    seo=[("The client said they would send access.", "Клиент сказал, что пришлёт доступ."),
         ("The client told us they would send access.", "Клиент сообщил нам, что пришлёт доступ.")],
    wrong=("The client said us about the access.", "The client told us about the access."),
    note="Tell всегда требует того, кому говорим (told us, told me). Say не принимает человека напрямую: либо tell us, либо say to us.",
    remember="SAY = что сказали. TELL = кому сказали.",
    say=("The developer told us the fix is ready. He said they would release it on Friday.", "Разработчик сообщил нам, что исправление готово. Он сказал, что выпустят его в пятницу.")),

  dict(title="MAKE vs DO", sub="создать результат или выполнить деятельность",
    anchor="Создание результата или выполнение деятельности?",
    forms=[("MAKE", "создаём что-то или получаем результат", "I made a cake.", "Я испёк торт."),
           ("DO", "выполняем действие, работу или задачу", "I did my homework.", "Я сделал домашнее задание.")],
    extra=lambda: table(["MAKE + …", "DO + …"],
        "<tr><td><span class='en'>make a plan, a report, a decision, changes, a mistake, progress</span>"
        "<span class='ru-sub' style='display:block;'>составить план, подготовить отчёт, принять решение, внести изменения, ошибиться, продвинуться</span></td>"
        "<td><span class='en'>do an audit, research, keyword research, the work, a check</span>"
        "<span class='ru-sub' style='display:block;'>провести аудит, исследование, подбор ключей, выполнить работу, проверку</span></td></tr>"),
    seo=[("We made a decision to merge the two pages.", "Мы приняли решение объединить две страницы."),
         ("We did keyword research last week.", "На прошлой неделе мы провели подбор ключевых слов.")],
    remember="MAKE = получили что-то. DO = выполняли дело.",
    say=("We did the audit and made a plan.", "Мы провели аудит и составили план.")),

  dict(title="LOOK vs SEE vs WATCH", sub="взгляд, восприятие, наблюдение",
    anchor="Направить взгляд, воспринимать глазами или наблюдать за процессом?",
    forms=[("LOOK", "направить взгляд", "Look at the sky.", "Посмотри на небо."),
           ("SEE", "видеть", "I see a bird.", "Я вижу птицу."),
           ("WATCH", "наблюдать за чем-то происходящим", "I watch TV.", "Я смотрю телевизор.")],
    seo=[("Look at this graph, please.", "Посмотрите на этот график, пожалуйста."),
         ("I can see a drop in clicks.", "Я вижу падение кликов."),
         ("Let's watch the recording of the call.", "Давайте посмотрим запись звонка.")],
    note="Дополнительно: «I see» в разговоре часто значит «понятно».",
    remember="LOOK at = направить взгляд. SEE = увидел. WATCH = следил за процессом.",
    say=("Look at the chart. I can see a drop in July.", "Посмотрите на график. Я вижу падение в июле.")),

  dict(title="HEAR vs LISTEN", sub="звук дошёл или слушаем намеренно",
    anchor="Звук сам достиг ушей или ты намеренно слушаешь?",
    forms=[("HEAR", "слышать", "I heard a noise.", "Я услышал шум."),
           ("LISTEN", "слушать специально", "I'm listening to music.", "Я слушаю музыку.")],
    seo=[("Sorry, I can't hear you. The connection is bad.", "Извините, я вас не слышу. Плохая связь."),
         ("Please listen to the call recording.", "Пожалуйста, послушайте запись звонка."),
         ("We heard about the update yesterday.", "Мы узнали об обновлении вчера.")],
    note="Listen требует «to»: listen to the recording. Hear обходится без предлога: hear you, hear a noise.",
    remember="HEAR = услышал. LISTEN to = слушаю внимательно.",
    say=("I can't hear you well. Could you listen to the recording and tell me what you think?", "Я вас плохо слышу. Не могли бы вы послушать запись и сказать, что думаете?")),

  dict(title="BEEN TO vs GONE TO", sub="вернулся или всё ещё в поездке",
    anchor="Человек уже вернулся или всё ещё находится в поездке?",
    forms=[("BEEN TO", "съездил и вернулся", "She has been to Nigeria.", "Она ездила в Нигерию и вернулась."),
           ("GONE TO", "уехал и ещё не вернулся", "She has gone to Nigeria.", "Она уехала в Нигерию и ещё не вернулась.")],
    seo=[("We have been to this SEO conference before.", "Мы уже бывали на этой SEO-конференции."),
         ("Our manager isn't here. He has gone to the client's office.", "Нашего менеджера нет. Он уехал в офис клиента.")],
    remember="BEEN TO = побывал и вернулся. GONE TO = уехал и сейчас там.",
    say=("I have been to this conference before. My colleague has gone to the office, so he isn't here.", "Я бывал на этой конференции раньше. Мой коллега уехал в офис, поэтому его здесь нет.")),

  dict(title="STILL vs YET", sub="продолжается или ещё не наступило",
    anchor="Действие продолжается или ожидаемый результат ещё не наступил?",
    forms=[("STILL", "всё ещё продолжается", "I'm still working.", "Я всё ещё работаю."),
           ("YET", "пока ещё не произошло (обычно в отрицаниях и вопросах)", "I haven't finished yet.", "Я ещё не закончил.")],
    seo=[("The page is still not indexed.", "Страница всё ещё не проиндексирована."),
         ("The page hasn't been indexed yet.", "Страница ещё не проиндексирована.")],
    note="Still ставим перед основным глаголом или после to be: is still working. Yet ставим в конец: hasn't finished yet. «Still not» звучит с лёгким нажимом (долго ждём), «not yet» нейтрально.",
    remember="STILL = всё ещё идёт. YET = ещё не наступило.",
    say=("We are still checking the logs. We haven't found the cause yet.", "Мы всё ещё проверяем логи. Мы ещё не нашли причину.")),

  dict(title="ALREADY vs YET", sub="уже произошло или спрашиваем «уже?»",
    anchor="Результат уже наступил или мы спрашиваем, наступил ли он?",
    forms=[("ALREADY", "уже произошло", "I've already eaten.", "Я уже поел."),
           ("YET", "уже? / ещё нет?", "Have you eaten yet?", "Ты уже поел?")],
    more=[("I haven't eaten yet.", "Я ещё не поел.")],
    seo=[("We've already fixed the redirects.", "Мы уже исправили редиректы."),
         ("Have you checked the sitemap yet?", "Вы уже проверили карту сайта?"),
         ("We haven't finished the audit yet.", "Мы ещё не закончили аудит.")],
    remember="ALREADY = уже (утверждение). YET = уже? / ещё нет (вопрос и отрицание).",
    say=("We've already sent the report. Have you opened it yet?", "Мы уже отправили отчёт. Вы его уже открыли?")),
]
assert len(PAIRS) == 15


def pair_item(i, p):
    body = f'<p class="idea"><strong>Опора:</strong> {e(p["anchor"])}</p>'
    rows = [(f, "", e(en), e(f"{m}. {ru}")) for f, m, en, ru in p["forms"]]
    body += compare_card(rows)
    if p.get("more"):
        body += '<h4 style="margin:18px 0 6px;">Ещё примеры из жизни</h4>' + pairs_list(p["more"])
    if p.get("extra"):
        body += '<div style="margin-top:14px;">' + p["extra"]() + "</div>"
    body += '<h4 style="margin:18px 0 6px;">В SEO-разговоре</h4>' + pairs_list(p["seo"])
    if p.get("wrong"):
        body += '<div style="margin-top:14px;">' + compare_card([
            ("ошибка", "bad", e(p["wrong"][0]), "так не говорим"),
            ("верно", "good", e(p["wrong"][1]), "так говорим")]) + "</div>"
    if p.get("note"):
        body += f'<p class="note" style="margin-top:14px;">{e(p["note"])}</p>'
    body += f'<p class="idea" style="margin-top:14px;"><strong>Запомни:</strong> {e(p["remember"])}</p>'
    body += say_block(*p["say"])
    return dict(title=f"{i}. {p['title']}", sub=p["sub"], body=body)


sec_pairs = section(
    "pairs", "Часть 2 · 15 пар: чем одно отличается от другого",
    "у каждой пары есть опора: вопрос, который вы задаёте себе перед выбором (35 мин)",
    '<p class="idea">Читайте по порядку. В каждой карточке: опора, правило, примеры из жизни и примеры из SEO-разговора. '
    'В конце фраза, которую надо произнести вслух. Если в карточке есть блок «Дополнительно», это уточнение к правилу. '
    'В русских переводах глаголы первого лица стоят в мужском роде: читайте их в своём.</p>'
    + accordion([pair_item(i + 1, p) for i, p in enumerate(PAIRS)], single=True, first_open=True),
)


# ================================================================ Part 1 · cheat sheet
sheet_rows = "".join(
    f'<tr><td class="strong-cell">{i}. {e(p["title"])}</td>'
    f'<td style="font-size:14px; line-height:1.5;">{e(p["anchor"])}</td>'
    f'<td style="font-size:14px; line-height:1.5;">{e(p["remember"])}</td>'
    f'<td>{seocell(p["seo"])}</td></tr>'
    for i, p in enumerate(PAIRS, 1))
sec_sheet = section(
    "sheet", "Часть 1 · Шпаргалка: один вопрос на каждую пару",
    "15 вопросов, которые помогают выбрать форму (5 мин)",
    table(["Пара", "Вопрос к себе", "Запомни", "Пример из SEO"], sheet_rows)
    + '<p class="note">Как пользоваться: перед тем как сказать фразу, задайте себе вопрос из второй колонки. Ответ подскажет форму, а в последней колонке есть пример из рабочего разговора. '
      'Прочитайте всю таблицу один раз и переходите к карточкам.</p>',
)


# ================================================================ Part 1b · how to read
READ = [
  ("I'll", "айл", "«I» читается «ай», не «и»: I'll = «ай-л»."),
  ("I've / we've", "айв / уив", "Сокращённое have: «айв», «уив»; «v» звучит коротко."),
  ("haven't", "хэвэнт", "«h» слышна; в быстрой речи «хэвнт»."),
  ("hasn't", "хэзэнт", "«s» = «з»; в быстрой речи «хэзнт»."),
  ("didn't", "дидэнт", "Конечное «t» чёткое."),
  ("couldn't", "кудэнт", "«l» в could не читается: «куд»."),
  ("used to", "юст ту", "В этом обороте «used» читается «юст», не «юзд»."),
  ("usually", "южуали", "«s» читается как «ж»."),
  ("already", "олрэди", "Ударение на «рэ»: ол-рэ-ди."),
  ("yet", "йет", "Начало «й», не «ж» и не «е»."),
  ("still", "стил", "Короткий «и»."),
  ("listen", "лисн", "«t» не читается."),
  ("heard", "хёрд", "«ear» здесь «ёр», не «иа»."),
  ("said", "сэд", "Не «сэйд»: гласная как в «bed»."),
  ("told", "тоулд", "«o» = «оу»."),
  ("done", "дан", "Не «доун»: как «dun»."),
  ("gone", "гон", "Короткий «о»."),
  ("been", "бин", "Читаем «бин»; гласная как в «seen», но короче."),
  ("saw / seen", "со / син", "«saw» = «со»; «seen» = «син»."),
  ("watch", "уоч", "«w» = «у»; «tch» = «ч»."),
]
SEO_READ = {"I'll": ("I'll send the report today.", 'Я отправлю отчёт сегодня.'), "I've / we've": ("We've fixed the redirects.", 'Мы исправили редиректы.'), "haven't": ("We haven't checked the sitemap yet.", 'Мы ещё не проверили карту сайта.'), "hasn't": ("The page hasn't been indexed yet.", 'Страница ещё не проиндексирована.'), "didn't": ("We didn't change the URLs.", 'Мы не меняли адреса страниц.'), "couldn't": ("We couldn't find the cause of the drop.", 'Мы не смогли найти причину падения.'), 'used to': ('This page used to rank in the top five.', 'Эта страница раньше была в топ-5.'), 'usually': ('We usually report once a month.', 'Мы обычно отчитываемся раз в месяц.'), 'already': ("We've already fixed the redirects.", 'Мы уже исправили редиректы.'), 'yet': ('Is the page indexed yet?', 'Страница уже проиндексирована?'), 'still': ('The page is still not indexed.', 'Страница всё ещё не проиндексирована.'), 'listen': ('Please listen to the call recording.', 'Пожалуйста, послушайте запись звонка.'), 'heard': ('We heard about the update yesterday.', 'Мы узнали об обновлении вчера.'), 'said': ('The client said they would send access.', 'Клиент сказал, что пришлёт доступ.'), 'told': ('The developer told us the fix is ready.', 'Разработчик сообщил нам, что исправление готово.'), 'done': ('We have done the audit.', 'Мы сделали аудит.'), 'gone': ("He has gone to the client's office.", 'Он уехал в офис клиента.'), 'been': ('We have been to this conference before.', 'Мы уже бывали на этой конференции.'), 'saw / seen': ('We saw a drop on Monday. We have seen this before.', 'Мы увидели падение в понедельник. Мы уже встречали такое.'), 'watch': ("Let's watch the recording of the call.", 'Давайте посмотрим запись звонка.')}
assert set(SEO_READ) == {w for w, _, _ in READ}
read_rows = "".join(
    f'<tr><td class="strong-cell">{e(w)}</td><td>{e(p)}</td><td style="font-size:14px; line-height:1.5;">{e(t)}</td>'
    f'<td>{seocell([SEO_READ[w]])}</td></tr>'
    for w, p, t in READ)
sec_read = section(
    "reading", "Часть 1б · Как читать сокращения и трудные слова",
    "то, на чём чаще всего спотыкаются, когда говорят вслух (7 мин)",
    table(["Word", "Как читать", "На что смотреть", "Пример из SEO"], read_rows)
    + '<p class="note">Запись русскими буквами приблизительная: она помогает поймать ударение и звуки, но не заменяет прослушивание. '
      'В разговоре «have» и «will» почти всегда сокращаем: I\'ve, we\'ve, I\'ll, we\'ll.</p>',
)


# ================================================================ Part 3 · choose the form
DRILL = [
  ("We ___ the drop in traffic on Monday. (saw / have seen)", "saw", "Monday: точное время в прошлом."),
  ("___ you ever ___ this error in Search Console? (Did see / Have seen)", "Have you ever seen", "ever: речь об опыте."),
  ("We ___ the audit in March. (did / have done)", "did", "March: точное время."),
  ("The report is ready: we ___ it. (finished / have finished)", "have finished", "Результат важен сейчас."),
  ("At 10 a.m. we ___ the redirects when the site went down. (checked / were checking)", "were checking", "Процесс, который прервали."),
  ("We ___ the pages for two hours. (have updated / have been updating)", "have been updating", "Важна длительность (for two hours)."),
  ("This page ___ rank in the top five. Now it doesn't. (used to / usually)", "used to", "Раньше было, сейчас нет."),
  ("Now we ___ report on the first Monday of the month. (used to / usually)", "usually", "Привычка сейчас."),
  ("“OK, I ___ check it now.” (will / am going to)", "will", "Решение принято в момент разговора."),
  ("“We ___ launch the new section in January.” (will / are going to)", "are going to", "План уже существует."),
  ("Choose the softer request: “___ you send us the access, please?” (Can / Could)", "Could", "Could звучит мягче."),
  ("The client ___ us that the site was moved. (said / told)", "told", "Есть получатель: us."),
  ("The client ___ that the site was moved. (said / told)", "said", "Получателя нет."),
  ("We ___ a decision to remove the pages. (made / did)", "made", "Decision = результат, make a decision."),
  ("We ___ keyword research last week. (made / did)", "did", "Research = деятельность, do research."),
  ("“Sorry, I can't ___ you.” (hear / listen)", "hear", "Звук не доходит."),
  ("“Please ___ to the call recording.” (hear / listen)", "listen", "Слушаем намеренно, после слова стоит to."),
  ("Our manager isn't here. He ___ to the client's office. (has been / has gone)", "has gone", "Его нет, он ещё там."),
  ("“The page is ___ not indexed.” (still / yet)", "still", "Всё ещё не изменилось."),
  ("“Have you checked the sitemap ___?” (already / yet)", "yet", "Вопрос «уже?»."),
  ("“We have ___ fixed the redirects.” (already / yet)", "already", "Утверждение «уже»."),
]
drill_items = "".join(
    f'<li style="display:block;"><span class="en">{e(t)}</span>'
    f'<details class="ans" style="display:block; margin-top:6px;"><summary>ответ</summary>'
    f'<div class="en" style="margin-top:6px;">{e(a)}</div><div class="ru" style="margin-top:4px;">— {e(why)}</div></details></li>'
    for t, a, why in DRILL)
sec_drill = section(
    "drill", "Часть 3 · Выберите форму",
    f"{len(DRILL)} предложений: скажите вариант вслух и только потом откройте ответ (15 мин)",
    f'<ul class="phrase-list">{drill_items}</ul>',
)


# ================================================================ Part 4 · answer the client
QA = [
  ("Have you checked the redirects yet?", "Вы уже проверили редиректы?",
   "Yes, we have already checked them. We found two redirect chains and fixed them yesterday.",
   "Да, мы уже проверили их. Мы нашли две цепочки редиректов и исправили их вчера."),
  ("Why did traffic drop last week?", "Почему на прошлой неделе упал трафик?",
   "We are still checking. We saw the drop on Monday, and we haven't found the cause yet.",
   "Мы всё ещё проверяем. Мы увидели падение в понедельник, и причину пока не нашли."),
  ("What are you going to do next month?", "Что вы собираетесь делать в следующем месяце?",
   "We are going to rewrite the old articles and add internal links to them.",
   "Мы собираемся переписать старые статьи и добавить на них внутренние ссылки."),
  ("Has this problem happened before?", "Такая проблема уже случалась?",
   "Yes, we have seen this issue on other projects, and we know how to fix it.",
   "Да, мы уже встречали такую проблему на других проектах и знаем, как её исправить."),
  ("Can you send the report today?", "Вы можете отправить отчёт сегодня?",
   "Yes, we can. I'll send it within an hour.",
   "Да, можем. Я отправлю его в течение часа."),
  ("What did the developer say?", "Что сказал разработчик?",
   "He told us the fix is ready. He said they would release it on Friday.",
   "Он сообщил нам, что исправление готово. Он сказал, что выпустят его в пятницу."),
  ("How long have you been working on this page?", "Как давно вы работаете над этой страницей?",
   "We have been working on it for two weeks, and we have already updated the text.",
   "Мы работаем над ней две недели и уже обновили текст."),
  ("Did this page rank before?", "Эта страница раньше ранжировалась?",
   "Yes, it used to rank in the top five, but it dropped last year.",
   "Да, раньше она была в топ-5, но в прошлом году просела."),
]
qa_items = "".join(
    f'<li style="display:block;"><span class="tag-role">клиент спрашивает</span><br>'
    f'<span class="en">{q(qe)}</span><span class="ru">— {e(qr)}</span>'
    f'<details class="ans" style="display:block; margin-top:8px;"><summary>пример ответа</summary>'
    f'<div class="en" style="margin-top:6px;">{q(ae)}</div><div class="ru" style="margin-top:4px;">— {e(ar)}</div></details></li>'
    for qe, qr, ae, ar in QA)
sec_qa = section(
    "client-questions", "Часть 4 · Ответьте клиенту",
    "8 вопросов клиента: отвечайте вслух, выбирая нужную форму из уроков выше (15 мин)",
    f'<ul class="phrase-list">{qa_items}</ul>'
    '<p class="note">Факты и числа в примерах ответов условные: на реальном звонке подставьте свои. Сначала ответьте сами, потом сверьтесь с образцом.</p>',
)


# ================================================================ Part 5 · homework
CHECK = [
  "Могу назвать вопрос-опору для каждой из 15 пар, не заглядывая в шпаргалку.",
  "Читаю вслух сокращения I'll, I've, haven't, hasn't и слова used to, already, listen, said, been.",
  f"Выбираю форму в {len(DRILL)} предложениях из части 3 и объясняю выбор одной фразой.",
  f"Отвечаю на {len(QA)} вопросов клиента из части 4 без подсказок.",
  "Составляю по два своих предложения про свой проект для пяти пар на выбор.",
]
check_html = "".join(f"<li>{e(c)}</li>" for c in CHECK)
sec_check = section(
    "checklist", "Задание и чек-лист",
    "что сделать после урока",
    f'''<div class="info-card">
  <p class="idea">Выберите пять пар и составьте по два предложения про свой проект: одно с первой формой, другое со второй. Скажите их вслух и запишите на телефон. Затем ответьте на четыре вопроса клиента из части 4 без подсказок.</p>
  <ol class="idea" style="padding-left:22px; line-height:1.7;">{check_html}</ol>
</div>''',
)

LESSON_CSS = """<style>
/* lesson 19: readable English text */
.en{font-family:var(--serif-body) !important; font-style:normal !important; font-weight:600 !important; font-size:16px !important; line-height:1.6 !important; letter-spacing:0 !important;}
.ru, .ru-sub{font-size:14.5px; line-height:1.6;}
td{line-height:1.55;}
h3{margin-bottom:10px;}
h4{font-size:14px; letter-spacing:.02em;}
#sheet table, #reading table{table-layout:fixed; min-width:0; width:100%;}
#sheet th:nth-child(1){width:24%;} #sheet th:nth-child(2){width:22%;} #sheet th:nth-child(3){width:17%;} #sheet th:nth-child(4){width:37%;}
#sheet td:first-child, #reading td:first-child{white-space:normal;}
#reading th:nth-child(1){width:15%;} #reading th:nth-child(2){width:17%;} #reading th:nth-child(3){width:28%;} #reading th:nth-child(4){width:40%;}
#sheet td, #reading td{overflow-wrap:anywhere;}
@media (max-width:860px){#sheet table, #reading table{min-width:760px;}}
</style>"""

body = LESSON_CSS + "\n" + "\n".join([sec_sheet, sec_read, sec_pairs, sec_drill, sec_qa, sec_check])

html = page(
    title="Урок 19 — Английский через смысловые различия",
    desc="15 пар, которые путают: saw и have seen, did и have done, will и going to, say и tell, make и do, still, yet и already. Правила, примеры из SEO-разговора, чтение вслух и ответы клиенту.",
    brand="Global English · Урок 19",
    eyebrow="Урок 19 из курса «Global English для SEO»",
    h1="Английский через смысловые различия",
    lede="Разбираем 15 пар, в которых легко ошибиться: прошедшее простое и перфект, will и going to, say и tell, make и do и другие. У каждой пары есть опора: вопрос, который помогает выбрать форму. Примеры из SEO-разговора, тренировка выбора и ответы на вопросы клиента вслух.",
    navlinks=[("#sheet", "Шпаргалка"), ("#reading", "Как читать"), ("#pairs", "15 пар"), ("#drill", "Выберите форму"),
              ("#client-questions", "Вопросы клиента"), ("#checklist", "Задание")],
    body=body,
    prev_href="/lessons/18/", prev_label="← Урок 18: Точки роста",
    next_href="/lessons/20/", next_label="Урок 20: Приставки →",
)
out = os.path.join(REPO, "lessons", "19", "index.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print("wrote lessons/19/index.html", len(html), "bytes")
