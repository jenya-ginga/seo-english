# -*- coding: utf-8 -*-
"""Lesson 20 — English through prefixes (16 prefixes x 10 words) plus the SEO words built with them.

Source: the team file "Английский через приставки". The word lists and translations are kept (see lesson20_data.py
for the three small corrections: duplicate "Interact", "Anti-inflammatory/Anti-corruption", "Pre-existing").
Added: how to read each prefix, notes, words that only look like prefixed ones, SEO terms with definitions (they go
into the glossary via the "Term" table), reading of hard words, a build-the-word drill and client questions.
"""
import os
from build import page, section, accordion
from lesson20_data import PREFIXES

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def e(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace("'", "&rsquo;")


def q(s):
    return "&ldquo;" + e(s) + "&rdquo;"


def table(headers, rows_html):
    th = "".join(f"<th>{h}</th>" for h in headers)
    return f'<div class="table-scroll"><table><thead><tr>{th}</tr></thead><tbody>{rows_html}</tbody></table></div>'


def pairs_list(pairs):
    items = "".join(f'<li><span class="en">{e(en)}</span><span class="ru">— {e(ru)}</span></li>' for en, ru in pairs)
    return f'<ul class="phrase-list">{items}</ul>'


def seocell(pairs):
    """SEO example column: English sentence and its Russian translation under it"""
    return "".join(
        f'<span class="en" style="display:block; font-size:15px !important;">{e(en)}</span>'
        f'<span class="ru-sub" style="display:block; font-size:12.5px; margin-bottom:8px;">{e(ru)}</span>'
        for en, ru in pairs)


def hl(word, prefix):
    """word with its prefix highlighted"""
    pre = prefix.rstrip("-")
    n = len(pre)
    raw = word
    # the word may contain a hyphen right after the prefix (Co-founder, Pre-existing)
    return f'<b style="color:var(--accent-ink);">{e(raw[:n])}</b>{e(raw[n:])}'


# ================================================================ SEO words built with the prefixes
# prefix -> [(word, short Russian gloss)]
SEO_BY_PREFIX = {
  "re-": [("redirect", "перенаправление"), ("reindex", "переиндексировать"), ("recrawl", "переобход")],
  "un-": [("unlinked mention", "упоминание без ссылки"), ("unnatural links", "неестественные ссылки")],
  "dis-": [("disavow", "отклонить ссылки"), ("disallow", "запрет обхода в robots.txt")],
  "over-": [("over-optimization", "чрезмерная оптимизация")],
  "under-": [("underperform", "показывать результат ниже ожидаемого")],
  "pre-": [("prerender", "предварительный рендеринг"), ("preload", "предзагрузка")],
  "mis-": [("misconfiguration", "неверная настройка")],
  "out-": [("outrank", "ранжироваться выше"), ("outreach", "работа с площадками для получения ссылок")],
  "de-": [("deindex", "убрать из индекса"), ("deduplicate", "убрать дубли")],
  "inter-": [("interlinking", "внутренняя перелинковка"), ("interstitial", "межстраничный экран")],
  "co-": [("co-citation", "совместное цитирование"), ("co-occurrence", "совместная встречаемость")],
  "sub-": [("subdomain", "поддомен"), ("subfolder", "подпапка"), ("subcategory", "подкатегория")],
  "super-": [],
  "anti-": [("anti-spam", "защита от спама")],
  "non-": [("non-branded queries", "небрендовые запросы"), ("non-indexable page", "страница, которую нельзя индексировать")],
  "trans-": [("transactional intent", "коммерческое намерение: купить или оформить"), ("transcript", "текстовая расшифровка")],
}

# ================================================================ Part 1 · cheat sheet
SHEET_SEO = {'re-': ('We set a redirect from the old URL to the new one.', 'Мы настроили редирект со старого адреса на новый.'), 'un-': ('We found several unlinked mentions of the brand.', 'Мы нашли несколько упоминаний бренда без ссылки.'), 'dis-': ('We disavow only links that we cannot remove.', 'Мы отклоняем только те ссылки, которые не можем удалить.'), 'over-': ('Over-optimization of anchors can look manipulative.', 'Чрезмерная оптимизация анкоров может выглядеть манипулятивно.'), 'under-': ("These pages underperform compared with competitors' pages.", 'Эти страницы показывают результат хуже, чем страницы конкурентов.'), 'pre-': ('We preload the main font to speed up rendering.', 'Мы заранее загружаем основной шрифт, чтобы ускорить отрисовку.'), 'mis-': ('A misconfiguration in robots.txt can block the whole site.', 'Неверная настройка robots.txt может закрыть весь сайт.'), 'out-': ("Our page outranks the competitor's page for this query.", 'Наша страница ранжируется выше страницы конкурента по этому запросу.'), 'de-': ('Google deindexed the duplicate pages.', 'Google убрал дубли страниц из индекса.'), 'inter-': ('Interlinking helps bots find new pages.', 'Внутренняя перелинковка помогает ботам находить новые страницы.'), 'co-': ('Co-citation can show that two brands are related.', 'Совместное цитирование может показать, что два бренда связаны.'), 'sub-': ('The blog lives on a subdomain.', 'Блог находится на поддомене.'), 'super-': ('Avoid promises like “supercharge your rankings” in client documents.', 'Не используйте в документах для клиента обещания вроде «supercharge your rankings».'), 'anti-': ('We added anti-spam protection to the comment form.', 'Мы добавили защиту от спама в форму комментариев.'), 'non-': ('Growth in non-branded queries shows that new users find the site.', 'Рост небрендовых запросов показывает, что сайт находят новые пользователи.'), 'trans-': ('This query has transactional intent, so a product page fits.', 'У этого запроса коммерческое намерение, поэтому подходит страница товара.')}
sheet_rows = ""
for i, (pre, mean, read, note, words) in enumerate(PREFIXES, 1):
    ex1, ex2 = words[0], words[1]
    sheet_rows += (
        f'<tr><td class="strong-cell">{i}. {e(pre)}</td><td>{e(read)}</td><td>{e(mean)}</td>'
        f'<td style="font-size:14.5px; line-height:1.5;"><span class="en" style="font-size:15px !important;">{hl(ex1[0], pre)}</span> — {e(ex1[1])}<br>'
        f'<span class="en" style="font-size:15px !important;">{hl(ex2[0], pre)}</span> — {e(ex2[1])}</td>'
        f'<td>{seocell([SHEET_SEO[pre]])}</td></tr>')
sec_sheet = section(
    "sheet", "Часть 1 · Шпаргалка: 16 приставок",
    "как читается приставка, что она значит и два примера (7 мин)",
    table(["Приставка", "Читаем", "Значение", "Примеры слов", "Пример из SEO"], sheet_rows)
    + '<p class="note">Приставка меняет смысл слова, а корень остаётся тем же: write → rewrite. Если знаете приставку, то угадаете десятки слов, которых не учили. '
      'Приставка в таблице выделена цветом.</p>',
)

# ================================================================ Part 1b · reading hard words
HARD = [('unusual', 'ан-ЪЮ-жуал', 'Ударение на «ю»; «s» читается как «ж».', 'We noticed unusual traffic from one country.', 'Мы заметили необычный трафик из одной страны.'), ('uncomfortable', 'ан-КАМ-фтэ-бл', 'Читаем четыре слога: «камф-тэ-бл», среднюю часть сжимаем.', 'The pop-up makes the page uncomfortable to read on mobile.', 'Из-за всплывающего окна страницу неудобно читать на телефоне.'), ('disqualify', 'дис-КВОЛ-и-фай', '«qu» = «кв»; конец «-фай».', 'We disqualified these keywords because their intent does not match the page.', 'Мы исключили эти ключи, потому что их интент не подходит странице.'), ('overestimate', 'оу-вер-ЭС-ти-мэйт', 'Глагол оканчивается на «-мэйт», существительное на «-мит».', "Don't overestimate the effect of a single link.", 'Не переоценивайте эффект одной ссылки.'), ('underestimate', 'ан-дер-ЭС-ти-мэйт', 'Ударение то же, что в overestimate.', 'Clients often underestimate how long indexing takes.', 'Клиенты часто недооценивают, сколько времени занимает индексация.'), ('underrepresented', 'ан-дер-реп-ри-ЗЭН-тид', 'Ударение на «зэн».', 'This topic is underrepresented on the site.', 'Эта тема слабо представлена на сайте.'), ('precaution', 'при-КО-шн', '«tion» = «шн».', 'As a precaution, we back up the site before the migration.', 'На всякий случай мы делаем резервную копию сайта перед переездом.'), ('pre-existing', 'при-иг-ЗИС-тинг', '«x» читается как «гз».', 'We found a pre-existing issue in the sitemap.', 'Мы нашли уже существовавшую проблему в карте сайта.'), ('prerender', 'при-РЭН-дер', 'Ударение на второй слог; конец «-дер».', 'We prerender the pages for crawlers.', 'Мы заранее формируем страницы для краулеров.'), ('misinterpret', 'мис-ин-ТЁР-прит', 'Ударение на «тёр».', 'Clients can misinterpret a drop in impressions.', 'Клиенты могут неверно истолковать падение показов.'), ('mispronounce', 'мис-прэ-НАУНС', 'Не «про-нонс»: «наунс», как в «now».', 'Many people mispronounce the word “canonical”.', 'Многие неправильно произносят слово canonical.'), ('outweigh', 'аут-УЭЙ', '«gh» не читается: weigh = «уэй».', 'The benefits of the migration outweigh the risks.', 'Преимущества переезда перевешивают риски.'), ('outnumber', 'аут-НАМ-бер', '«-er» в конце мягкое: «бер».', 'If informational pages outnumber commercial ones, we check the site structure.', 'Если информационных страниц больше, чем коммерческих, мы проверяем структуру сайта.'), ('decentralize', 'ди-СЕН-трэ-лайз', 'Ударение на «сен»; конец «-лайз».', 'Decentralized content teams can create duplicate pages.', 'Децентрализованные команды контента могут создавать дубли страниц.'), ('detoxify', 'ди-ТОК-си-фай', 'Ударение на «ток».', 'We detoxify the backlink profile by removing harmful links.', 'Мы очищаем ссылочный профиль от вредных ссылок.'), ('deduplicate', 'ди-ДУ-пли-кэйт', 'Ударение на «ду» (в британском варианте «дью»); конец «-кэйт».', 'We deduplicated the product descriptions.', 'Мы убрали дубли в описаниях товаров.'), ('interdependent', 'ин-тер-ди-ПЭН-дэнт', 'Ударение на «пэн».', 'Pages in one cluster are interdependent: each links to the others.', 'Страницы одного кластера взаимозависимы: каждая ссылается на остальные.'), ('subfolder', 'саб-ФОУЛ-дер', 'Ударение на «фоул»; «o» = «оу».', 'We keep the blog in a subfolder of the main site.', 'Мы держим блог в подпапке основного сайта.'), ('subcategory', 'саб-КЭТ-э-гор-и', 'Ударение на «кэт»; конец «-гор-и».', 'Each subcategory needs its own text and title.', 'Каждой подкатегории нужны свой текст и заголовок.'), ('interlinking', 'ин-тер-ЛИН-кинг', 'Ударение на «лин».', 'Interlinking helps bots find new pages.', 'Внутренняя перелинковка помогает ботам находить новые страницы.'), ('non-indexable', 'нон-ИН-дэк-сэ-бл', 'Ударение на «ин»; «x» = «кс».', 'The crawl found several non-indexable pages in the sitemap.', 'Обход нашёл в карте сайта несколько страниц, которые нельзя индексировать.'), ('non-branded', 'нон-БРЭН-дид', 'Ударение на «брэн»; конец «-дид».', 'Growth in non-branded queries shows that new users find the site.', 'Рост небрендовых запросов показывает, что сайт находят новые пользователи.'), ('nonrefundable', 'нон-ри-ФАН-дэ-бл', 'Ударение на «фан».', 'Domain registration is usually nonrefundable.', 'Регистрация домена обычно не возвращается.'), ('transactional', 'тран-ЗЭК-шэн-л', 'Ударение на «зэк»; «tion» = «шн».', 'This query has transactional intent.', 'У этого запроса коммерческое намерение.'), ('transcribe', 'тран-СКРАЙБ', 'Ударение на второй слог.', 'We transcribe the video so that the text can be indexed.', 'Мы расшифровываем видео, чтобы текст можно было проиндексировать.'), ('coexist', 'коу-иг-ЗИСТ', '«x» читается как «гз».', 'Two versions of the page coexist: with and without a slash.', 'Две версии страницы сосуществуют: со слешем и без него.'), ('collaborate', 'кэ-ЛЭБ-э-рэйт', 'Ударение на «лэб»; безударное «о» превращается в «э».', 'We collaborate with the developer on the fix.', 'Мы работаем с разработчиком над исправлением.')
]
hard_rows = "".join(
    f'<tr><td class="strong-cell">{e(w)}</td><td>{e(p)}</td><td style="font-size:14px; line-height:1.5;">{e(t)}</td>'
    f'<td>{seocell([(se, sr)])}</td></tr>'
    for w, p, t, se, sr in HARD)
sec_read = section(
    "reading", "Часть 1б · Как читать трудные слова",
    f"{len(HARD)} слов, в которых легко ошибиться: ударный слог написан большими буквами (10 мин)",
    table(["Word", "Как читать", "На что смотреть", "Пример из SEO"], hard_rows)
    + '<p class="note">Запись русскими буквами приблизительная: она помогает поймать ударение и звуки, но не заменяет прослушивание. '
      'Приставки читаются так: re- «ри», un- «ан», dis- «дис», over- «оувер», under- «андер», pre- «при», mis- «мис», out- «аут», de- «ди», '
      'inter- «интер», co- «коу», sub- «саб», super- «супер», anti- «энти» (или «энтай»), non- «нон», trans- «транс».</p>',
)

# ================================================================ Part 2 · 16 prefix cards
def prefix_item(i, p):
    pre, mean, read, note, words = p
    rows = "".join(f'<tr><td><span class="en">{hl(w, pre)}</span></td><td>{e(ru)}</td></tr>'
                   for w, ru in words)
    body = (f'<p class="idea"><strong>{e(pre)}</strong> = {e(mean)}. Читаем: «{e(read)}».</p>'
            + table(["Слово", "Перевод"], rows)
            + f'<p class="note" style="margin-top:14px;">{e(note)}</p>')
    seo = SEO_BY_PREFIX[pre]
    if seo:
        body += '<h4 style="margin:18px 0 6px;">В SEO</h4>' + pairs_list([(w, ru) for w, ru in seo])
    else:
        body += '<p class="idea" style="margin-top:14px;"><strong>В SEO:</strong> устойчивых терминов с этой приставкой мало.</p>'
    ex_w = words[0][0]
    body += (f'<div class="example-block" style="margin-top:14px;"><span class="tag-role">скажите вслух</span><br>'
             f'<span class="en">{e(ex_w)}, {e(words[1][0])}, {e(words[2][0])}</span>'
             f'<span class="ru">— прочитайте три слова подряд, потом переведите их.</span></div>')
    return dict(title=f"{i}. {pre}", sub=mean, body=body)


sec_prefixes = section(
    "prefixes", "Часть 2 · 16 приставок по 10 слов",
    "читаем слово, потом закрываем перевод и проверяем себя (40 мин)",
    '<p class="idea">В карточке: значение приставки, как её читать, 10 слов с переводом, слова из SEO и фраза для чтения вслух. '
    'Приставка в каждом слове выделена цветом.</p>'
    + accordion([prefix_item(i + 1, p) for i, p in enumerate(PREFIXES)], single=True, first_open=True),
)

# ================================================================ Part 3 · not a prefix
TRAPS = [
  ("understand", "понимать", "это не «стоять под»: слово давно живёт само по себе"),
  ("uncle", "дядя", "un- здесь нет"),
  ("unit", "единица", "un- здесь нет"),
  ("reason", "причина", "re- здесь нет"),
  ("pretty", "симпатичный; довольно", "pre- здесь нет"),
  ("overview", "обзор", "over- не «слишком», а «сверху»"),
  ("oversee", "контролировать", "over- не «слишком», а «сверху»"),
]
trap_rows = "".join(f'<tr><td class="strong-cell">{e(w)}</td><td>{e(ru)}</td><td style="font-size:14px;">{e(t)}</td></tr>' for w, ru, t in TRAPS)
sec_traps = section(
    "traps", "Часть 3 · Когда это не приставка",
    "слова, которые только выглядят составными (5 мин)",
    table(["Word", "Перевод", "Что важно"], trap_rows)
    + '<p class="note">Если разбор по приставке даёт странный смысл, проверьте слово в словаре. Приставка помогает угадывать, но не заменяет проверку.</p>',
)

# ================================================================ Part 4 · SEO terms (4-column «Term» table, goes into the glossary)
TERMS = [
  ("Redirect", "ридайрэкт", "A rule that sends users and bots from one URL to another.", "Правило, которое перенаправляет пользователей и ботов с одного URL на другой.", "We set a redirect from the old URL to the new one.", True),
  ("Reindex", "рииндэкс", "To ask a search engine to add a page to its index again after changes.", "Попросить поисковую систему заново добавить страницу в индекс после изменений.", "We asked Google to reindex the updated page.", True),
  ("Recrawl", "рикрол", "When a search engine visits a page again to check what has changed.", "Повторный обход страницы поисковым роботом, чтобы увидеть изменения.", "The page was recrawled a few days after the update.", False),
  ("Resubmit", "рисабмит", "To send a sitemap or a request to a search engine once more.", "Отправить карту сайта или запрос в поисковую систему ещё раз.", "We resubmitted the sitemap in Search Console.", False),
  ("Unlinked mention", "анлинкт мэншн", "A mention of a brand or a site without a link to it.", "Упоминание бренда или сайта без ссылки на него.", "We found several unlinked mentions and asked the editors to add links.", False),
  ("Unnatural links", "аннэчрэл линкс", "Links that look manipulative, which Google can treat as spam.", "Ссылки, которые выглядят манипулятивными: Google может считать их спамом.", "We checked the profile for unnatural links.", True),
  ("Disavow", "дисэвау", "To ask Google to ignore specific backlinks when it assesses a site.", "Попросить Google не учитывать определённые обратные ссылки при оценке сайта.", "We disavow only links that we cannot remove.", True),
  ("Disallow", "дисэлау", "A robots.txt rule that blocks crawlers from a path.", "Правило в robots.txt, которое закрывает путь от обхода.", "The disallow rule blocks the internal search pages.", False),
  ("Over-optimization", "оувер-оптимизэйшн", "Using keywords or tactics so heavily that a page looks unnatural.", "Чрезмерная оптимизация: ключи или приёмы используются так густо, что страница выглядит неестественно.", "Over-optimization of anchors can look manipulative.", False),
  ("Underperform", "андерперформ", "To get less traffic or fewer results than expected.", "Показывать результат ниже ожидаемого: меньше трафика или конверсий.", "These pages underperform compared with competitors' pages.", True),
  ("Prerender", "при-рэндер", "To generate the HTML of a page in advance so that bots can read it.", "Заранее сформировать HTML страницы, чтобы боты могли его прочитать.", "We prerender the pages for crawlers.", False),
  ("Preload", "при-лоуд", "A hint that tells the browser to load an important resource early.", "Подсказка браузеру загрузить важный ресурс заранее.", "We preload the main font to speed up rendering.", False),
  ("Misconfiguration", "мис-конфигьюрэйшн", "A wrong setting that causes a technical problem.", "Неверная настройка, из-за которой возникает техническая проблема.", "A misconfiguration in robots.txt can block the whole site.", False),
  ("Outrank", "аутрэнк", "To rank higher than another page or site for a query.", "Ранжироваться выше другой страницы или сайта по запросу.", "Our page outranks the competitor's page for this query.", True),
  ("Outreach", "аутрич", "Contacting site owners to earn links or mentions.", "Работа с владельцами площадок, чтобы получить ссылки или упоминания.", "Outreach works better when we offer something useful.", False),
  ("Deindex", "ди-индэкс", "To remove a page from a search engine's index.", "Убрать страницу из индекса поисковой системы.", "Google deindexed the duplicate pages.", False),
  ("Deduplicate", "ди-дьюпликэйт", "To remove or merge repeated content.", "Убрать или объединить повторяющийся контент.", "We deduplicated the product descriptions.", False),
  ("Interlinking", "интер-линкинг", "Linking the pages of one site to each other.", "Связывание страниц одного сайта ссылками (перелинковка).", "Interlinking helps bots find new pages.", True),
  ("Interstitial", "интер-стишэл", "A screen or pop-up shown before the content the user wants.", "Экран или всплывающее окно, которое появляется перед нужным пользователю содержимым.", "Intrusive interstitials can spoil the experience on mobile.", False),
  ("Co-citation", "коу-сайтэйшн", "When a third source mentions two sites or brands together.", "Ситуация, когда третий источник упоминает два сайта или бренда вместе.", "Co-citation can show that two brands are related.", False),
  ("Co-occurrence", "коу-оккёренс", "When two terms often appear close together in texts.", "Ситуация, когда два термина часто встречаются рядом в текстах.", "Co-occurrence helps us choose related terms for the article.", False),
  ("Subdomain", "сабдомэйн", "A part of a domain with its own prefix, such as blog.example.com.", "Часть домена со своим префиксом, например blog.example.com.", "The blog lives on a subdomain.", True),
  ("Subfolder", "сабфоулдер", "A section inside a site's path, such as /blog/.", "Раздел внутри пути сайта, например /blog/.", "We keep the blog in a subfolder of the main site.", True),
  ("Subcategory", "сабкэтэгори", "A smaller group inside a category.", "Более узкая группа внутри категории.", "Each subcategory needs its own text and title.", False),
  ("Anti-spam", "энти-спэм", "Measures that protect a site from spam, such as comment filters.", "Меры защиты от спама, например фильтры комментариев.", "We added anti-spam protection to the comment form.", False),
  ("Non-branded queries", "нон-брэндид квириз", "Search queries that do not include the brand name.", "Поисковые запросы, в которых нет названия бренда.", "Growth in non-branded queries shows that new users find the site.", True),
  ("Non-indexable page", "нон-индэксэбл пэйдж", "A page that search engines cannot or should not index, for example because of noindex.", "Страница, которую поисковые системы не могут или не должны индексировать, например из-за noindex.", "The crawl found several non-indexable pages in the sitemap.", False),
  ("Transactional intent", "транзэкшэнл интэнт", "A user's goal to buy something or complete an action.", "Намерение пользователя купить или выполнить действие.", "This query has transactional intent, so a product page fits.", True),
  ("Transcript", "транскрипт", "A written text of what is said in audio or video.", "Текст того, что сказано в аудио или видео.", "We add a transcript under each video.", False),
]


def defcell(en, ru):
    return (f'<span style="display:block; font-family:var(--serif-body); font-style:normal; font-weight:600; font-size:15.5px; line-height:1.55; color:var(--ink);">{e(en)}</span>'
            f'<span class="ru-sub" style="font-size:12.5px; margin-top:6px;">{e(ru)}</span>')


rows_html = ""
for term, pron, en_def, ru_def, ex, priority in TERMS:
    star = "★ " if priority else ""
    cls = ' class="strong-cell"' if priority else ""
    rows_html += (f'<tr><td{cls}>{star}{e(term)}</td><td>{e(pron)}</td><td>{defcell(en_def, ru_def)}</td>'
                  f'<td style="font-family:var(--serif-body); font-style:normal; font-size:15px; line-height:1.55; color:var(--ink-soft);">{q(ex)}</td></tr>')
terms_table = ('<div class="table-scroll"><table><thead><tr>'
               '<th>Term</th><th>Произношение</th><th>Definition (EN) / Перевод (RU)</th><th>Example</th>'
               f'</tr></thead><tbody>{rows_html}</tbody></table></div>')
sec_terms = section(
    "terms", "Часть 4 · SEO-термины с приставками",
    f"словарь: {len(TERMS)} терминов, приоритетные под ★ (15 мин)",
    terms_table + '<p class="note">★ = самые частые в разговоре с клиентом. Приставка подсказывает смысл: redirect, reindex, recrawl — всё «заново».</p>',
)

# ================================================================ Part 5 · build the word
DRILL = [
  ("write + «переписать»", "rewrite", "re-"),
  ("lock + «разблокировать»", "unlock", "un-"),
  ("agree + «не соглашаться»", "disagree", "dis-"),
  ("estimate + «переоценивать»", "overestimate", "over-"),
  ("estimate + «недооценивать»", "underestimate", "under-"),
  ("view + «предварительный просмотр»", "preview", "pre-"),
  ("understand + «неправильно понять»", "misunderstand", "mis-"),
  ("perform + «превзойти по результатам»", "outperform", "out-"),
  ("code + «расшифровать»", "decode", "de-"),
  ("link + «связывать между собой»", "interlink", "inter-"),
  ("author + «быть соавтором»", "coauthor", "co-"),
  ("category + «подкатегория»", "subcategory", "sub-"),
  ("virus + «антивирус»", "antivirus", "anti-"),
  ("profit + «некоммерческий»", "nonprofit", "non-"),
  ("form + «преобразовать»", "transform", "trans-"),
  ("direct + «перенаправление» (SEO)", "redirect", "re-"),
  ("index + «убрать из индекса» (SEO)", "deindex", "de-"),
  ("branded queries + «небрендовые запросы» (SEO)", "non-branded queries", "non-"),
  ("domain + «поддомен» (SEO)", "subdomain", "sub-"),
  ("rank + «ранжироваться выше» (SEO)", "outrank", "out-"),
]
drill_items = "".join(
    f'<li style="display:block;"><span class="en">{e(t)}</span>'
    f'<details class="ans" style="display:block; margin-top:6px;"><summary>ответ</summary>'
    f'<div class="en" style="margin-top:6px;">{e(a)}</div><div class="ru" style="margin-top:4px;">— приставка {e(p)}</div></details></li>'
    for t, a, p in DRILL)
sec_drill = section(
    "drill", "Часть 5 · Соберите слово",
    f"{len(DRILL)} заданий: назовите слово с приставкой вслух, потом откройте ответ (10 мин)",
    f'<ul class="phrase-list">{drill_items}</ul>',
)

# ================================================================ Part 6 · client questions
QA = [
  ("Why is this page not in Google?", "Почему этой страницы нет в Google?",
   "It is a non-indexable page because of a noindex tag. We will remove the tag and ask Google to reindex it.",
   "Страница не индексируется из-за тега noindex. Мы уберём тег и попросим Google проиндексировать её заново."),
  ("Why did traffic drop after the migration?", "Почему после переезда упал трафик?",
   "We suspect a misconfiguration in the redirects. We are checking them now and will ask Google to recrawl the site after the fix.",
   "Мы подозреваем неверную настройку редиректов. Сейчас проверяем их и после исправления попросим Google заново обойти сайт."),
  ("Should we disavow these links?", "Нам нужно отклонить эти ссылки?",
   "Not yet. We will review them first. We disavow only links that look unnatural and that we cannot remove.",
   "Пока нет. Сначала мы их проверим. Отклоняем только те ссылки, которые выглядят неестественно и которые мы не можем удалить."),
  ("Why are these pages underperforming?", "Почему эти страницы показывают слабый результат?",
   "They target a transactional query, but they have little content, so competitors outrank them.",
   "Они нацелены на коммерческий запрос, но на них мало контента, поэтому конкуренты ранжируются выше."),
  ("Should the blog be on a subdomain or in a subfolder?", "Блог лучше сделать на поддомене или в подпапке?",
   "Both can work. We usually recommend a subfolder, because it is simpler to manage and keeps everything under one domain.",
   "Работают оба варианта. Мы обычно рекомендуем подпапку: её проще вести, и всё остаётся под одним доменом."),
  ("What is outreach?", "Что такое аутрич?",
   "Outreach means contacting site owners to earn links or mentions, for example by offering them something useful.",
   "Аутрич — это работа с владельцами сайтов, чтобы получить ссылки или упоминания, например, предложив им что-то полезное."),
  ("Why do you want to deduplicate these pages?", "Зачем вы хотите убрать дубли этих страниц?",
   "Several pages target the same query and compete with each other. We will merge the content and redirect the extra URLs.",
   "Несколько страниц нацелены на один запрос и конкурируют друг с другом. Мы объединим контент и перенаправим лишние адреса."),
]
qa_items = "".join(
    f'<li style="display:block;"><span class="tag-role">клиент спрашивает</span><br>'
    f'<span class="en">{q(qe)}</span><span class="ru">— {e(qr)}</span>'
    f'<details class="ans" style="display:block; margin-top:8px;"><summary>пример ответа</summary>'
    f'<div class="en" style="margin-top:6px;">{q(ae)}</div><div class="ru" style="margin-top:4px;">— {e(ar)}</div></details></li>'
    for qe, qr, ae, ar in QA)
sec_qa = section(
    "client-questions", "Часть 6 · Ответьте клиенту",
    f"{len(QA)} вопросов клиента: отвечайте вслух, используя слова с приставками (15 мин)",
    f'<ul class="phrase-list">{qa_items}</ul>'
    '<p class="note">Примеры ответов обобщённые: на реальном звонке подставьте факты своего проекта. Сначала ответьте сами, потом сверьтесь с образцом.</p>',
)

# ================================================================ homework
CHECK = [
  "Знаю, как читается каждая из 16 приставок, и могу назвать её значение.",
  "Читаю вслух 10 трудных слов из части 1б без подсказки.",
  f"Собираю слова в части 5: правильно называю 15 из {len(DRILL)}.",
  "Объясняю клиенту, что значат redirect, reindex, disavow, outrank и non-indexable page.",
  f"Отвечаю на {len(QA)} вопросов клиента из части 6 без подсказок.",
]
check_html = "".join(f"<li>{e(c)}</li>" for c in CHECK)
sec_check = section(
    "checklist", "Задание и чек-лист",
    "что сделать после урока",
    f'''<div class="info-card">
  <p class="idea">Выберите пять приставок. Для каждой найдите в своём проекте или в рабочих документах по одному слову с этой приставкой и составьте с ним предложение по-английски. Скажите предложения вслух и запишите на телефон. Затем ответьте на три вопроса клиента из части 6 без подсказок.</p>
  <ol class="idea" style="padding-left:22px; line-height:1.7;">{check_html}</ol>
</div>''',
)

LESSON_CSS = """<style>
/* lesson 20: readable English text */
.en{font-family:var(--serif-body) !important; font-style:normal !important; font-weight:600 !important; font-size:16px !important; line-height:1.6 !important; letter-spacing:0 !important;}
.ru, .ru-sub{font-size:14.5px; line-height:1.6;}
td{line-height:1.55;}
h3{margin-bottom:10px;}
h4{font-size:14px; letter-spacing:.02em;}
#prefixes table, #traps table{min-width:0;}
#prefixes td, #prefixes th, #traps td, #traps th{padding-left:10px; padding-right:10px;}
</style>"""

body = LESSON_CSS + "\n" + "\n".join([sec_sheet, sec_read, sec_prefixes, sec_traps, sec_terms, sec_drill, sec_qa, sec_check])

html = page(
    title="Урок 20 — Английский через приставки",
    desc="16 приставок английского (re-, un-, dis-, over-, under-, pre-, mis-, out-, de-, inter-, co-, sub-, super-, anti-, non-, trans-): 160 слов, чтение вслух, SEO-термины с приставками и ответы клиенту.",
    brand="Global English · Урок 20",
    eyebrow="Урок 20 из курса «Global English для SEO»",
    h1="Английский через приставки",
    lede="Приставка меняет смысл слова, а корень остаётся тем же. Разбираем 16 приставок по 10 слов, учимся читать трудные слова, смотрим SEO-термины с приставками (redirect, reindex, disavow, outrank) и отвечаем на вопросы клиента вслух.",
    navlinks=[("#sheet", "Шпаргалка"), ("#reading", "Как читать"), ("#prefixes", "16 приставок"), ("#traps", "Не приставка"),
              ("#terms", "SEO-термины"), ("#drill", "Соберите слово"), ("#client-questions", "Вопросы клиента"), ("#checklist", "Задание")],
    body=body,
    prev_href="/lessons/19/", prev_label="← Урок 19: Смысловые различия",
    next_href="/", next_label="Все уроки →",
)
out = os.path.join(REPO, "lessons", "20", "index.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print("wrote lessons/20/index.html", len(html), "bytes")
