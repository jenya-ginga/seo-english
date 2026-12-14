# -*- coding: utf-8 -*-
"""Lesson 18 — Growth points on stalled projects (spoken lesson built on the team manual).

Source: the team manual "Точки роста на нерастущих проектах" (3 tabs):
  1. growth points by project stage, 2. working without access to the client's site, 3. programmatic SEO.
Every figure used below is checked against the manual (see the asserts at the end of each part).
Deliberately NOT carried over from the manual: names of colleagues, internal document links, and the
tips on hiding a satellite network from detection or on inventing an author persona.
"""
import os
from build import page, section, accordion, phrase_card, phrase_grid, compare_card

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def e(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace("'", "&rsquo;")


def q(s):
    return "&ldquo;" + e(s) + "&rdquo;"


def defcell(en, ru):
    return (f'<span style="display:block; font-family:var(--serif-body); font-style:normal; font-weight:600; font-size:15.5px; line-height:1.55; color:var(--ink);">{e(en)}</span>'
            f'<span class="ru-sub" style="font-size:12.5px; margin-top:6px;">{e(ru)}</span>')


def pairs_list(pairs):
    """[(en, ru)] -> bullet list with English line and Russian line under it."""
    items = "".join(f'<li><span class="en">{e(en)}</span><span class="ru">— {e(ru)}</span></li>' for en, ru in pairs)
    return f'<ul class="phrase-list">{items}</ul>'


def say_block(en, ru, label="скажите вслух"):
    return (f'<div class="example-block" style="margin-top:14px;"><span class="tag-role">{label}</span><br>'
            f'<span class="en">{q(en)}</span><span class="ru">— {e(ru)}</span></div>')


def x_item(num, title, sub, goal=None, pairs=None, say=None, extra=""):
    body = ""
    if goal:
        body += f'<p class="idea"><span class="en">{e(goal[0])}</span><span class="ru">— {e(goal[1])}</span></p>'
    if pairs:
        body += pairs_list(pairs)
    body += extra
    if say:
        body += say_block(*say)
    return dict(title=f"{num}. {title}", sub=sub, body=body)


def en_ru_table(headers, rows):
    """rows: list of tuples of (en, ru) cells."""
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = ""
    for row in rows:
        tds = ""
        for en, ru in row:
            tds += (f'<td><span class="en" style="font-size:15px !important;">{e(en)}</span>'
                    f'<span class="ru-sub" style="display:block; font-size:12.5px; margin-top:4px;">{e(ru)}</span></td>')
        trs += f"<tr>{tds}</tr>"
    return f'<div class="table-scroll"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


# ================================================================ PART 1 · vocabulary
TERMS = [
  ("Growth point", "гроуф пойнт",
   "A place on a site where we can get more traffic or visibility.",
   "Точка роста: место на сайте, где можно получить больше трафика или видимости.",
   "Let's find the growth points on a project that has stopped growing.", True),
  ("Stalled project", "столд проджект",
   "A project whose traffic has stopped growing.",
   "Проект, у которого трафик перестал расти.",
   "On a stalled project, we start with a fresh audit.", True),
  ("Quick win", "квик вин",
   "A small fix that gives a result fast.",
   "Быстрая победа: небольшая правка, которая быстро даёт результат.",
   "Rewriting weak titles is a classic quick win.", True),
  ("CTR", "си-ти-ар",
   "The share of impressions that turn into clicks.",
   "Доля показов, которые превратились в клики.",
   "The page has good impressions but a low CTR.", True),
  ("Orphan page", "орфэн пэйдж",
   "A page that no other page of the site links to.",
   "Страница, на которую не ссылается ни одна другая страница сайта.",
   "We found many orphan pages with no internal links.", False),
  ("Schema markup", "скима маркап",
   "Structured data in the code that explains a page to search engines.",
   "Микроразметка: структурированные данные в коде, объясняющие страницу поисковикам.",
   "There are gaps in the schema markup on product pages.", False),
  ("Year over year (YoY)", "йир оувер йир",
   "A comparison of one period with the same period a year earlier.",
   "Сравнение периода с таким же периодом год назад.",
   "Clicks fell by more than 30% year over year.", True),
  ("Cannibalization", "кэнибэлизэйшн",
   "When two pages of one site compete for the same query.",
   "Каннибализация: две страницы одного сайта конкурируют за один запрос.",
   "As the site grew, some pages started to cannibalize each other.", False),
  ("Topic map", "топик мэп",
   "A structured list of topics a site should cover.",
   "Карта тем: структурированный список тем, которые должен закрывать сайт.",
   "We rebuild the topic map and compare it with the current structure.", True),
  ("Content gap", "контент гэп",
   "A topic that competitors cover and we don't.",
   "Тематический пробел: тема, которую закрывают конкуренты, а мы нет.",
   "The main content gap is comparison pages.", False),
  ("Lost backlinks", "лост бэклинкс",
   "Links that used to point to the site and have disappeared.",
   "Потерянные ссылки: ссылки, которые раньше вели на сайт, а теперь исчезли.",
   "We check lost backlinks in Ahrefs for the last 12 months.", False),
  ("AI visibility", "эй-ай визибилити",
   "How often a brand is mentioned or cited in AI answers.",
   "Видимость в AI: как часто бренд упоминают или цитируют в ответах ИИ.",
   "You can be in the top of Google and still have no AI visibility.", True),
  ("Aggregator", "эгригэйтер",
   "A platform that collects information from many sources.",
   "Агрегатор: площадка, собирающая информацию из многих источников.",
   "Aggregators take over many of our informational queries.", False),
  ("Redirect chain", "ридайрэкт чейн",
   "A series of redirects one after another before the final page.",
   "Цепочка редиректов: несколько перенаправлений подряд до конечной страницы.",
   "Long redirect chains waste crawl budget.", False),
  ("Crawl budget", "кроул баджит",
   "The number of pages a search bot is willing to crawl on a site.",
   "Краулинговый бюджет: сколько страниц сайта бот готов обойти.",
   "Thousands of zero-traffic pages eat the crawl budget.", False),
  ("Content refresh", "контент рифрэш",
   "Updating an old article so it is current and complete again.",
   "Обновление старой статьи: возвращаем ей актуальность и полноту.",
   "A content refresh often brings more traffic than a new article.", True),
  ("Parasite SEO", "пэрэсайт эс-и-оу",
   "Publishing content on strong third-party platforms to rank there.",
   "Паразитное SEO: размещение контента на сильных сторонних площадках, чтобы ранжироваться на них.",
   "Parasite SEO helps when we cannot touch the client's site.", True),
  ("Satellite site", "сэтэлайт сайт",
   "A separate small site built for one cluster of queries.",
   "Сателлит: отдельный небольшой сайт под один кластер запросов.",
   "A satellite is justified when the client does not implement fixes.", False),
  ("Guest post", "гэст поуст",
   "An article we publish on someone else's blog.",
   "Гостевая статья: статья, которую мы публикуем на чужом блоге.",
   "We look for niche blogs that accept guest posts.", False),
  ("Referring domains", "рифёринг домэйнз",
   "The number of different sites that link to a site.",
   "Ссылающиеся домены: число разных сайтов, которые ссылаются на сайт.",
   "Referring domains grew a lot after the outreach.", False),
  ("Citation", "сайтэйшн",
   "A mention of a source inside an AI answer.",
   "Цитирование: упоминание источника внутри ответа ИИ.",
   "One article gives us a large share of AI citations.", False),
  ("Knowledge Graph", "нолидж грэф",
   "Google's database of entities and the relations between them.",
   "База сущностей Google и связей между ними.",
   "A Wikidata entry is a direct signal for the Knowledge Graph.", False),
  ("External assets", "икстёрнл эсэтс",
   "Pages and profiles we own or place outside the client's site.",
   "Внешние активы: страницы и профили вне сайта клиента.",
   "We track all external assets in one document.", True),
  ("Risk concentration", "риск консэнтрэйшн",
   "A situation where too much depends on one asset.",
   "Концентрация риска: слишком многое зависит от одного актива.",
   "If one article holds a big share of our citations, that is risk concentration.", False),
  ("Programmatic SEO", "прогрэмэтик эс-и-оу",
   "Creating many pages automatically from one template and a data source.",
   "Программатик SEO: автоматическое создание множества страниц по шаблону и источнику данных.",
   "Programmatic SEO needs real data on every page.", True),
  ("Template page", "тэмплэт пэйдж",
   "A page generated from a template, such as city + service.",
   "Шаблонная страница: страница, созданная по шаблону, например город + услуга.",
   "We can launch template pages for every city.", False),
  ("Thin content", "фин контент",
   "A page with little unique value for the reader.",
   "Тонкий контент: страница с малой уникальной ценностью для читателя.",
   "Identical template pages are thin content.", False),
  ("Data source", "дэйта сорс",
   "Where the facts for template pages come from, such as an API.",
   "Источник данных: откуда берутся факты для шаблонных страниц, например API.",
   "The hardest part is finding a good data source.", False),
  ("MVP", "эм-ви-пи",
   "A small first version used to test an idea.",
   "Минимальная версия, на которой проверяют гипотезу.",
   "We build 20 pages as an MVP before we scale.", False),
  ("Batch", "бэтч",
   "A small group of pages released together.",
   "Партия: небольшая группа страниц, выпускаемых вместе.",
   "We send pages to indexing in batches, not all at once.", False),
  ("Reporting period (RP)", "рипортинг пириэд",
   "The agreed work period for which we plan tasks and hours.",
   "Отчётный период (ОП): период, на который планируем задачи и часы.",
   "We can launch ten satellites within one reporting period.", False),
]

rows_html = ""
for term, pron, en_def, ru_def, ex, priority in TERMS:
    star = "★ " if priority else ""
    cls = ' class="strong-cell"' if priority else ""
    rows_html += (
        f'<tr><td{cls}>{star}{e(term)}</td><td>{e(pron)}</td>'
        f'<td>{defcell(en_def, ru_def)}</td>'
        f'<td style="font-family:var(--serif-body); font-style:normal; font-size:15px; line-height:1.55; color:var(--ink-soft);">{q(ex)}</td></tr>'
    )

terms_table = (
    '<div class="table-scroll"><table><thead><tr>'
    '<th>Term</th><th>Произношение</th><th>Definition (EN) / Перевод (RU)</th><th>Example</th>'
    f'</tr></thead><tbody>{rows_html}</tbody></table></div>'
)

sec_terms = section(
    "terms", "Часть 1 · Vocabulary: growth, external work, programmatic",
    f"словарь: {len(TERMS)} терминов, приоритетные — под ★ (10 мин)",
    terms_table + '\n<p class="note">★ = самые важные для разговора с клиентом. Числа в примерах условные.</p>',
)



# ================================================================ PART 1b · how to read hard words and numbers
HARD_WORDS = [
  ("Ahrefs", "эйрефс", "«h» не слышно: A-hrefs читается как «эй-рефс»."),
  ("Quora", "квора", "«qu» = «кв», слитно, без «у»."),
  ("Reddit", "рэдит", "Ударение на первый слог."),
  ("Substack", "сабстэк", "Обе «s» читаются: «саб-стэк»."),
  ("Medium", "мидиэм", "Не «медиум»: первый слог долгий «ми»."),
  ("Crunchbase", "кранчбэйс", "«ch» = «ч», «base» = «бэйс»."),
  ("Wikipedia", "уикипидиэ", "«w» = «у», не «в»."),
  ("Wikidata", "уикидэйта", "«w» = «у»; «data» = «дэйта»."),
  ("Trustpilot", "траст-пайлот", "«pilot» = «пайлот», как «пилот» по-английски."),
  ("Clutch", "клач", "Гласная короткая: «клач», не «клатч»."),
  ("Perplexity", "пёрплэксити", "Ударение на «плэкс»."),
  ("Netlify", "нэтлифай", "Ударение на первый слог «нэт»; конец «фай»."),
  ("Cloudflare", "клаудфлэр", "«cloud» = «клауд»; «flare» = «флэр»."),
  ("Vercel", "вёрсэл", "«er» = «ёр», как в «work»."),
  ("GitHub", "гитхаб", "«h» слышна: «гит-хаб»."),
  ("Gemini", "джэминай", "Не «джемини»: конец «най»."),
  ("SERP", "сёрп", "Одним словом, не по буквам."),
  ("Search Console", "сёрч консоул", "«ch» = «ч»; «console» = «консоул»."),
  ("Schema", "скима", "«ch» = «к»; ударение на «ски»."),
  ("Wordstat", "вордстат", "Так говорят в команде; по-английски «уорд-стэт»."),
  ("Cannibalization", "кэнибэлизэйшн", "Ударение на «зэй»."),
  ("Aggregator", "эгригэйтер", "Ударение на первый слог; конец «-гэйтер»."),
  ("Orphan", "орфэн", "«ph» = «ф»."),
  ("Indexation", "индексэйшн", "Ударение на «сэй»."),
  ("Headless", "хэдлис", "Как «head» + «less»."),
  ("Dofollow", "доуфолоу", "«do» = «доу», не «ду»."),
  ("Queries", "квириз", "«qu» = «кв»; конец «-из»."),
  ("Authority", "эфорити", "Начало с «th»: язык между зубами, у нас «ф»."),
  ("Niche", "ниш", "Допустимо и «нич»; в SEO чаще «ниш»."),
]
th_row = ("th-слова", "гроуф, фин, манф, фаузэнд, фёрти, фри, фру",
          "growth, thin, month, thousand, thirty, three, through: язык между зубами; в нашей записи это «ф».")

NUMBERS = [
  ("8–30", "eight to thirty", "эйт ту фёрти"),
  ("30%", "thirty percent", "фёрти пёрсэнт"),
  ("30–50%", "thirty to fifty percent", "фёрти ту фифти пёрсэнт"),
  ("2–6 weeks", "two to six weeks", "ту ту сикс уикс"),
  ("4–6 weeks", "four to six weeks", "фор ту сикс уикс"),
  ("2.7", "two point seven", "ту пойнт сэвен"),
  ("33", "thirty-three", "фёрти-фри"),
  ("162", "one hundred sixty-two", "уан хандрэд сиксти-ту"),
  ("188", "one hundred eighty-eight", "уан хандрэд эйти-эйт"),
  ("10,000", "ten thousand", "тэн фаузэнд"),
  ("500 × 20", "five hundred times twenty", "файв хандрэд таймз твэнти"),
  ("100+", "a hundred plus", "э хандрэд плас"),
  ("20–50", "twenty to fifty", "твэнти ту фифти"),
  ("DR 60+", "D-R sixty plus", "ди-ар сиксти плас"),
  ("2026", "twenty twenty-six", "твэнти твэнти-сикс"),
  ("/city-service/", "slash city dash service slash", "слэш сити дэш сёрвис слэш"),
]

hw_rows = "".join(
    f'<tr><td class="strong-cell">{e(w)}</td><td>{e(p_)}</td><td style="font-size:14px; line-height:1.5;">{e(tip)}</td></tr>'
    for w, p_, tip in HARD_WORDS + [th_row])
hw_table = ('<div class="table-scroll"><table><thead><tr><th>Word</th><th>Как читать</th><th>На что смотреть</th></tr></thead>'
            f'<tbody>{hw_rows}</tbody></table></div>')
num_rows = "".join(
    f'<tr><td>{e(a)}</td><td style="font-family:var(--serif-body); font-weight:600;">{e(b)}</td><td>{e(c)}</td></tr>'
    for a, b, c in NUMBERS)
num_table = ('<div class="table-scroll"><table><thead><tr><th>Написано</th><th>Say it</th><th>Как читать</th></tr></thead>'
             f'<tbody>{num_rows}</tbody></table></div>')

sec_reading = section(
    "reading", "Часть 1б · Как читать трудные слова и цифры",
    "бренды, термины и числа из урока: прочитайте вслух по колонке «Как читать» (10 мин)",
    '<h3 style="margin-top:6px;">Слова и бренды</h3>' + hw_table
    + '<p class="note">Запись русскими буквами приблизительная: она помогает поймать ударение и звуки, но не заменяет прослушивание. '
      '«th» мы записываем как «ф» (three = «фри»), безударное «-er» как «ер».</p>'
    + '<h3 style="margin-top:28px;">Цифры и диапазоны</h3>' + num_table
    + '<p class="note">Диапазон через тире читаем «to»: 8–30 = eight to thirty. «+» читаем «plus». Запятую в 10,000 не произносим. '
      'Год читаем парами: 2026 = twenty twenty-six.</p>',
)


# ================================================================ PART 1c · how to say it differently
def syn_item(num, title, sub, alts, example=None, note=None):
    body = pairs_list([(w, f"{ru_} ({tone})") for w, ru_, tone in alts])
    if note:
        body += f'<p class="note" style="margin-top:12px;">{e(note)}</p>'
    if example:
        body += say_block(example[0], example[1], label="пример")
    return dict(title=f"{num}. {title}", sub=sub, body=body)

SYN = [
  syn_item(1, "stalled: трафик перестал расти", "от мягкого к жёсткому", [
      ("plateaued", "вышел на плато", "мягко, для клиента"),
      ("flat", "ровный, без динамики", "нейтрально, язык данных"),
      ("growth has slowed", "рост замедлился", "мягко, рост ещё есть"),
      ("not growing", "не растёт", "нейтрально"),
      ("stuck", "застрял", "разговорно, внутри команды"),
      ("stagnant", "стагнирует", "жёстко, клиенту лучше не говорить"),
      ("flatlined", "лежит ровной линией", "жёстко, динамики нет совсем"),
    ],
    example=("Traffic has plateaued over the last three months, so we are looking for the next growth point.",
             "Трафик вышел на плато за последние три месяца, поэтому мы ищем следующую точку роста."),
    note="Не путайте: underperforming значит «работает хуже ожиданий» (про план), а declining или dropping значит «падает». У stalled падения нет."),
  syn_item(2, "quick win: быстрая победа", "что взять первым", [
      ("low-hanging fruit", "то, что проще всего взять", "нейтрально, привычно в SEO"),
      ("easy fix", "простая правка", "нейтрально"),
      ("early win", "ранний результат", "мягко, для клиента"),
      ("quick fix", "быстрая правка", "осторожно: может звучать как временная заплатка"),
    ],
    example=("We start with the low-hanging fruit: titles, redirects and pages at positions 8 to 30.",
             "Начинаем с самого простого: заголовки, редиректы и страницы на позициях 8–30.")),
  syn_item(3, "fell / dropped: клики упали", "лесенка силы", [
      ("dipped", "слегка просел", "мягко, небольшое и временное"),
      ("went down / decreased", "снизился", "нейтрально"),
      ("dropped / declined / fell", "упал", "нейтрально, основной выбор"),
      ("lost (clicks)", "потеряли клики", "нейтрально, про потери"),
      ("fell sharply / plunged", "резко упал", "сильно, только если это так"),
      ("tanked", "рухнул", "разговорно, не для клиента"),
    ],
    example=("Clicks declined by more than 30% year over year, and we are checking which queries lost them.",
             "Клики снизились больше чем на 30% год к году, и мы проверяем, по каким запросам они потеряны.")),
  syn_item(4, "outdated content: устаревший контент", "про возраст статьи", [
      ("out of date", "устарел", "нейтрально, основной выбор"),
      ("stale", "залежался, давно не обновлялся", "язык SEO: stale content"),
      ("dated", "выглядит устаревшим", "про подачу и факты"),
      ("no longer relevant", "потерял актуальность", "мягко, про запросы"),
    ],
    example=("About a third of the articles are out of date and no longer match what people search for.",
             "Около трети статей устарели и уже не соответствуют тому, что ищут люди.")),
  syn_item(5, "refresh: обновить статью", "от лёгкой правки к переписыванию", [
      ("update", "обновить", "нейтрально"),
      ("refresh", "освежить", "термин SEO"),
      ("revise", "пересмотреть, внести правки", "нейтрально"),
      ("re-optimize", "переоптимизировать под запросы", "технично"),
      ("rework", "переработать", "глубже"),
      ("rewrite", "переписать", "самое глубокое"),
    ],
    example=("We will refresh the article first, and rewrite it only if the update is not enough.",
             "Сначала обновим статью, а переписывать будем, только если обновления не хватит.")),
  syn_item(6, "blocked from indexing: не в индексе", "причина разная, слова разные", [
      ("not indexed", "не проиндексированы", "нейтрально, причину не называем"),
      ("excluded from the index", "исключены из индекса", "нейтрально"),
      ("noindexed", "закрыты тегом noindex", "конкретная причина"),
      ("blocked from crawling", "закрыты от обхода (robots.txt)", "это другое: обход, а не индексация"),
    ],
    example=("Some pages are not indexed. We are checking whether they are noindexed or blocked from crawling.",
             "Часть страниц не проиндексирована. Проверяем, закрыты ли они тегом noindex или от обхода.")),
  syn_item(7, "cannibalize: страницы мешают друг другу", "как объяснить клиенту", [
      ("compete with each other", "конкурируют друг с другом", "просто, для клиента"),
      ("target the same query", "нацелены на один запрос", "точно"),
      ("overlap", "пересекаются", "мягко"),
      ("keyword cannibalization", "каннибализация запросов", "термин для коллег"),
    ],
    example=("Two of your pages target the same query, so they compete with each other in the results.",
             "Две ваши страницы нацелены на один запрос, поэтому конкурируют друг с другом в выдаче.")),
  syn_item(8, "we check: мы проверяем", "семь глаголов вместо одного", [
      ("review", "просматриваем", "нейтрально"),
      ("audit", "проверяем системно", "полный разбор"),
      ("verify", "подтверждаем, перепроверяем", "после изменений"),
      ("look into", "разбираемся", "когда причина неизвестна"),
      ("inspect", "изучаем детали", "точечно"),
      ("monitor", "следим", "постоянно, в динамике"),
    ],
    example=("We will look into the drop first, and then verify the fix in Search Console.",
             "Сначала разберёмся с падением, а потом подтвердим исправление в Search Console.")),
  syn_item(9, "growth point: точка роста", "как назвать для клиента", [
      ("growth opportunity", "возможность роста", "мягко, для клиента"),
      ("opportunity", "возможность", "коротко"),
      ("growth lever", "рычаг роста", "деловой стиль"),
      ("upside", "потенциал роста", "когда речь о размере эффекта"),
    ],
    example=("We found three growth opportunities that do not need any changes on your side.",
             "Мы нашли три возможности роста, которые не требуют изменений с вашей стороны.")),
  syn_item(10, "on hold: задача стоит", "причина и тон", [
      ("on hold", "на паузе", "нейтрально"),
      ("blocked", "заблокирована (кем или чем)", "когда назвали причину"),
      ("pending", "ожидает", "ждёт решения или доступа"),
      ("waiting on", "ждём кого-то", "waiting on your developer"),
      ("delayed", "задерживается", "нейтрально"),
      ("slipped", "сдвинулась по срокам", "мягко, разговорно"),
    ],
    example=("The schema rollout is blocked until your developer implements the changes.",
             "Внедрение разметки заблокировано, пока ваш разработчик не внесёт изменения.")),
  syn_item(11, "risk concentration: всё держится на одном", "как сказать о риске", [
      ("dependency on one asset", "зависимость от одного актива", "нейтрально"),
      ("over-reliance on one platform", "чрезмерная опора на одну площадку", "мягко"),
      ("single point of failure", "единая точка отказа", "жёстко, технично"),
      ("all our eggs in one basket", "все яйца в одной корзине", "идиома, разговорно"),
    ],
    example=("Right now too much depends on one article, so we want to spread the risk across several platforms.",
             "Сейчас слишком многое зависит от одной статьи, поэтому хотим распределить риск по нескольким площадкам.")),
  syn_item(12, "we expect: ожидания без обещаний", "лесенка уверенности", [
      ("this could help", "это может помочь", "осторожно"),
      ("this should help", "это должно помочь", "обычный выбор"),
      ("we expect", "мы ожидаем", "уверенно, но без гарантии"),
      ("we anticipate", "мы прогнозируем", "формально"),
      ("we aim for", "мы нацелены на", "про цель, не про результат"),
      ("we can't guarantee", "гарантировать не можем", "прямо назвать границу"),
    ],
    example=("We expect the first results within two to six weeks, but we can't guarantee a specific position.",
             "Первые результаты ожидаем в течение 2–6 недель, но гарантировать конкретную позицию не можем."),
    note="Избегайте: will definitely, guaranteed, 100%. Это обещания, которые нельзя дать."),
  syn_item(13, "mature site: зрелый сайт", "возраст проекта", [
      ("established", "давно работающий, устоявшийся", "нейтрально, для клиента"),
      ("mature", "зрелый", "термин SEO"),
      ("long-standing", "давний", "про историю"),
      ("older / aging", "стареющий", "осторожно: звучит негативно"),
    ],
    example=("For an established site like yours, refreshing old articles is the biggest opportunity.",
             "Для давно работающего сайта, как ваш, самая большая возможность — обновление старых статей.")),
  syn_item(14, "template pages: шаблонные страницы", "как не напугать клиента", [
      ("pages built from a template", "страницы по шаблону", "нейтрально, для клиента"),
      ("programmatic pages", "программатик-страницы", "термин SEO"),
      ("scaled pages", "масштабируемые страницы", "осторожно: рядом с «scaled content abuse»"),
      ("auto-generated pages", "автогенерируемые страницы", "лучше избегать: звучит как спам"),
    ],
    note="Scaled content abuse — термин из политик Google про массовый контент без пользы. Поэтому клиенту говорим про «pages built from a template with real data».",
    example=("These are pages built from a template, and each one has its own real data.",
             "Это страницы по шаблону, и на каждой есть свои реальные данные.")),
  syn_item(15, "parasite SEO и satellites: слова для клиента", "что сказать вместо жаргона", [
      ("publishing on third-party platforms", "публикации на сторонних площадках", "вместо parasite SEO"),
      ("off-site publications", "внешние публикации", "нейтрально"),
      ("supporting sites", "вспомогательные сайты", "вместо satellites"),
      ("standalone sites", "отдельные сайты", "нейтрально, про технику"),
    ],
    example=("While the changes on your site are on hold, we can publish on third-party platforms and launch supporting sites.",
             "Пока правки на вашем сайте стоят, мы можем публиковаться на сторонних площадках и запускать вспомогательные сайты.")),
]

DRILL = [
  ("Traffic has stalled.", "plateaued, flat, growth has slowed", "Traffic has plateaued over the last three months."),
  ("Clicks fell sharply after the update.", "dropped, declined, went down", "Clicks declined after the update, and we are checking why."),
  ("These articles are old.", "out of date, stale, no longer relevant", "These articles are out of date and need a refresh."),
  ("Your pages cannibalize each other.", "compete with each other, target the same query", "Two pages target the same query, so they compete with each other."),
  ("We'll do the easy things first.", "low-hanging fruit, early wins, easy fixes", "We start with the low-hanging fruit."),
  ("We'll use parasite SEO.", "publishing on third-party platforms", "We'll publish on third-party platforms while your site is on hold."),
]
drill_items = "".join(
    f'<li style="display:block;"><span class="en">{q(a)}</span> '
    f'<span class="ru">— скажите по-другому.</span>'
    f'<details class="ans" style="display:block; margin-top:6px;"><summary>варианты</summary>'
    f'<div class="en" style="margin-top:6px;">{e(b)}</div>'
    f'<div class="en" style="margin-top:4px;">{q(c)}</div></details></li>'
    for a, b, c in DRILL)

sec_syn = section(
    "synonyms", "Часть 1в · Как сказать иначе",
    "15 слов и оборотов из урока: варианты, оттенок тона и пример (15 мин)",
    '<p class="idea">Одно и то же можно сказать мягче или жёстче. Для клиента берите нейтральные и мягкие варианты, жёсткие оставьте для внутренних разговоров. Читайте вслух: слово, затем пример.</p>'
    + accordion(SYN, single=True, first_open=True)
    + '<h3 style="margin-top:28px;">Заменить слово: тренировка вслух</h3>'
    + f'<ul class="phrase-list">{drill_items}</ul>',
)

# ================================================================ PART 2 · growth points by stage
stage1 = x_item(1, "First year (0–12 months)", "убрать всё, что мешает попасть в поиск",
    goal=("In the first year, the main goal is to remove everything that keeps the site out of search and to get the first results within two to six weeks.",
          "В первый год главная задача — убрать всё, что мешает сайту попасть в поиск, и получить первые результаты за 2–6 недель."),
    pairs=[
      ("Technical errors: pages blocked from indexing, wrong redirects, rendering problems.",
       "Технические ошибки: страницы, закрытые от индексации, неправильные редиректы, проблемы с рендерингом."),
      ("Missing or duplicate Title and H1. We fix them by template across the whole site.",
       "Отсутствующие или дублирующиеся Title и H1. Исправляем шаблонно по всему сайту."),
      ("Pages at positions 8–30 with good impressions but a low CTR. We rework their titles.",
       "Страницы на позициях 8–30 с хорошими показами, но низким CTR. Дорабатываем их заголовки."),
      ("Gaps in the schema markup.", "Пробелы в микроразметке."),
      ("Orphan pages: pages without a single internal link.",
       "Страницы-сироты: без единой входящей ссылки с других страниц сайта."),
      ("Obvious topics that competitors have in the top and we don't.",
       "Очевидные темы, которые есть у конкурентов в топе, а у нас нет."),
      ("In 2026 we also check how AI bots, such as ChatGPT and Claude, see the site.",
       "В 2026 году дополнительно проверяем, как AI-боты (ChatGPT, Claude) видят сайт."),
    ],
    say=("For a young site, we start with what blocks it from search: indexation, redirects, titles, and pages at positions 8 to 30. These are quick wins, and we expect the first results within two to six weeks.",
         "Для молодого сайта начинаем с того, что мешает попасть в поиск: индексация, редиректы, заголовки и страницы на позициях 8–30. Это быстрые победы, первые результаты ждём в течение 2–6 недель."))

stage2 = x_item(2, "Second year (1–2 years)", "технические задачи закрыты, ищем следующий уровень",
    goal=("The technical tasks are closed and the first positions are in. Now we look for the next level.",
          "Технические задачи закрыты, первые позиции есть. Ищем следующий уровень."),
    pairs=[
      ("Articles that used to be in the top and dropped. In Search Console we compare periods and look for pages where clicks fell by more than 30% year over year.",
       "Статьи, которые раньше были в топе и просели. В Search Console сравниваем периоды и ищем страницы, где клики упали больше чем на 30% год к году."),
      ("New competitors that were not there at the start. In Ahrefs we open Competing Domains, sort by new ones, and borrow ideas. There are almost always new categories, product types and use cases.",
       "Новые конкуренты, которых не было на старте. В Ahrefs открываем Competing Domains, сортируем по новым и берём идеи. Почти всегда есть новые категории, типы продуктов и сценарии использования."),
      ("New topics in the niche over the last year: new products, changes in the law, trends.",
       "Новые темы в нише за последний год: новые продукты, изменения законодательства, тренды."),
      ("Competition between our own pages. When the site grows, different pages start to get in each other's way.",
       "Конкуренция между своими страницами. Когда сайт вырос, разные страницы начинают мешать друг другу."),
      ("The first chances for template pages: repeating patterns in queries. This is programmatic SEO.",
       "Первые возможности для шаблонных страниц: повторяющиеся паттерны в запросах. Это программатик SEO."),
    ],
    say=("In year two, we look at what we lost and what is new. We compare periods in Search Console, check new competitors in Ahrefs, and see whether our own pages cannibalize each other.",
         "На втором году смотрим, что потеряли и что появилось нового. Сравниваем периоды в Search Console, проверяем новых конкурентов в Ahrefs и смотрим, не каннибализируют ли друг друга наши страницы."))

stage3 = x_item(3, "Third year (2–3 years)", "сайт вырос, накопились проблемы",
    goal=("The site has grown and the structure is more complex. Accumulated problems start to appear.",
          "Сайт вырос, структура усложнилась. Появляются накопленные проблемы."),
    pairs=[
      ("Link profile: sites that linked to us two or more years ago may have degraded. We check Lost Backlinks in Ahrefs for the last 12 months.",
       "Ссылочный профиль: сайты, которые ссылались на нас 2+ года назад, могли деградировать. Смотрим Lost Backlinks в Ahrefs за 12 месяцев."),
      ("Topical blind spots: we rebuild the topic map and compare it with the current site structure.",
       "Тематические белые пятна: заново строим карту тем и сравниваем с текущей структурой сайта."),
      ("Visibility in AI search: a site can be at the top of Google and still not be mentioned in Perplexity or ChatGPT. This is a separate metric.",
       "Видимость в AI-поиске: сайт может быть в топе Google, но не упоминаться в Perplexity или ChatGPT. Это отдельная метрика."),
      ("Aggregator platforms: Wikipedia, Reddit and big niche directories take our queries. It is better to be there than to fight them.",
       "Платформы-агрегаторы: Wikipedia, Reddit и крупные каталоги ниши занимают наши запросы. Лучше быть там, чем бороться с ними."),
      ("Second-level technical problems: long redirect chains and bloated sitemaps.",
       "Технические проблемы второго уровня: длинные цепочки редиректов и раздутые карты сайта."),
      ("Off-site: a network of satellites, to run experiments without risk to the main domain.",
       "Внешнее продвижение (внешка): сеть сателлитов, чтобы ставить эксперименты без риска для основного домена."),
    ],
    say=("By year three, problems have piled up. We check lost backlinks, rebuild the topic map, and measure AI visibility separately, because being in the Google top does not mean being mentioned in ChatGPT.",
         "К третьему году накопились проблемы. Проверяем потерянные ссылки, заново строим карту тем и отдельно измеряем AI-видимость: быть в топе Google не значит быть упомянутым в ChatGPT."))

stage4 = x_item(4, "Mature project (3–5 years)", "пересборка стратегии, а не поиск мелочей",
    goal=("Here we need to rebuild the strategy, not look for single growth points.",
          "Здесь нужна пересборка стратегии, а не поиск отдельных точек роста."),
    pairs=[
      ("Outdated content is the main source of growth. On a mature site, 30–50% of articles no longer match what people search for today, or are outdated on facts.",
       "Устаревший контент — главный источник роста. У зрелого сайта 30–50% статей уже не соответствуют тому, что ищут сегодня, или устарели по фактам."),
      ("In Search Console we look for pages with high impressions but falling clicks. These are candidates for a refresh.",
       "В Search Console ищем страницы с высокими показами, но падающими кликами. Это кандидаты на обновление."),
      ("Updating old articles often brings more traffic than writing new ones.",
       "Обновление старых статей часто даёт больше трафика, чем написание новых."),
      ("Topical coverage: the niche has changed in 3–5 years, so we build the topic map again from scratch and compare it with the site. What competitors cover and we don't becomes the new content plan.",
       "Тематический охват: за 3–5 лет ниша изменилась, поэтому строим карту тем заново с нуля и сравниваем с сайтом. Что закрыли конкуренты, а мы нет, — новый контент-план."),
      ("Template pages: a mature site has built authority, so it is a good time to launch them.",
       "Шаблонные страницы: зрелый сайт накопил авторитет, это хорошее время их запускать."),
      ("A full technical audit from scratch once a year, whatever the stage. We look for thousands of zero-traffic pages that eat the crawl budget, and old JS libraries.",
       "Полный технический аудит с нуля раз в год, независимо от этапа. Ищем тысячи страниц без трафика, которые съедают краулинговый бюджет, и старые JS-библиотеки."),
    ],
    say=("On a mature site, the biggest opportunity is old content. A third to a half of the articles may be outdated, so refreshing them often beats writing new ones.",
         "На зрелом сайте главная возможность — старый контент. От трети до половины статей могут устареть, поэтому обновление часто выгоднее новых текстов."))

timeline_tbl = en_ru_table(
    ["Period", "Focus", "Priority"],
    [
      (("1–3 months", "1–3 месяца"), ("Technical errors, titles, positions 8–30", "Технические ошибки, заголовки, позиции 8–30"), ("Critical", "Критический")),
      (("3–6 months", "3–6 месяцев"), ("Outdated content, new competitors", "Устаревший контент, новые конкуренты"), ("High", "Высокий")),
      (("6–12 months", "6–12 месяцев"), ("Topic gaps, link audit", "Тематические пробелы, ссылочный аудит"), ("High", "Высокий")),
      (("1–2 years", "1–2 года"), ("AI visibility, topic rebuild", "AI-видимость, пересборка тематики"), ("Medium", "Средний")),
      (("Once a year", "Раз в год"), ("Full technical audit", "Полный технический аудит"), ("Always", "Всегда")),
    ])
stage5 = dict(title="5. Priority timeline", sub="что и когда делать: таблица приоритетов",
              body=timeline_tbl + say_block(
                  "If I had to prioritize: first technical errors and titles, then outdated content and new competitors, then topic gaps and links. And once a year, a full technical audit, whatever the stage.",
                  "Если расставлять приоритеты: сначала технические ошибки и заголовки, затем устаревший контент и новые конкуренты, потом тематические пробелы и ссылки. И раз в год полный технический аудит, на любом этапе."))

sec_stages = section(
    "stages", "Часть 2 · Growth Points by Project Stage",
    "четыре этапа жизни сайта: что проверяем и как сказать об этом вслух (20 мин)",
    '<p class="idea">Молодой проект и проект с трёхлетней историей требуют разного подхода: у них разные проблемы и разные источники роста. Прочитайте этап, потом закройте текст и перескажите его вслух по блоку «скажите вслух».</p>'
    + accordion([stage1, stage2, stage3, stage4, stage5], single=True, first_open=True),
)

# proof-check (arithmetic used in the text)
assert 500 * 20 == 10000


# ================================================================ PART 3 · working without access to the client's site
n1 = x_item(1, "When we use it", "клиент не внедряет, нет доступа, разработчик занят",
    goal=("We use this approach when the client has not implemented our tasks for four to six weeks or more, we have no CMS access, or the developer is unavailable or overloaded.",
          "Применяем, когда клиент не внедряет ТЗ больше 4–6 недель, нет доступа к CMS, разработчик недоступен или перегружен."),
    pairs=[
      ("The principle: we move the point of impact from the client's site to the external environment. We get a result without a single change on the site.",
       "Принцип: переносим точку воздействия с сайта клиента на внешнюю среду. Результат достигается без единого изменения на сайте."),
      ("Key nuance: every external asset is not a one-time placement. It lives its own life and needs the same monitoring as the pages of the main site.",
       "Ключевой нюанс: каждый внешний актив — не разовое размещение. Он живёт своей жизнью и требует такого же мониторинга, как страницы основного сайта."),
      ("A drop in positions or indexation on a donor platform can pull down the brand's AI visibility more than anything happening on the client's site. We plan for this in advance.",
       "Просадка позиций или индекса на донорской площадке может утянуть вниз AI-видимость бренда сильнее, чем всё, что происходит на сайте клиента. Закладываем это в план заранее."),
    ],
    say=("Since the changes on your site are on hold, we suggest moving the work outside the site. You get results without any development, but we will monitor every external asset like a page of your own site.",
         "Раз правки на вашем сайте стоят, предлагаем перенести работу вне сайта. Результат будет без разработки, но каждый внешний актив мы будем мониторить как страницу вашего сайта."))

n2 = x_item(2, "Parasite SEO", "контент на сильных сторонних площадках",
    goal=("We publish content on authoritative platforms that already rank or get indexed quickly. We don't need the client's site: we occupy the search results through third-party resources.",
          "Размещаем контент на авторитетных площадках, которые уже ранжируются или быстро индексируются. Сайт клиента не нужен: занимаем выдачу сторонними ресурсами."),
    pairs=[
      ("Platforms by priority: Medium, Substack and LinkedIn Articles for fast indexation and a good DR; Reddit for informational queries, which AI crawlers can also see; Quora for long-tail queries; YouTube; niche directories and aggregators such as Clutch, G2 and Trustpilot.",
       "Площадки по приоритету: Medium, Substack, LinkedIn Articles — быстрая индексация и хороший DR; Reddit — информационные запросы, виден AI-краулерам; Quora — длинные хвосты; YouTube; отраслевые каталоги и агрегаторы вроде Clutch, G2, Trustpilot."),
      ("This list is a starting point, not a final set of platforms.",
       "Этот список — стартовая точка, а не финальный набор площадок."),
      ("A platform's DR does not guarantee a result. Before we take a platform, we check in Ahrefs Content Explorer whether the format we need ranks there in this niche: platform plus best, top or rating.",
       "DR площадки не гарантирует результат. Перед тем как взять площадку, проверяем в Ahrefs Content Explorer, ранжируется ли там нужный формат в этой нише: площадка плюс best, top или rating."),
      ("In practice, Notion, GitHub and Google Sites, Docs and Groups were empty in this check, even with a good DR.",
       "На практике Notion, GitHub и Google Sites, Docs, Groups оказались пустыми по этой проверке, несмотря на хороший DR."),
      ("Subscription risk: on some platforms an article stays in the index only while the monthly plan is paid. These are running costs, not a one-time purchase.",
       "Риск подписки: на некоторых площадках статья остаётся в индексе, только пока оплачен ежемесячный тариф. Это постоянные расходы, а не разовая покупка."),
      ("What we do: take the client's queries from positions 8–30 in GSC, write articles for the same queries, mention the brand naturally, link to the site, and track the parasite pages separately.",
       "Что делаем: берём запросы клиента с позиций 8–30 в GSC, пишем статьи под те же запросы, органично упоминаем бренд, ссылаемся на сайт и отслеживаем паразитные страницы отдельно."),
      ("Top-list format: a title with the year, a short intro, a selection checklist of 5–7 points, a card for each company, a how-to-choose block, an FAQ and a conclusion. Every company gets the same amount of text, including the client.",
       "Формат топ-листа: заголовок с годом, короткое вступление, чек-лист отбора из 5–7 пунктов, карточка на каждую компанию, блок «как выбрать», FAQ и вывод. Объём текста одинаковый для всех, включая клиента."),
      ("Why equal volume: if the client gets more text, it looks like paid content. That lowers the reader's trust and raises the risk of moderation.",
       "Почему объём одинаковый: если клиенту дать больше текста, это выглядит как заказной материал. Доверие читателя падает, а риск модерации растёт."),
    ],
    say=("Parasite SEO can show results in two to four weeks. But we only use platforms where we have confirmed that this format ranks in your niche, because a high DR alone says nothing.",
         "Паразитное SEO может дать результат через 2–4 недели. Но мы берём только площадки, где подтвердили, что такой формат ранжируется в вашей нише: сам по себе высокий DR ничего не говорит."))

n3 = x_item(3, "Risk: one asset, many citations", "концентрация риска на практике",
    goal=("Here is a case from practice.",
          "Пример из практики."),
    pairs=[
      ("The drop of one key parasite article coincided with almost a twofold fall in direct brand citations in Yandex Alice, and a noticeable fall in citations in Google AI Overview. It happened within a month, with no changes on the client's site.",
       "Падение одной ключевой паразитной статьи совпало с почти двукратным падением прямых цитирований бренда в Яндекс Алисе и заметным падением цитирований в Google AI Overview. Это произошло за месяц без изменений на сайте клиента."),
      ("If a large share of a brand's citations depends on one or two assets, that is risk concentration. We want to see it in advance, not afterwards in the report.",
       "Если значимая доля цитирований бренда держится на одном-двух активах, это концентрация риска. Мы хотим видеть её заранее, а не постфактум в отчёте."),
    ],
    say=("I want to flag one risk: if one article carries a big share of your AI citations, its drop pulls the whole metric down. That's why we track the top assets separately and don't rely on one platform.",
         "Хочу обозначить риск: если одна статья несёт большую долю ваших AI-цитирований, её просадка утянет вниз всю метрику. Поэтому мы отслеживаем главные активы отдельно и не опираемся на одну площадку."))

n4 = x_item(4, "Satellites", "отдельные сайты под кластеры запросов",
    goal=("Satellites are separate sites for specific clusters of queries. We have full control over layout, content, speed and structure.",
          "Сателлиты — отдельные сайты под конкретные кластеры запросов. Полный контроль над вёрсткой, контентом, скоростью и структурой."),
    pairs=[
      ("When they are justified: the client does not implement critical fixes for more than two months; there is a high-volume cluster that the client's site physically cannot cover; or we need to test hypotheses without risk for the main domain.",
       "Когда оправданы: клиент не внедряет критичные правки больше двух месяцев; есть высокочастотный кластер, который сайт клиента физически не может закрыть; нужно тестировать гипотезы без риска для основного домена."),
      ("We choose keys and domains with a checklist, not at random: commercial intent, long-tail variations, low Difficulty with high Volume, and a manual SERP check for red flags.",
       "Ключи и домены отбираем по чек-листу, а не наугад: коммерческий интент, хвосты ключа, низкий Difficulty при высоком Volume и ручная проверка выдачи на красные флаги."),
      ("SERP red flags: mostly homepages of big brands, a top full of other people's satellites or parasite pages with a heavy link profile, and domains with DR 60+ in the top.",
       "Красные флаги в выдаче: в основном главные страницы крупных брендов, топ забит чужими сателлитами или паразиткой с плотным ссылочным, в топе домены с DR 60+."),
      ("We check link weight at the level of the page, not the domain. A donor can have a high domain DR and zero backlinks on the page in the top. That means a low real barrier to entry.",
       "Ссылочный вес смотрим на уровне страницы, а не домена. У донора может быть высокий DR домена и ноль ссылок на странице в топе. Это низкий реальный барьер входа."),
      ("Hosting: English satellites can use free static hosting, such as Cloudflare Pages, Netlify or Vercel, with deployment through GitHub, automatic SSL and a CDN. Russian satellites are better on paid hosting in Russia, for stable access from Yandex and Russian users.",
       "Хостинг: английские сателлиты можно держать на бесплатном статическом хостинге (Cloudflare Pages, Netlify, Vercel): деплой через GitHub, автоматический SSL, CDN. Для русских лучше платный хостинг в России: стабильнее доступ для Яндекса и российских пользователей."),
      ("Search Console and the local webmaster tool, Yandex Webmaster for Russia, are required for every satellite from day one. It is the only way to see an indexation problem in time.",
       "Search Console и локальный вебмастер (для России — Яндекс.Вебмастер) обязательны для каждого сателлита с первого дня. Это единственный способ вовремя увидеть проблему с индексацией."),
      ("After launch, a basic link push speeds up indexation and passes first weight. We can plan the budget for the whole network at once, which is cheaper.",
       "После запуска базовый ссылочный прогон ускоряет индексацию и передаёт первичный вес. Бюджет можно планировать на всю сеть сразу, так дешевле."),
      ("Content part: a domain for the topic, not the brand; a minimal structure for one silo; content written from scratch to the EAV standard; a link to the client's main site; and, after traffic builds up, a decision to hand the site over or keep running it.",
       "Контентная часть: домен под тематику, а не под бренд; минимальная структура под один SILO; контент с нуля по стандарту EAV; ссылка на основной сайт клиента; после накопления трафика — решение передать сайт или продолжить вести."),
    ],
    say=("With a dedicated resource, a network of ten or more domains can be launched within one reporting period. But results in positions and traffic usually take two to three months, so let's plan these two timelines separately.",
         "При выделенном ресурсе сеть из 10+ доменов можно развернуть за один отчётный период. Но результат в позициях и трафике обычно приходит через 2–3 месяца, поэтому давайте планировать эти два срока отдельно."))

n5 = x_item(5, "External publications", "публикации на трастовых площадках",
    goal=("These are native publications in media, blogs and industry sites.",
          "Нативные публикации в СМИ, блогах и отраслевых изданиях."),
    pairs=[
      ("What they give: brand mentions in sources that LLMs learn from; links to the client's site, which means link weight without changes on the site; and growth of the brand's AI visibility. Our GEO manual says we need 30–50 such publications.",
       "Что дают: упоминания бренда в источниках, на которых обучаются LLM; ссылки на сайт клиента, то есть ссылочный вес без изменений на сайте; рост AI-видимости бренда. По нашему GEO-мануалу нужно 30–50 таких публикаций."),
      ("Benchmark from one project: DR grew from 2.7 to 33 in one active reporting period, with outreach, easy links and English press releases. Referring domains grew by 162, and backlinks by 188.",
       "Ориентир с одного проекта: DR вырос с 2.7 до 33 за один активный отчётный период (аутричи, лёгкие ссылки, пресс-релизы на английском). Ссылающиеся домены выросли на 162, бэклинки — на 188."),
      ("Formats: guest articles in industry blogs, press releases, expert comments in existing articles, and top-lists where the brand must be on the list.",
       "Форматы: гостевые статьи в отраслевых блогах, пресс-релизы, экспертные комментарии в существующих статьях, топ-листы, где бренд обязан быть в списке."),
      ("How to find platforms: in Ahrefs Content Explorer, a niche topic with a DR above 40 filter, and look for an authors or guest posts section; in Google, search for guest post plus the topic; and check where competitors get their dofollow links in Site Explorer.",
       "Как искать площадки: в Ahrefs Content Explorer берём тему ниши с фильтром DR выше 40 и ищем раздел авторов или гостевых постов; в Google ищем guest post плюс тема; в Site Explorer смотрим, откуда у конкурентов dofollow-ссылки."),
      ("We don't hesitate to experiment, but we agree on risks with the team lead first.",
       "Не боимся экспериментировать, но риски сначала согласуем с тимлидом."),
    ],
    say=("On one project, DR went from 2.7 to 33 in a single active period. I can share it as a benchmark of the order of effect, not a promise for your site.",
         "На одном проекте DR вырос с 2,7 до 33 за один активный период. Могу привести это как ориентир порядка эффекта, а не как обещание для вашего сайта."))

n6 = x_item(6, "Optimizing external profiles", "не нужен разработчик вообще",
    goal=("This does not require a developer at all. We work with what already exists, or create it in one day.",
          "Разработчик не нужен вообще. Работаем с тем, что уже есть, или создаём за один день."),
    pairs=[
      ("Google Business Profile: photos, a description with keywords, categories and posts, which are indexed separately.",
       "Google Business Profile: фото, описание с ключами, категории и посты (они индексируются отдельно)."),
      ("Wikidata: create or complete the entity. It is a direct signal for the Knowledge Graph.",
       "Wikidata: создать или дополнить сущность. Это прямой сигнал для Knowledge Graph."),
      ("Crunchbase and LinkedIn Company: fill them in completely and connect them with sameAs links.",
       "Crunchbase и LinkedIn Company: заполнить полностью и связать через sameAs."),
      ("Review sites and niche directories: update the descriptions for the key queries.",
       "Отзовики и каталоги ниши: обновить описания под ключевые запросы."),
      ("YouTube channel: the channel and video descriptions for related queries.",
       "YouTube-канал: описания канала и видео под связанные запросы."),
    ],
    say=("This takes one to two weeks and needs no developer. The brand's visibility in the Knowledge Graph and in AI answers can grow without a single change on your site.",
         "Это занимает 1–2 недели и не требует разработчика. Видимость бренда в Knowledge Graph и в ответах ИИ может вырасти без единой правки на вашем сайте."))

matrix_tbl = en_ru_table(
    ["Situation", "Tool", "Time to result", "Practical nuance"],
    [
      (("No implementation, we need fast traffic", "Нет внедрения, нужен быстрый трафик"),
       ("Parasite SEO", "Паразитное SEO"), ("2–4 weeks", "2–4 недели"),
       ("Only on platforms with a confirmed ranking pattern for the format in the niche. DR alone means nothing.",
        "Только на площадках с подтверждённым паттерном ранжирования формата в нише. DR сам по себе ничего не значит.")),
      (("No implementation, we need AI visibility in a new geo or market", "Нет внедрения, нужна AI-видимость на новом гео или рынке"),
       ("External publications and profiles on a platform with a confirmed pattern in this geo", "Внешние публикации и профили на площадке с подтверждённым паттерном в этом гео"),
       ("4–8 weeks", "4–8 недель"),
       ("In a new market, classic parasite SEO may find no pattern at all. Then a working channel can be, for example, LinkedIn Pulse, based on a local example of the format.",
        "На новом рынке классическое паразитное SEO может вообще не найти паттерна. Тогда рабочим каналом может стать, например, LinkedIn Pulse по найденному локальному примеру формата.")),
      (("A long-term block, an important cluster", "Долгосрочный блок, важный кластер"),
       ("Satellite", "Сателлит"), ("2–3 months to results in positions", "2–3 месяца до результата в позициях"),
       ("The network itself can be launched faster, within one period. Choosing domains and keys is the hardest stage, and we can't save on it.",
        "Саму сеть при ресурсе можно запустить быстрее, за один период. Отбор доменов и ключей — самый трудоёмкий этап, на нём экономить нельзя.")),
      (("Nothing at all, we need a fast signal", "Нет ничего, нужен быстрый сигнал"),
       ("GBP + Wikidata + Crunchbase", "GBP + Wikidata + Crunchbase"), ("1–2 weeks", "1–2 недели"),
       ("—", "—")),
    ])
n7 = dict(title="7. Choosing the tool", sub="матрица: ситуация → инструмент → срок",
          body=matrix_tbl + say_block(
              "Here is how we choose. For a fast result, parasite SEO. For a long-term cluster, a satellite. For a quick signal with no resources, business profiles and Wikidata.",
              "Вот как мы выбираем. Для быстрого результата — паразитное SEO. Для долгосрочного кластера — сателлит. Для быстрого сигнала без ресурсов — бизнес-профили и Wikidata."))

n8 = x_item(8, "Documenting external work", "один документ «External Assets»",
    goal=("We record all external activity in one separate document: External Assets. In essence, it is a report on off-site work.",
          "Все внешние активности фиксируем в отдельном документе External Assets. По сути, это отчёт по внешке."),
    pairs=[
      ("For each asset we write the URL, the platform DR, the publication date, the target query and the indexation status.",
       "По каждому активу указываем URL, DR площадки, дату публикации, целевой запрос и статус индексации."),
      ("For the top three to five assets, we also record the approximate share of AI citations tied to each one.",
       "По каждому из топ-3–5 активов дополнительно фиксируем примерную долю AI-цитирований, завязанную на него."),
      ("If 30–40% of a brand's AI visibility rests on one article on one platform, its drop will predictably pull the whole metric down. We plan this as a risk for the reporting period.",
       "Если 30–40% AI-видимости бренда держится на одной статье на одной площадке, её просадка предсказуемо утянет вниз всю метрику. Закладываем это в план отчётного периода как риск."),
    ],
    say=("We keep a single External Assets sheet with every URL, its DR and indexation status. If any asset carries too large a share of citations, we flag it before it becomes a problem in the report.",
         "Мы ведём единый лист External Assets: каждый URL, его DR и статус индексации. Если какой-то актив несёт слишком большую долю цитирований, мы сообщаем об этом до того, как это станет проблемой в отчёте."))

sec_noaccess = section(
    "no-access", "Часть 3 · Working Without Access to the Client&rsquo;s Site",
    "что делать, когда сайт клиента недоступен: инструменты, риски и фразы (25 мин)",
    accordion([n1, n2, n3, n4, n5, n6, n7, n8], single=True, first_open=True),
)

# ================================================================ PART 4 · programmatic SEO
p1 = x_item(1, "What it is", "тысячи страниц по одному шаблону",
    goal=("Programmatic SEO means we create thousands of pages automatically from one template, inserting different data. For example, a page for every city and service, or for every car model.",
          "Программатик SEO — это когда мы автоматически создаём тысячи страниц по одному шаблону, подставляя разные данные. Например, страница под каждый город и услугу или под каждую модель автомобиля."),
    pairs=[
      ("The main trap: if all the pages are the same, Google will remove them from the index. Every page must have a unique block of real data.",
       "Главная ловушка: если все страницы одинаковые, Google удалит их из индекса. На каждой странице должен быть уникальный блок реальных данных."),
      ("The key moment is finding a data source, training the AI to mark up the data correctly, and building a template that presents the processed data better than competitors did.",
       "Ключевой момент — найти источник данных, обучить ИИ корректно размечать их и сделать шаблон, который показывает обработанные данные лучше, чем у конкурентов."),
      ("We always start from usefulness for the audience and the pain we close.",
       "Всегда отталкиваемся от пользы для аудитории и боли, которую закрываем."),
    ],
    say=("Programmatic SEO means taking real data and presenting it in a template better than competitors do. Copies of one page do not work: Google will drop them.",
         "Программатик SEO — это реальные данные в шаблоне, поданные лучше, чем у конкурентов. Копии одной страницы не работают: Google их удалит."))

when_tbl = en_ru_table(
    ["Question", "The answer we need"],
    [
      (("Is there a repeating pattern of queries?", "Есть повторяющийся паттерн запросов?"),
       ("Yes: city + service, brand vs brand, product + characteristic.", "Да: город + услуга, бренд против бренда, продукт + характеристика.")),
      (("Is the volume big enough?", "Достаточный объём?"),
       ("At least 100+ pages with real demand, otherwise it does not pay off.", "Минимум 100+ страниц с реальным спросом, иначе не окупается.")),
      (("Is there unique data for each page?", "Есть уникальные данные под каждую страницу?"),
       ("Yes. Without it, Google demotes the pages as duplicate content.", "Да. Иначе Google пессимизирует их как дублированный контент.")),
      (("Does the CMS support template pages?", "CMS поддерживает шаблонные страницы?"),
       ("Yes, or we use a headless solution.", "Да, или используем headless-решение.")),
    ])
p2 = dict(title="2. When it makes sense", sub="четыре вопроса перед стартом",
          body=when_tbl + say_block(
              "Before we start, we check four things: a repeating pattern, enough volume, unique data for each page, and a CMS that supports template pages.",
              "Прежде чем начать, проверяем четыре вещи: повторяющийся паттерн, достаточный объём, уникальные данные под каждую страницу и CMS, которая поддерживает шаблонные страницы."))

p3 = x_item(3, "Typical patterns", "что именно можно масштабировать",
    pairs=[
      ("City + service: 500 cities times 20 services equals 10,000 pages.",
       "Город + услуга: 500 городов на 20 услуг — это 10 000 страниц."),
      ("Brand A vs Brand B: all combinations in the niche.", "Бренд A против бренда B: все комбинации в нише."),
      ("Product + price, reviews or where to buy.", "Продукт + цена, отзывы или где купить."),
      ("Profession + salary in a city.", "Профессия + зарплата в городе."),
      ("Anything that updates dynamically: exchange rates, weather, schedules.",
       "Всё, что обновляется динамически: курсы валют, погода, расписания."),
      ("Wiki-type pages, news, and changes in regulations and laws in the niche.",
       "Страницы типа Wiki, новости, изменения в регуляциях и законах в нише."),
      ("By niche: any aggregators and reference sites with a lot of data.",
       "По нишам: любые агрегаторы и справочники, где много данных."),
    ],
    say=("A good pattern is where people repeat the same search with a different city, brand or product. 500 cities times 20 services is already 10,000 pages, so we must be sure each one has something unique.",
         "Хороший паттерн — когда люди повторяют один и тот же поиск с другим городом, брендом или продуктом. 500 городов на 20 услуг — это уже 10 000 страниц, поэтому надо быть уверенными, что на каждой есть что-то уникальное."))

combo_tbl = en_ru_table(
    ["Niche", "Data combination", "What we get"],
    [
      (("Auto", "Авто"), ("NHTSA + Fuel Economy + CarQuery", "NHTSA + Fuel Economy + CarQuery"),
       ("A page for every model: safety + fuel use + specifications", "Страница под каждую модель: безопасность + расход + характеристики")),
      (("Real estate", "Недвижимость"), ("Census + Walk Score + Open-Meteo", "Census + Walk Score + Open-Meteo"),
       ("A page for every district: demographics + convenience + climate", "Страница под каждый район: демография + удобство + климат")),
      (("Salaries", "Зарплаты"), ("BLS + O*NET + Adzuna", "BLS + O*NET + Adzuna"),
       ("A page for profession × state: official statistics + live vacancies", "Страница под профессию × штат: официальная статистика + живые вакансии")),
      (("Travel", "Туризм"), ("REST Countries + Numbeo + Open-Meteo", "REST Countries + Numbeo + Open-Meteo"),
       ("A page for every city, with data that updates automatically", "Страница под каждый город, данные обновляются автоматически")),
    ])
p4 = dict(title="4. Data sources", sub="API и лучшие комбинации",
          body=pairs_list([
              ("Pages that can't be copied are built on two or three APIs at the same time.",
               "Страницы, которые нельзя скопировать, строятся на двух-трёх API одновременно."),
              ("We can always ask AI to find free and paid APIs for the task.",
               "Всегда можно попросить ИИ найти бесплатные и платные API под задачу."),
              ("Caution: Google checks medical pages very strictly. Without a serious expert layer, programmatic SEO in this niche is dangerous.",
               "Осторожно: Google жёстко проверяет медицинские страницы. Без серьёзного экспертного слоя программатик в этой нише опасен."),
          ]) + combo_tbl + say_block(
              "The strongest pages combine two or three data sources, for example safety data, fuel economy and specifications for every car model. That is hard for a competitor to copy.",
              "Самые сильные страницы объединяют два-три источника данных, например данные по безопасности, расходу топлива и характеристикам для каждой модели авто. Конкуренту это трудно скопировать."))

p5 = x_item(5, "Is the project ready?", "пять шагов проверки",
    pairs=[
      ("Step 1, the base: is there a repeating, systematic pattern of intent, not a one-off pain? If the site is new, or the content is timely, we look for the pattern in market demand and competitor behavior, because the site has no history yet.",
       "Шаг 1, база: есть ли повторяющийся системный паттерн интента, а не разовая боль? Если сайт новый или контент timely, ищем паттерн в спросе рынка и поведении конкурентов, потому что своей истории ещё нет."),
      ("Step 2, GSC, only if the site is about three to six months old or more: we look for queries with repeating variables, such as city, brand or product. If one page ranks for 50+ variations, that is a signal. For new projects we skip this step.",
       "Шаг 2, GSC, только если сайту от 3–6 месяцев и есть история: ищем запросы с повторяющимися переменными (город, бренд, продукт). Если одна страница ранжируется по 50+ вариациям, это сигнал. Для новых проектов этот шаг пропускаем."),
      ("Step 3, Ahrefs Keywords Explorer, which works at any site age: we take a base query, use the Include filter with a list of cities, brands or attributes, and add up the volume. From 10,000 visits a month for the pattern, programmatic SEO generally pays off.",
       "Шаг 3, Ahrefs Keywords Explorer, работает для сайта любого возраста: берём базовый запрос, фильтр Include со списком городов, брендов или атрибутов и суммируем объём. От 10 000 визитов в месяц по паттерну программатик в целом окупается."),
      ("If Ahrefs or GSC show zero, that does not always mean there is no demand. The source may simply not see the long tail. Then we check by hand: the real SERP, autocomplete, Wordstat and Trends, forums and communities.",
       "Если Ahrefs или GSC показывают ноль, это не всегда значит, что спроса нет. Источник может просто не видеть длинный хвост. Тогда проверяем руками: реальную выдачу, автокомплит, Wordstat и Trends, форумы и сообщества."),
      ("Step 4, competitors, the key signal for new projects: in Ahrefs Top Pages we look for URL patterns like /city-service/ or /brand-vs-brand/. We check whether the competitor grows because of this section. If several players confirm the pattern and grow, that is stronger than one example.",
       "Шаг 4, конкуренты, ключевой сигнал для новых проектов: в Ahrefs Top Pages ищем URL-паттерны вроде /city-service/ или /brand-vs-brand/. Смотрим, растёт ли конкурент именно за счёт этого раздела. Если паттерн подтверждают несколько игроков и растут, это сильнее одного примера."),
      ("Step 5, our own data: does the client have a database for this pattern, or can we collect it quickly? Is there a free or available API? Will every page really differ in content? If the full database is not ready but demand is confirmed, we build 20–50 pages by hand as an MVP and test the hypothesis.",
       "Шаг 5, свои данные: есть ли у клиента база под этот паттерн или можно быстро собрать? Есть ли доступный API? Будут ли страницы реально отличаться по содержанию? Если полной базы нет, но спрос подтверждён, вручную собираем 20–50 страниц как MVP и проверяем гипотезу."),
      ("Timely content, such as news: here the deciding factor is not history in GSC but the update mechanism, meaning how fast and cheap a page can be updated for a new event.",
       "Timely-контент (новости): здесь решает не история в GSC, а механизм обновления, то есть насколько быстро и дёшево страница обновляется под новое событие."),
    ],
    say=("To see if you are ready, we check the pattern, the demand and the competitors, and then your data. If the demand is real but the database is not ready, we start with 20 to 50 pages as an MVP.",
         "Чтобы понять, готовы ли вы, проверяем паттерн, спрос и конкурентов, а затем ваши данные. Если спрос реальный, а базы пока нет, начинаем с 20–50 страниц как MVP."))

p6 = x_item(6, "Rollout and links", "как выпускать и что с ссылками",
    pairs=[
      ("On a large programmatic project, we never send everything to indexing at once. We release small batches within one sub-niche, watch indexation, and only then move to the next sub-niche.",
       "На крупном программатик-проекте нельзя отдавать всё на индексацию сразу. Выпускаем небольшими партиями в рамках одной субниши, смотрим на индексацию и только потом переходим к следующей."),
      ("Links are another difficulty: we have to build links to the host, and we cannot cover every direction.",
       "Ссылки — ещё одна сложность: приходится качать хост, а на все направления ссылок не напасёшься."),
      ("We tested pouring link weight onto the target URLs through hub pages. In theory it should work, but in practice it didn't.",
       "Мы тестировали наливать ссылочный вес на целевые URL массово через хабовые страницы. По идее должно сработать, но на практике не получилось."),
    ],
    say=("We would not launch everything at once. We release one sub-niche in a small batch, check that it gets indexed, and only then move on. One more note: link support is hard at this scale, and hub pages did not work in our tests.",
         "Мы бы не запускали всё сразу. Выпускаем одну субнишу небольшой партией, проверяем, что она индексируется, и только потом идём дальше. И ещё одно замечание: ссылочную поддержку на таком масштабе обеспечить трудно, а хабовые страницы в наших тестах не сработали."))

sec_prog = section(
    "programmatic", "Часть 4 · Programmatic SEO",
    "шаблонные страницы: когда это работает, где брать данные и как выпускать (20 мин)",
    accordion([p1, p2, p3, p4, p5, p6], single=True, first_open=True),
)


# ================================================================ PART 5 · client questions (spoken practice)
def qa_item(num, topic, q_en, q_ru, a_en, a_ru):
    body = f'''<ul class="phrase-list">
      <li><span class="tag-role">клиент спрашивает</span><br><span class="en">{q(q_en)}</span><span class="ru">— {e(q_ru)}</span></li>
      <li><span class="tag-role">образец ответа</span><br><span class="en">{q(a_en)}</span><span class="ru">— {e(a_ru)}</span></li>
    </ul>'''
    return dict(title=f"{num}. {q_en}", sub=topic, body=body)


QA_STAGES = [
  qa_item(1, "второй год, трафик стоит",
    "We've worked together for a year and a half. Why is the traffic flat now?",
    "Мы работаем полтора года. Почему трафик сейчас стоит?",
    "Fair question. At this stage the basic fixes are done, so we look for the next level. First, we compare periods in Search Console and look for pages where clicks fell by more than 30% year over year. Second, we check new competitors in Ahrefs. Third, we check whether our own pages compete with each other. I'll send you the list by Friday.",
    "Справедливый вопрос. На этом этапе базовые правки сделаны, поэтому мы ищем следующий уровень. Во-первых, сравниваем периоды в Search Console и ищем страницы, где клики упали больше чем на 30% год к году. Во-вторых, проверяем новых конкурентов в Ahrefs. В-третьих, смотрим, не конкурируют ли наши страницы друг с другом. Пришлю список к пятнице."),
  qa_item(2, "новый сайт, ожидания",
    "Our site is six months old. What will you fix first, and how fast will we see results?",
    "Нашему сайту полгода. Что вы исправите в первую очередь и как быстро увидим результат?",
    "First, we remove what blocks the site from search: indexation, redirects, titles, and pages at positions 8 to 30 with a low CTR. These are quick wins, and we expect the first results within two to six weeks. We'll measure the effect in Search Console and report only what the data shows.",
    "Сначала убираем то, что мешает сайту попасть в поиск: индексацию, редиректы, заголовки и страницы на позициях 8–30 с низким CTR. Это быстрые победы, первые результаты ждём в течение 2–6 недель. Эффект измерим в Search Console и сообщим только то, что покажут данные."),
  qa_item(3, "статья просела",
    "This article was in the top last year, and now it gets far fewer clicks. What should we do?",
    "Эта статья в прошлом году была в топе, а сейчас кликов намного меньше. Что делать?",
    "That is a typical candidate for a refresh. We compare the periods in Search Console, see which queries lost clicks, and check what the pages in the top cover now. Then we update the article, so it is current and complete again. Updating an old article often brings more traffic than writing a new one.",
    "Это типичный кандидат на обновление. Сравниваем периоды в Search Console, смотрим, какие запросы потеряли клики, и проверяем, что сейчас закрывают страницы из топа. Затем обновляем статью, чтобы она снова была актуальной и полной. Обновление старой статьи часто даёт больше трафика, чем новая."),
  qa_item(4, "Google есть, ChatGPT нет",
    "We are in the Google top. Why doesn't ChatGPT mention us?",
    "Мы в топе Google. Почему нас не упоминает ChatGPT?",
    "AI visibility is a separate metric. A site can be at the top of Google and still not be mentioned in ChatGPT or Perplexity. We would first check how AI bots see your site, and then look at where your brand is mentioned outside it. I can't promise a result, but we will measure it separately.",
    "AI-видимость — отдельная метрика. Сайт может быть в топе Google, но не упоминаться в ChatGPT или Perplexity. Сначала мы проверим, как AI-боты видят ваш сайт, а затем посмотрим, где бренд упоминается вне него. Результат обещать не могу, но будем измерять его отдельно."),
  qa_item(5, "зрелый сайт, старый контент",
    "Why do you want to update old articles instead of writing new ones?",
    "Почему вы хотите обновлять старые статьи, а не писать новые?",
    "On a mature site, 30 to 50% of the articles no longer match what people search for today, or are outdated on facts. The ones with high impressions but falling clicks are the best candidates. A refresh often brings more traffic than a new article, and it is faster to do.",
    "На зрелом сайте 30–50% статей уже не соответствуют тому, что ищут сегодня, или устарели по фактам. Лучшие кандидаты — статьи с высокими показами и падающими кликами. Обновление часто даёт больше трафика, чем новая статья, и делается быстрее."),
  qa_item(6, "агрегаторы в выдаче",
    "Wikipedia and Reddit rank for our queries. Should we try to beat them?",
    "По нашим запросам ранжируются Wikipedia и Reddit. Нужно пытаться их обогнать?",
    "Usually it is better to be there than to fight them. Big aggregators and platforms take many of our queries, so we would add a presence on those platforms, and keep the site focused on what only you can offer.",
    "Обычно лучше быть там, чем бороться с ними. Крупные агрегаторы и платформы занимают много наших запросов, поэтому мы добавили бы присутствие на этих платформах, а сайт сосредоточили на том, что можете дать только вы."),
]

QA_ACCESS = [
  qa_item(7, "разработчик занят",
    "Our developer is busy for another two months. Can you still do anything?",
    "Наш разработчик занят ещё два месяца. Вы всё равно что-то можете сделать?",
    "Yes. When changes on the site are on hold, we move the work outside it. We can publish on platforms where this format already ranks in your niche, place external publications, and update your business profiles. None of this needs a developer. We will track every external asset like a page of your own site.",
    "Да. Когда правки на сайте стоят, мы переносим работу вне него. Можем публиковаться на площадках, где такой формат уже ранжируется в вашей нише, размещать внешние публикации и обновить бизнес-профили. Разработчик для этого не нужен. Каждый внешний актив мы будем отслеживать как страницу вашего сайта."),
  qa_item(8, "выбор площадки",
    "Why not post on Medium? It has a high DR.",
    "Почему не разместить на Medium? У него высокий DR.",
    "A platform's DR does not guarantee a result. Before we choose a platform, we check in Ahrefs whether the format we need actually ranks there in your niche. In our checks, some platforms with a good DR had nothing ranking for best, top or rating queries. The ranking pattern matters more than the DR.",
    "DR площадки не гарантирует результата. Прежде чем выбрать площадку, мы проверяем в Ahrefs, ранжируется ли там нужный формат в вашей нише. В наших проверках у некоторых площадок с хорошим DR по запросам best, top и rating не было ничего в выдаче. Паттерн ранжирования важнее DR."),
  qa_item(9, "риск паразитки",
    "Is parasite SEO safe? What if the platform removes our article?",
    "Паразитное SEO безопасно? Что, если площадка удалит нашу статью?",
    "It carries a real risk, and we plan for it. An external asset lives its own life, so we track it separately. Some platforms keep an article in the index only while a subscription is paid, so we count that as a running cost. We also record how much of your AI visibility depends on each asset, so no single article becomes a single point of failure.",
    "Риск реален, и мы его закладываем. Внешний актив живёт своей жизнью, поэтому мы отслеживаем его отдельно. Некоторые площадки держат статью в индексе, только пока оплачена подписка, и мы считаем это постоянными расходами. Также мы фиксируем, какая доля вашей AI-видимости зависит от каждого актива, чтобы ни одна статья не стала единственной точкой отказа."),
  qa_item(10, "сателлиты: сроки",
    "Can you launch a network of satellites quickly? When will it rank?",
    "Можете быстро запустить сеть сателлитов? Когда она начнёт ранжироваться?",
    "With a dedicated resource, ten or more domains can be launched within one reporting period, if the keys and domains are carefully selected first. But results in positions and traffic usually take two to three months. We should plan these two timelines separately.",
    "При выделенном ресурсе 10+ доменов можно запустить за один отчётный период, если сначала тщательно отобраны ключи и домены. Но результат в позициях и трафике обычно приходит через 2–3 месяца. Эти два срока стоит планировать отдельно."),
  qa_item(11, "топ-лист и равный объём",
    "Why does our top-list give the same amount of text to every company, including us?",
    "Почему в топ-листе одинаковый объём текста для каждой компании, включая нас?",
    "If the client gets more text, the article looks like paid content. That lowers the reader's trust and increases the risk of moderation on the platform. Equal volume keeps the list credible, and that is what helps it stay in the results.",
    "Если клиенту дать больше текста, статья выглядит как заказной материал. Доверие читателя падает, а риск модерации на площадке растёт. Равный объём сохраняет достоверность списка, а это помогает ему удержаться в выдаче."),
  qa_item(12, "прозрачность внешки",
    "How will I know what you do outside our website?",
    "Как я узнаю, что вы делаете вне нашего сайта?",
    "We keep one document called External Assets. For every asset, it has the URL, the platform DR, the publication date, the target query and the indexation status. For the top assets, we also note their share of AI citations. You will see this in every report.",
    "Мы ведём один документ External Assets. По каждому активу в нём есть URL, DR площадки, дата публикации, целевой запрос и статус индексации. Для главных активов мы также указываем их долю AI-цитирований. Вы будете видеть это в каждом отчёте."),
]

QA_PROG = [
  qa_item(13, "10 000 страниц сразу",
    "I want a page for every city and service, about 10,000 pages. Can we publish them all next week?",
    "Я хочу страницу под каждый город и услугу, около 10 000 страниц. Опубликуем всё на следующей неделе?",
    "I would not publish them all at once. First we check that there is real demand, that we have unique data for every page, and that your CMS supports template pages. Then we build 20 to 50 pages as an MVP, release small batches within one sub-niche, and watch indexation before we move to the next one.",
    "Публиковать всё сразу не стоит. Сначала проверим, что есть реальный спрос, что у нас есть уникальные данные под каждую страницу и что ваша CMS поддерживает шаблонные страницы. Затем сделаем 20–50 страниц как MVP, выпустим небольшими партиями в рамках одной субниши и посмотрим на индексацию, прежде чем двигаться дальше."),
  qa_item(14, "ноль объёма в Ahrefs",
    "Ahrefs shows almost no volume for this pattern. Does that mean there is no demand?",
    "Ahrefs показывает почти нулевой объём по этому паттерну. Значит ли это, что спроса нет?",
    "Not always. Often the tool simply doesn't see the long tail. We would check by hand: the real search results, autocomplete, Wordstat and Trends, and forums. We would also see whether competitors grow because of this kind of page. If demand is confirmed, we can test it on a small MVP.",
    "Не всегда. Часто инструмент просто не видит длинный хвост. Мы проверим вручную: реальную выдачу, автокомплит, Wordstat и Trends, форумы. А также посмотрим, растут ли конкуренты за счёт таких страниц. Если спрос подтвердится, проверим его на небольшом MVP."),
  qa_item(15, "скопировать конкурента",
    "Can't we just copy a competitor's template pages?",
    "Может, просто скопируем шаблонные страницы конкурента?",
    "That is risky. If our pages are the same as theirs, Google may remove them from the index. Every page needs a unique block of real data. The key is a good data source and a template that presents the data better than competitors do. Often we combine two or three sources, which is hard to copy.",
    "Это рискованно. Если наши страницы такие же, как у них, Google может удалить их из индекса. На каждой странице нужен уникальный блок реальных данных. Главное — хороший источник данных и шаблон, который показывает данные лучше, чем у конкурентов. Часто мы объединяем два-три источника, а это трудно скопировать."),
  qa_item(16, "медицинская ниша",
    "Can we use this approach for a medical website?",
    "Можно ли применить этот подход для медицинского сайта?",
    "I would be very careful. Google checks medical pages strictly, and without a serious expert layer, programmatic SEO in this niche is dangerous. If we do it, it must be built on trusted data and reviewed by medical experts.",
    "Здесь нужна большая осторожность. Google жёстко проверяет медицинские страницы, и без серьёзного экспертного слоя программатик в этой нише опасен. Если делать, то на надёжных данных и с проверкой врачами-экспертами."),
]

QA_INTRO = '''
<div class="info-card">
  <div class="info-head"><h3>Как тренироваться<small>вслух, по 1–2 минуты на вопрос</small></h3></div>
  <p class="idea">Закройте образец. Прочитайте вопрос клиента и ответьте вслух за 30–60 секунд, 3–4 предложения. Потом откройте образец и сверьте: тот ли смысл, названа ли проверка, честно ли сказан срок. В паре один задаёт вопрос, второй отвечает. Удачные фразы можно записать, чтобы не забыть.</p>
</div>'''

sec_qa = section(
    "client-questions", "Часть 5 · Client Questions: отвечаем вслух",
    "16 вопросов клиента по трём частям мануала (30 мин)",
    QA_INTRO
    + '<h3 style="margin-top:24px;">Этапы проекта</h3>' + accordion(QA_STAGES, single=True, first_open=False)
    + '<h3 style="margin-top:28px;">Работа без доступа к сайту</h3>' + accordion(QA_ACCESS, single=True, first_open=False)
    + '<h3 style="margin-top:28px;">Программатик SEO</h3>' + accordion(QA_PROG, single=True, first_open=False),
)

# ================================================================ PART 6 · what not to say, drill, checklist
avoid_rows = [
  ("не говорить", "bad", q("Your site is in bad shape."), "Звучит как обвинение. Говорите: Here is what is holding growth back."),
  ("не говорить", "bad", q("We'll get you to the top in two weeks."),
   "Обещание, которое нельзя дать. Говорите: We expect the first results within two to six weeks, and we'll measure them in Search Console."),
  ("не говорить", "bad", q("A high DR platform will definitely rank."),
   "DR не гарантирует результат. Говорите: We first check that this format ranks on the platform in your niche."),
  ("не говорить", "bad", q("No volume in Ahrefs means no demand."),
   "Инструмент может не видеть длинный хвост. Говорите: Let's verify it by hand."),
  ("не говорить", "bad", q("Programmatic SEO is just many pages from one template."),
   "Это ловушка с дублями. Говорите: Every page needs a unique block of real data."),
]
sec_avoid = section(
    "avoid", "Часть 6 · Чего не говорить клиенту",
    "5 формулировок, которые подводят",
    compare_card([(t, c, en, e(ru_)) for t, c, en, ru_ in avoid_rows]),
)

checklist = [
    "Первое предложение отвечает на вопрос, без длинного вступления.",
    "Названа конкретная проверка или инструмент (Search Console, Ahrefs, ручная проверка выдачи).",
    "Срок назван честно: отдельно запуск и отдельно результат.",
    "Нет обещаний, которые нельзя дать; риск назван прямо.",
    "Есть следующий шаг с датой («I'll send the list by Friday»).",
]
check_html = "".join(f"<li>{e(c)}</li>" for c in checklist)
sec_check = section(
    "checklist", "Часть 7 · Домашнее задание",
    "расскажите вслух один этап за 60 секунд, затем ответьте на два случайных вопроса клиента",
    f'''<div class="info-card">
  <div class="info-head"><h3>Проверка после ответа<small>5 пунктов</small></h3></div>
  <p class="idea">Выберите один из четырёх этапов проекта и перескажите вслух за 60 секунд: цель этапа, 3 проверки, срок. Затем выберите два вопроса из части 5 и ответьте без подсказок.</p>
  <ol class="idea" style="padding-left:22px; line-height:1.7;">{check_html}</ol>
</div>''',
)

LESSON_CSS = """<style>
/* lesson 18: readable English text */
.en{font-family:var(--serif-body) !important; font-style:normal !important; font-weight:600 !important; font-size:16px !important; line-height:1.6 !important; letter-spacing:0 !important;}
.ru, .ru-sub{font-size:14.5px; line-height:1.6;}
td{line-height:1.55;}
h3{margin-bottom:10px;}
</style>"""

body = LESSON_CSS + "\n" + "\n".join([sec_terms, sec_reading, sec_syn, sec_stages, sec_noaccess, sec_prog, sec_qa, sec_avoid, sec_check])

html = page(
    title="Урок 18 — Точки роста на нерастущих проектах",
    desc="Мануал на английском: точки роста по этапам проекта, работа без доступа к сайту клиента (паразитное SEO, сателлиты, внешние публикации) и программатик SEO. Словарь и 16 вопросов клиента для тренировки вслух.",
    brand="Global English · Урок 18",
    eyebrow="Урок 18 из курса «Global English для SEO»",
    h1="Точки роста на нерастущих проектах",
    lede="Проходим наш мануал по-английски и тренируемся отвечать на вопросы клиента по теме: что проверять на каждом этапе жизни сайта, что делать, когда нет доступа к сайту клиента, и когда подходит программатик SEO. Урок устный: читаем, пересказываем и отвечаем вслух.",
    navlinks=[("#terms", "Термины"), ("#reading", "Как читать"), ("#synonyms", "Как сказать иначе"), ("#stages", "Этапы"), ("#no-access", "Без доступа"), ("#programmatic", "Программатик"),
              ("#client-questions", "Вопросы клиента"), ("#checklist", "Задание")],
    body=body,
    prev_href="/lessons/17/", prev_label="← Урок 17: Разбор отчёта",
    next_href="/lessons/19/", next_label="Урок 19: Смысловые различия →",
)
out = os.path.join(REPO, "lessons", "18", "index.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print("wrote lessons/18/index.html", len(html), "bytes")
