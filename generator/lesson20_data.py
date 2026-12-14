# -*- coding: utf-8 -*-
"""Data for lesson 20 (prefixes). Source: the team file "Английский через приставки" (16 prefixes x 10 words).
Corrections against the source (disclosed to the user):
  - INTER-: "Interact" was listed twice (#2 and #8) -> the second one is replaced with "Interlink" (an SEO word).
  - ANTI-: "Antiinflammatory" -> "Anti-inflammatory", "Anticorruption" -> "Anti-corruption" (standard spelling).
  - PRE-: "Preexisting" -> "Pre-existing" (standard spelling).
"""
# (prefix, meaning_ru, reading, note, [(word, translation)] * 10)
PREFIXES = [
 ("re-", "снова / заново / пере-", "ри", "Приставку re- можно добавить почти к любому глаголу: recheck, retest, reopen.",
  [("Redo","Переделать"),("Rewrite","Переписать"),("Reread","Перечитать"),("Rebuild","Перестроить"),("Repaint","Перекрасить"),
   ("Reconsider","Пересмотреть решение"),("Reconnect","Подключить заново"),("Reopen","Открыть повторно"),("Reuse","Использовать повторно"),("Recheck","Перепроверить")]),
 ("un-", "не- / раз- / отмена действия", "ан", "С прилагательными un- даёт «не-» (unhappy), с глаголами отменяет действие (unlock, undo).",
  [("Unhappy","Несчастный"),("Unfair","Несправедливый"),("Unusual","Необычный"),("Unable","Неспособный"),("Uncomfortable","Неудобный"),
   ("Unlock","Разблокировать"),("Untie","Развязать"),("Unwrap","Развернуть упаковку"),("Unpack","Распаковать"),("Undo","Отменить / расстегнуть")]),
 ("dis-", "не- / противоположность / разъединение", "дис", "Приставку выбирает само слово, правила нет: dislike, disagree, но unhappy, unfair. Такие слова запоминаем целиком.",
  [("Disagree","Не соглашаться"),("Dislike","Не любить"),("Disappear","Исчезнуть"),("Disconnect","Отключить"),("Disapprove","Не одобрять"),
   ("Disobey","Не подчиняться"),("Disrespect","Проявлять неуважение"),("Disorganize","Дезорганизовать"),("Disqualify","Дисквалифицировать"),("Disable","Отключить / сделать неспособным")]),
 ("over-", "слишком / чрезмерно / сверх", "оувер", "Не всегда «слишком»: overview = обзор, oversee = контролировать.",
  [("Overthink","Слишком много думать"),("Overeat","Переедать"),("Oversleep","Проспать / слишком долго спать"),("Overwork","Перерабатывать"),("Overestimate","Переоценивать"),
   ("Overreact","Слишком остро реагировать"),("Overload","Перегружать"),("Overcook","Пережарить / переварить"),("Overpay","Переплачивать"),("Overdose","Передозировка")]),
 ("under-", "недо- / недостаточно / под", "андер", "Антоним over-: overestimate и underestimate, overpay и underpay.",
  [("Underestimate","Недооценивать"),("Underpay","Недоплачивать"),("Underdeveloped","Недоразвитый"),("Underperform","Показывать результат ниже ожидаемого"),("Underweight","Недостаточный вес"),
   ("Underfunded","Недостаточно финансируемый"),("Understaffed","С недостаточным количеством сотрудников"),("Underused","Недостаточно используемый"),("Underprepared","Недостаточно подготовленный"),("Underrepresented","Недостаточно представленный")]),
 ("pre-", "пред- / до / заранее", "при", "Антоним: post- (после), например post-launch.",
  [("Preview","Предварительный просмотр"),("Prepay","Оплатить заранее"),("Preorder","Предзаказать"),("Preheat","Предварительно разогреть"),("Preschool","Дошкольный"),
   ("Prehistoric","Доисторический"),("Precaution","Мера предосторожности"),("Pre-existing","Существовавший ранее"),("Preselect","Предварительно выбрать"),("Prearrange","Организовать заранее")]),
 ("mis-", "неправильно / ошибочно", "мис", "Mis- показывает, что действие сделано не так: misunderstand, misuse.",
  [("Misunderstand","Неправильно понять"),("Misbehave","Плохо себя вести"),("Mislead","Ввести в заблуждение"),("Misinterpret","Неправильно истолковать"),("Mispronounce","Неправильно произнести"),
   ("Miscalculate","Ошибиться в расчётах"),("Misjudge","Неправильно оценить"),("Misplace","Положить не туда"),("Misuse","Неправильно использовать"),("Misinform","Дезинформировать")]),
 ("out-", "превзойти / обогнать / за пределами", "аут", "Out- = «лучше или дольше других» (outperform, outlast) или «за пределами» (outlive).",
  [("Outperform","Превзойти по результатам"),("Outgrow","Перерасти"),("Outnumber","Численно превосходить"),("Outlive","Пережить кого-либо"),("Outrun","Обогнать бегом"),
   ("Outshine","Затмить"),("Outlast","Продержаться дольше"),("Outsmart","Перехитрить"),("Outsell","Продавать больше"),("Outweigh","Перевешивать / иметь больший вес")]),
 ("de-", "удаление / отмена / обратное действие", "ди", "De- убирает или обращает действие: code, decode; index, deindex.",
  [("Deactivate","Деактивировать"),("Devalue","Обесценить"),("Defrost","Разморозить"),("Decompose","Разлагаться"),("Decode","Расшифровать"),
   ("Dehydrate","Обезвоживать"),("Detoxify","Обезвреживать токсины"),("Depopulate","Сокращать население"),("Deconstruct","Разбирать конструкцию"),("Decentralize","Децентрализовать")]),
 ("inter-", "между- / взаимо-", "интер", "Inter- = между: international значит «между нациями».",
  [("International","Международный"),("Interact","Взаимодействовать"),("Interconnect","Взаимосвязывать"),("Interpersonal","Межличностный"),("Intercontinental","Межконтинентальный"),
   ("Interchange","Обмен"),("Interdependent","Взаимозависимый"),("Interlink","Связывать между собой"),("Interfere","Вмешиваться"),("Intersection","Пересечение")]),
 ("co-", "со- / вместе / совместно", "коу", "Пишется и слитно, и через дефис: coauthor, co-founder, co-worker. Оба варианта встречаются.",
  [("Cooperate","Сотрудничать"),("Coexist","Сосуществовать"),("Coauthor","Быть соавтором"),("Co-founder","Сооснователь"),("Co-worker","Коллега"),
   ("Co-host","Соведущий"),("Co-produce","Совместно производить"),("Coordinate","Координировать"),("Collaborate","Сотрудничать"),("Co-own","Совместно владеть")]),
 ("sub-", "под- / ниже / часть большего", "саб", "Sub- = «под» или «часть большего»: category, subcategory. В адресах сайта: subfolder, subdomain.",
  [("Subway","Метро"),("Submarine","Подводная лодка"),("Subconscious","Подсознание"),("Substandard","Ниже стандарта"),("Subcategory","Подкатегория"),
   ("Subheading","Подзаголовок"),("Subsection","Подраздел"),("Submerge","Погружать под воду"),("Subordinate","Подчинённый"),("Subtropical","Субтропический")]),
 ("super-", "сверх- / выше / чрезмерно", "супер", "В SEO-терминах встречается редко, зато часто в обычной речи и в рекламных текстах.",
  [("Superstar","Суперзвезда"),("Superhuman","Сверхчеловеческий"),("Supernatural","Сверхъестественный"),("Superpower","Сверхдержава / суперсила"),("Supercharge","Значительно усилить"),
   ("Superfast","Сверхбыстрый"),("Superstrong","Очень сильный"),("Superimpose","Наложить поверх"),("Superstructure","Надстройка"),("Supersize","Увеличить до очень большого размера")]),
 ("anti-", "против- / анти-", "энти (или энтай)", "Часто пишется через дефис: anti-inflammatory, anti-corruption, anti-spam. Anticlockwise — британский вариант; в США говорят counterclockwise.",
  [("Antibacterial","Антибактериальный"),("Antivirus","Антивирус"),("Antisocial","Нелюдимый / антисоциальный"),("Antifreeze","Антифриз"),("Antidepressant","Антидепрессант"),
   ("Anticlockwise","Против часовой стрелки"),("Antiwar","Антивоенный"),("Antioxidant","Антиоксидант"),("Anti-inflammatory","Противовоспалительный"),("Anti-corruption","Антикоррупционный")]),
 ("non-", "не- / отсутствие признака", "нон", "Non- обозначает отсутствие признака. В SEO: non-branded queries, non-indexable pages.",
  [("Nonstop","Без остановки"),("Nonfiction","Документальная литература"),("Nonprofit","Некоммерческий"),("Nonverbal","Невербальный"),("Nonessential","Необязательный"),
   ("Nonexistent","Несуществующий"),("Nonresident","Нерезидент"),("Nonstick","С антипригарным покрытием"),("Nonviolent","Ненасильственный"),("Nonrefundable","Невозвратный")]),
 ("trans-", "через- / сквозь- / изменение", "транс", "Trans- = «через» или «смена»: transport, translate, transform.",
  [("Transform","Преобразовать"),("Transport","Перевозить"),("Translate","Переводить"),("Transfer","Передавать / переводить"),("Transplant","Пересаживать"),
   ("Transatlantic","Трансатлантический"),("Transmit","Передавать сигнал"),("Transcontinental","Трансконтинентальный"),("Transcribe","Расшифровывать / записывать речь"),("Transition","Переход")]),
]
assert len(PREFIXES) == 16 and all(len(p[4]) == 10 for p in PREFIXES)
# duplicate check inside every prefix and across the whole list
_all = [w.lower() for p in PREFIXES for w, _ in p[4]]
assert len(_all) == len(set(_all)), [w for w in _all if _all.count(w) > 1]
for p in PREFIXES:                                  # every word really starts with its prefix
    pre = p[0].rstrip("-")
    for w, _ in p[4]:
        assert w.lower().replace("-", "").startswith(pre), (p[0], w)
