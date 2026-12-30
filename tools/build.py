#!/usr/bin/env python3
"""Static site generator for blumixy.store.

Run from the repo root:  python3 tools/build.py
It rewrites every HTML page, feed and sitemap in the repo root from the
content below. Edit text here, not in the generated .html files.
"""
from __future__ import annotations

import html
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- settings
DOMAIN = "https://blumixy.store"
EMAIL = "contact@blumixy.store"          # forwarded to Gmail via Cloudflare Email Routing
WEB3FORMS_KEY = "c2de1fe6-12b3-4023-84d3-6e3cdd3d26c8"                     # Web3Forms access key; submissions go to the email it was created for. Empty = forms fall back to email links
BING_VERIFY = "66F88F1686AAF6DE5A6E77250C82DC7F"  # Bing Webmaster Tools meta tag
CF_BEACON = "a2aeabb7cbf24a51815b19be0e10a6eb"  # Cloudflare Web Analytics token
BUILD_DATE = date(2026, 12, 27)     # last site update: sitemap and footer year
LEGAL_DATES = {"privacy": date(2026, 11, 30), "terms": date(2026, 12, 23)}  # change when the text changes

# ---- Shop settings. Fill in the links after each listing is published; empty ones are hidden.
SHOP_LINKS = {          # marketplace listings
    "Etsy": "",
    "Payhip": "",
    "Gumroad": "",
    "BlackSea": "",
}
PAY_LINKS = {           # direct checkout pages (payment provider hosted)
    "usd": "",          # card / PayPal checkout in USD
    "uah": "",          # card checkout in UAH (e.g. Monobank, LiqPay, WayForPay)
}
PRICE = {"usd": "$12.99", "uah": ""}
SOCIAL = [
    ("Instagram", "https://www.instagram.com/blumixy_official/"),
    ("TikTok", "https://www.tiktok.com/@blumixy_official"),
    ("YouTube", "https://www.youtube.com/channel/UC0BAkExF7BuQo8fXEvK0RBw"),
    ("X", "https://x.com/blumixyofficial"),
]

import hashlib

import khvosty_legal
# changes whenever site.css changes, so browsers fetch the new styles right after a deploy
CSS_VERSION = hashlib.sha1((ROOT / "assets/site.css").read_bytes()).hexdigest()[:8]

LANGS = ("en", "uk")
PREFIX = {"en": "", "uk": "/uk"}
LOCALE = {"en": "en_US", "uk": "uk_UA"}

e = html.escape

# ---------------------------------------------------------------- strings
T = {
    "en": {
        "nav": [("about", "About"), ("services", "Services"), ("apps", "Apps"), ("shop", "Shop"), ("news", "News"), ("press", "Press")],
        "skip": "Skip to content",
        "contact_us": "Email us",
        "see_services": "See services",
        "read_more": "Learn more",
        "foot_studio": "Product studio for AI software, integrations and mobile apps.",
        "foot_company": "Company", "foot_follow": "Follow", "foot_legal": "Legal",
        "privacy": "Privacy", "terms": "Terms", "subscribe": "Get updates",
        "rights": "All rights reserved.",
        "lang_name": "English",
        "months": ["January", "February", "March", "April", "May", "June", "July",
                   "August", "September", "October", "November", "December"],
        "date_fmt": "{m} {d}, {y}",
        "all_news": "All news",
    },
    "uk": {
        "nav": [("about", "Про нас"), ("services", "Послуги"), ("apps", "Застосунки"), ("shop", "Магазин"), ("news", "Новини"), ("press", "Преса")],
        "skip": "Перейти до змісту",
        "contact_us": "Написати нам",
        "see_services": "Наші послуги",
        "read_more": "Детальніше",
        "foot_studio": "Продуктова студія: ПЗ зі ШІ, інтеграції та мобільні застосунки.",
        "foot_company": "Студія", "foot_follow": "Соцмережі", "foot_legal": "Документи",
        "privacy": "Конфіденційність", "terms": "Умови", "subscribe": "Отримувати новини",
        "rights": "Усі права захищено.",
        "lang_name": "Українська",
        "months": ["січня", "лютого", "березня", "квітня", "травня", "червня", "липня",
                   "серпня", "вересня", "жовтня", "листопада", "грудня"],
        "date_fmt": "{d} {m} {y}",
        "all_news": "Усі новини",
    },
}

SERVICES = {
    "en": [
        ("ai", "AI & automation",
         "Assistants and agents that do real work inside your tools, not demos that stay demos.",
         ["Chat assistants and agents wired into your systems",
          "Retrieval over your own documents (RAG)",
          "Workflow automation: from prototype to pilot to production"]),
        ("software", "Software delivery",
         "Web and mobile products with a lean stack and a short path from idea to release.",
         ["Web and mobile apps, from MVP to v1",
          "Internal tools and dashboards",
          "Data pipelines and integrations between services"]),
        ("ux", "UX/UI & release",
         "Interfaces people understand on the first try, shipped with monitoring in place.",
         ["Rapid prototyping and usability reviews",
          "Release, observability and iteration after launch"]),
    ],
    "uk": [
        ("ai", "ШІ та автоматизація",
         "Асистенти й агенти, які виконують реальну роботу у ваших інструментах, а не лишаються демо.",
         ["Чат-асистенти та агенти, інтегровані у ваші системи",
          "Пошук і відповіді за вашими документами (RAG)",
          "Автоматизація процесів: прототип, пілот, продакшн"]),
        ("software", "Розробка ПЗ",
         "Веб- і мобільні продукти на легкому стеку з коротким шляхом від ідеї до релізу.",
         ["Веб- і мобільні застосунки, від MVP до v1",
          "Внутрішні інструменти та дашборди",
          "Пайплайни даних та інтеграції між сервісами"]),
        ("ux", "UX/UI та реліз",
         "Інтерфейси, зрозумілі з першого разу, і реліз із моніторингом з першого дня.",
         ["Швидке прототипування та юзабіліті-рев’ю",
          "Реліз, спостережуваність та ітерації після запуску"]),
    ],
}
GLYPH = {  # which cells of a 2x2 glyph are lit
    "ai": ["on", "", "", "on"],
    "software": ["on", "on", "", "on"],
    "ux": ["on", "", "on", "on"],
    "kitchen": ["on", "on", "on", "sun"],
}

STEPS = {
    "en": [("Scope", "One call to agree what success looks like and what we leave out."),
           ("Prototype", "A working slice in days, tested on real data or real users."),
           ("Pilot", "Running with a small group, measured against the agreed goal."),
           ("Production", "Hardened, monitored and handed over, or run by us.")],
    "uk": [("Обсяг", "Одна зустріч, щоб домовитися, що вважаємо успіхом і що не робимо."),
           ("Прототип", "Робочий фрагмент за кілька днів, перевірений на реальних даних."),
           ("Пілот", "Запуск для невеликої групи з вимірюванням результату."),
           ("Продакшн", "Стабільна версія з моніторингом: передаємо вам або супроводжуємо.")],
}

POSTS = [
    {
        "slug": "retsepty-launch",
        "date": date(2026, 11, 27),
        "og": "/news/retsepty-og.png",
        "hero": True,
        "app": {"icon": "/assets/apps/retsepty-icon-512.png",
                "en": ("Retsepty", "Coming soon to Android"),
                "uk": ("Рецепти", "Незабаром на Android")},
        "en": {
            "title": "Retsepty: your recipe book that fills itself",
            "summary": "Recipes from TikTok, Instagram and photos in one book, with a shopping list that writes itself. Coming soon to Android.",
            "lead": "Recipes from TikTok, Instagram and photos in one book. The shopping list writes itself.",
            "blocks": [
                ("p", "Saw a tasty recipe on TikTok or Reels? Tap Share, pick Retsepty, and in a few seconds it’s in your book with ingredients, step-by-step instructions and nutrition. No screenshots, no notes, no hunting for “that video”."),
                ("h2", "How it works"),
                ("steps", [
                    ("Share", "From TikTok, Instagram, YouTube or any cooking site, or take a photo of a cookbook page."),
                    ("Get a recipe", "AI listens to the video and reads the caption, then lays out ingredients, steps and nutrition."),
                    ("Cook", "Add everything to your shopping list in one tap and follow the steps in cooking mode."),
                ]),
                ("h2", "Everything in one app"),
                ("featurelist", [
                    ("ai", "Save recipes from anywhere", [
                        "TikTok, Instagram Reels, YouTube: AI listens to the video and reads the caption",
                        "Any cooking website",
                        "A photo of a cookbook page or grandma’s handwritten recipe, up to 6 pages per recipe",
                        "A photo of a finished dish: the app recognises it and suggests a classic recipe",
                        "Plain text from your notes or a messenger"]),
                    ("software", "A recipe card that works for you", [
                        "Tap − or + to change servings, and every ingredient recalculates",
                        "Calories, protein, fat and carbs per serving",
                        "Favourites and search by name or ingredient: “potato” finds everything with potatoes"]),
                    ("ux", "A smart shopping list", [
                        "Add all ingredients in one tap",
                        "The same product from several recipes adds up into one line",
                        "Each item shows which dish it’s for",
                        "Salt, water and other things you already have don’t clutter the list"]),
                    ("kitchen", "Cooking mode", [
                        "Big steps that are easy to read from the stove",
                        "A timer for each step, and several can run at once",
                        "The screen stays on while you cook"]),
                    ("ai", "Family", [
                        "Share your family code to get one recipe book and one shopping list for everyone",
                        "One adds a recipe and the other sees it; one buys the milk and the other sees it’s already in the basket"]),
                ]),
                ("cta", ("Be the first to try it", "Retsepty is coming soon to Android, with iOS to follow. Follow us to hear about the launch and early access first.")),
            ],
        },
        "uk": {
            "title": "Рецепти: ваша книга рецептів, яка наповнюється сама",
            "summary": "Рецепти з TikTok, Instagram і фото в одній книзі, а список покупок складеться сам. Незабаром на Android.",
            "lead": "Рецепти з TikTok, Instagram і фото в одній книзі. Список покупок складеться сам.",
            "blocks": [
                ("p", "Побачили смачний рецепт у TikTok чи Reels? Натисніть «Поділитися», оберіть «Рецепти», і за кілька секунд він уже у вашій книзі: з інгредієнтами, покроковими інструкціями та КБЖВ. Без скриншотів, нотаток і пошуку «того відео»."),
                ("h2", "Як це працює"),
                ("steps", [
                    ("Поділіться", "З TikTok, Instagram, YouTube чи будь-якого кулінарного сайту, або сфотографуйте сторінку книги."),
                    ("Отримайте рецепт", "ШІ слухає відео й читає опис, а потім розкладає все на інгредієнти, кроки та КБЖВ."),
                    ("Готуйте", "Додайте все до списку покупок одним натиском і готуйте в режимі готування."),
                ]),
                ("h2", "Усе в одному застосунку"),
                ("featurelist", [
                    ("ai", "Збереження рецептів звідусіль", [
                        "TikTok, Instagram Reels, YouTube: ШІ слухає відео й читає опис",
                        "Будь-які кулінарні сайти",
                        "Фото сторінки з кулінарної книги чи бабусиного рукописного рецепта (до 6 сторінок одного рецепта)",
                        "Фото готової страви: застосунок упізнає її й запропонує класичний рецепт",
                        "Просто текст з нотаток чи месенджера"]),
                    ("software", "Зручна картка рецепта", [
                        "Кількість порцій −/+, і всі інгредієнти перераховуються автоматично",
                        "Калорії, білки, жири й вуглеводи на порцію",
                        "Обране й пошук за назвою або продуктом: «картопля» знайде все з картоплею"]),
                    ("ux", "Розумний список покупок", [
                        "Інгредієнти додаються одним натиском",
                        "Однакові продукти з кількох рецептів сумуються в один рядок",
                        "Біля кожного продукту видно, для якої він страви",
                        "Сіль, вода та інше, що зазвичай є вдома, не захаращують список"]),
                    ("kitchen", "Режим готування", [
                        "Великі кроки, які зручно читати біля плити",
                        "Таймери для кожного етапу, кілька можуть працювати одночасно",
                        "Екран не гасне, поки ви готуєте"]),
                    ("ai", "Сім’я", [
                        "Поділіться кодом сім’ї, і у вас буде спільна книга рецептів і один список покупок на всіх",
                        "Один додав рецепт, інший уже бачить його; один купив молоко, інший бачить, що воно вже в кошику"]),
                ]),
                ("cta", ("Спробуйте першими", "«Рецепти» незабаром вийдуть на Android, а згодом і на iOS. Стежте за нами, щоб першими дізнатися про запуск і ранній доступ.")),
            ],
        },
    },
    # Home page spotlight shows POSTS[0]; the news list sorts by date.
    {
        "slug": "motohodyny-launch",
        "date": date(2026, 12, 23),
        "og": "/news/motohodyny-og.png",
        "hero": True,
        "card": "motohodyny",
        "app": {"icon": "/assets/apps/motohodyny-icon-512.png",
                "en": ("Engine Hours", "Coming soon to Android"),
                "uk": ("Мотогодини", "Незабаром на Android")},
        "en": {
            "title": "Engine Hours: don’t miss your next oil change",
            "summary": "A new app for anyone who looks after machines with an engine. It counts run hours and reminds you about oil, filters and the spark plug. Coming soon to Android.",
            "lead": "It counts how long your machines have run and tells you when it’s time for service.",
            "blocks": [
                ("p", "Oil and filters in a generator, tiller, mower or tractor are changed mainly by the hours the engine has run, and those hours are easy to lose count of. Engine Hours keeps the count for you: tap Start when you turn the machine on and Stop when you turn it off."),
                ("h2", "How it works"),
                ("steps", [
                    ("Add your machine", "Enter the hours it has already run and how many are left until the next service."),
                    ("Tap Start and Stop", "While the machine is running, the counter stays in your notifications."),
                    ("Get a reminder", "The app tells you when a service is coming up and when it’s due."),
                ]),
                ("h2", "What’s inside"),
                ("featurelist", [
                    ("ai", "If you forgot the timer", [
                        "Add the time by hand: 4 hours 30 minutes, or from one time to another",
                        "Fix the start or stop time of any run",
                        "Get a reminder if the timer has been running for too long"]),
                    ("ux", "Service schedule", [
                        "Oil, air and fuel filters, spark plug and your own tasks",
                        "Set intervals in hours, and in months too if you need to",
                        "One tap on Done restarts the countdown and adds the work to the history"]),
                    ("software", "Any number of machines", [
                        "Each one has its own schedule and service history",
                        "Statistics for the week, month, year and all time"]),
                    ("kitchen", "Your data stays with you", [
                        "No sign-up and no server of ours",
                        "Save a backup file to Google Drive, Telegram or email"]),
                ]),
                ("cta", ("Be the first to try it", "Engine Hours is coming soon to Android, in English and Ukrainian. Follow us to hear about the launch.")),
            ],
        },
        "uk": {
            "title": "Мотогодини: не пропустіть заміну мастила",
            "summary": "Новий застосунок для всіх, хто доглядає за технікою з двигуном. Рахує мотогодини й нагадує про мастило, фільтри та свічку. Незабаром на Android.",
            "lead": "Рахує, скільки відпрацювала ваша техніка, і підказує, коли час її обслужити.",
            "blocks": [
                ("p", "Мастило й фільтри в генераторі, мотоблоці, газонокосарці чи тракторі міняють передусім за відпрацьованими годинами, а їм легко втратити лік. «Мотогодини» рахують час за вас: увімкнули техніку — натисніть «Старт», вимкнули — «Стоп»."),
                ("h2", "Як це працює"),
                ("steps", [
                    ("Додайте техніку", "Вкажіть, скільки годин вона вже відпрацювала і скільки лишилося до найближчої заміни."),
                    ("Натискайте «Старт» і «Стоп»", "Поки техніка працює, лічильник видно у сповіщеннях."),
                    ("Отримайте нагадування", "Застосунок підкаже, коли обслуговування вже скоро і коли пора."),
                ]),
                ("h2", "Що всередині"),
                ("featurelist", [
                    ("ai", "Якщо забули про таймер", [
                        "Додайте час вручну: 4 години 30 хвилин або «з … до …»",
                        "Виправте час запуску чи зупинки",
                        "Отримайте нагадування, якщо таймер іде надто довго"]),
                    ("ux", "Регламент обслуговування", [
                        "Мастило, повітряний і паливний фільтри, свічка та ваші власні роботи",
                        "Інтервали в годинах, а за потреби ще й у місяцях",
                        "Натиснули «Виконано» — відлік почався заново, а робота записана в історію"]),
                    ("software", "Будь-яка кількість техніки", [
                        "У кожної одиниці свій регламент та історія робіт",
                        "Статистика за тиждень, місяць, рік і весь час"]),
                    ("kitchen", "Дані лишаються у вас", [
                        "Без реєстрації й нашого сервера",
                        "Резервну копію можна зберегти файлом на Google Диск, у Telegram чи на пошту"]),
                ]),
                ("cta", ("Спробуйте першими", "«Мотогодини» незабаром вийдуть на Android українською та англійською. Стежте за нами, щоб дізнатися про запуск.")),
            ],
        },
    },
]


# ---------------------------------------------------------------- helpers
def url(lang: str, key: str) -> str:
    p = PREFIX[lang]
    return {
        "home": f"{p}/",
        "about": f"{p}/about.html",
        "services": f"{p}/services.html",
        "shop": f"{p}/shop.html",
        "news": f"{p}/news/",
        "press": f"{p}/press/",
        "subscribe": f"{p}/subscribe.html",
        "privacy": f"{p}/privacy.html",
        "terms": f"{p}/terms.html",
        "apps": f"{p}/apps/",
        "retsepty": f"{p}/retsepty/",
        "retsepty-privacy": f"{p}/retsepty/privacy.html",
        "retsepty-delete": f"{p}/retsepty/delete-account.html",
        "khvosty": f"{p}/khvosty/",
        "khvosty-privacy": f"{p}/khvosty/privacy.html",
        "khvosty-terms": f"{p}/khvosty/terms.html",
        "khvosty-safety": f"{p}/khvosty/child-safety.html",
        "khvosty-delete": f"{p}/khvosty/delete-account.html",
        "motohodyny": f"{p}/motohodyny/",
        "motohodyny-privacy": f"{p}/motohodyny/privacy.html",
        "motohodyny-terms": f"{p}/motohodyny/terms.html",
    }.get(key) or f"{p}/news/{key}.html"


def fmt_date(lang: str, d: date) -> str:
    t = T[lang]
    return t["date_fmt"].format(m=t["months"][d.month - 1], d=d.day, y=d.year)


def mark_svg(size: int = 30) -> str:
    """The blumixy mark: four violet tiles merged around a sun-coloured core."""
    return (f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" aria-hidden="true">'
            '<defs><linearGradient id="bm" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#5a64ff"/><stop offset="1" stop-color="#9b6bff"/></linearGradient></defs>'
            '<g fill="url(#bm)"><rect x="2" y="2" width="16" height="16" rx="5"/><rect x="30" y="2" width="16" height="16" rx="5"/>'
            '<rect x="2" y="30" width="16" height="16" rx="5"/><rect x="30" y="30" width="16" height="16" rx="5"/></g>'
            '<rect x="16" y="16" width="16" height="16" rx="5" fill="#ffc94d"/></svg>')


def glyph(kind: str) -> str:
    cells = "".join(f'<i class="{c}"></i>' for c in GLYPH[kind])
    return f'<div class="glyph" aria-hidden="true">{cells}</div>'


APP_CARD = {
    "en": ("TikTok link", "Cookbook photo", "Creamy mushroom pasta", ["400 g pasta", "300 g mushrooms", "200 ml cream"], "4 servings · 610 kcal"),
    "uk": ("Посилання з TikTok", "Фото з книги", "Паста з грибами у вершках", ["400 г пасти", "300 г печериць", "200 мл вершків"], "4 порції · 610 ккал"),
}


MOTO_CARD = {
    "en": ("Start / Stop timer", "Time added by hand", "My tiller", ["Today: 4 h 30 min", "Oil change: 12 h left", "Air filter: 38 h left"], "186 engine hours in total"),
    "uk": ("Таймер Старт / Стоп", "Час вручну", "Мій мотоблок", ["Сьогодні: 4 год 30 хв", "Мастило: ще 12 год", "Повітряний фільтр: ще 38 год"], "Загалом 186 мотогодин"),
}


def app_card(lang: str, data: dict | None = None) -> str:
    """Small illustration for the home spotlight: inputs merge into one recipe card."""
    a, b, title, items, meta = (data or APP_CARD)[lang]
    li = "".join(f"<li>{e(i)}</li>" for i in items)
    return (f'<div class="app-demo" aria-hidden="true"><div class="src"><span>{e(a)}</span><span>{e(b)}</span></div>'
            f'<div class="card"><i class="core"></i><b>{e(title)}</b><ul>{li}</ul><small>{e(meta)}</small></div></div>')


def app_id(p: dict, lang: str) -> str:
    a = p.get("app")
    if not a:
        return ""
    name, status = a[lang]
    return (f'<div class="app-id"><img src="{a["icon"]}" alt="{e(name)}" width="64" height="64">'
            f'<div><b>{e(name)}</b><span class="when">{e(status)}</span></div></div>')


def render_blocks(blocks: list) -> str:
    out = ""
    for kind, val in blocks:
        if kind == "h2":
            out += f"<h2>{e(val)}</h2>"
        elif kind == "p":
            out += f"<p>{e(val)}</p>"
        elif kind == "steps":
            out += '<ol class="steps post-steps">' + "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in val) + "</ol>"
        elif kind == "featurelist":
            out += '<div class="flist">' + "".join(
                f'<section>{glyph(g)}<div><h3>{e(t)}</h3><ul>{"".join(f"<li>{e(i)}</li>" for i in items)}</ul></div></section>'
                for g, t, items in val) + "</div>"
        elif kind == "cta":
            h, ptxt = val
            out += f'<div class="post-cta"><h2>{e(h)}</h2><p>{e(ptxt)}</p>{social_list()}</div>'
        elif kind == "features":
            out += '<div class="features">' + "".join(
                f"<div>{glyph(g)}<h3>{e(t)}</h3><p>{e(d)}</p></div>" for g, t, d in val) + "</div>"
    return out



FORM_T = {
    "en": dict(name="Your name", email="Email", msg="What do you want to build or automate?", send="Send message",
               sending="Sending…", ok="Thanks! Your message is on its way. We’ll reply by email.",
               err="The message didn’t go through. Check your connection and try again, or email us at {email}.",
               note="We only use your details to reply to you."),
    "uk": dict(name="Ваше ім’я", email="Email", msg="Що хочете створити чи автоматизувати?", send="Надіслати",
               sending="Надсилаємо…", ok="Дякуємо! Повідомлення надіслано, ми відповімо на пошту.",
               err="Не вдалося надіслати. Перевірте з’єднання й спробуйте ще раз або напишіть на {email}.",
               note="Ваші дані використовуємо лише для відповіді."),
}

FORM_JS = """<script>
document.querySelectorAll('form[data-w3f]').forEach(function(f){f.addEventListener('submit',async function(ev){
  ev.preventDefault();var b=f.querySelector('button[type=submit]'),s=f.querySelector('.status'),t=b.textContent;
  b.disabled=true;b.textContent=f.dataset.sending;s.textContent='';s.className='status';
  try{var r=await fetch(f.action,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)});var j=await r.json();
    if(!j.success)throw 0;f.reset();s.textContent=f.dataset.ok;s.classList.add('ok');
  }catch(e){s.textContent=f.dataset.err;s.classList.add('err');}
  b.disabled=false;b.textContent=t;});});
</script>"""


def w3f_hidden(subject: str) -> str:
    return (f'<input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">'
            f'<input type="hidden" name="subject" value="{e(subject)}">'
            f'<input type="hidden" name="from_name" value="blumixy.store">'
            '<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">')


def w3f_data(lang: str) -> str:
    t = FORM_T[lang]
    return (f'action="https://api.web3forms.com/submit" method="POST" data-w3f '
            f'data-sending="{e(t["sending"])}" data-ok="{e(t["ok"])}" data-err="{e(t["err"].format(email=EMAIL))}"')


def contact_form(lang: str, page_key: str) -> str:
    """Contact form card. Without a Web3Forms key it falls back to the email link."""
    if not WEB3FORMS_KEY:
        return ""
    t = FORM_T[lang]
    fid = f"cf-{page_key}"
    return (f'<form class="cform" {w3f_data(lang)}>'
            f'{w3f_hidden(f"blumixy.store: new message ({page_key}, {lang})")}'
            f'<label for="{fid}-n">{e(t["name"])}</label><input id="{fid}-n" name="name" required autocomplete="name">'
            f'<label for="{fid}-e">{e(t["email"])}</label><input id="{fid}-e" name="email" type="email" required autocomplete="email" placeholder="you@example.com">'
            f'<label for="{fid}-m">{e(t["msg"])}</label><textarea id="{fid}-m" name="message" rows="5" required></textarea>'
            f'<button class="btn primary" type="submit">{e(t["send"])}</button>'
            f'<p class="note">{e(t["note"])}</p><p class="status" role="status" aria-live="polite"></p></form>{FORM_JS}')


def contact_href(lang: str) -> str:
    """Where "Email us" buttons lead: the contact form on the home page, or a mailto link if forms are off."""
    return f"{url(lang, 'home')}#contact" if WEB3FORMS_KEY else f"mailto:{EMAIL}"


def social_list() -> str:
    return '<ul class="social">' + "".join(
        f'<li><a href="{u}" rel="me noopener">{n}</a></li>' for n, u in SOCIAL) + "</ul>"


def page(lang: str, key: str, path: str, title: str, desc: str, body: str,
         alt_path: str | None = None, og_image: str = "/og-cover.png",
         og_type: str = "website", extra_ld: dict | None = None) -> str:
    """Wrap page body in the shared shell. `path`/`alt_path` are the EN/UK twins."""
    t = T[lang]
    other = "uk" if lang == "en" else "en"
    paths = {lang: path, other: alt_path} if alt_path else {lang: path}
    en_path = paths.get("en", path)
    hreflang = ""
    if alt_path:
        hreflang = (f'<link rel="alternate" hreflang="en" href="{DOMAIN}{paths["en"]}">\n'
                    f'<link rel="alternate" hreflang="uk" href="{DOMAIN}{paths["uk"]}">\n'
                    f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}{en_path}">\n')
    nav = "".join(
        f'<a href="{url(lang, k)}"{" aria-current=\"page\"" if k == key else ""}>{e(label)}</a>'
        for k, label in t["nav"])
    lang_switch = ""
    for lg, label in (("en", "EN"), ("uk", "UA")):
        target = paths.get(lg) or url(lg, "home")
        cur = ' aria-current="true"' if lg == lang else ""
        lang_switch += f'<a href="{target}" hreflang="{lg}" lang="{lg}"{cur} title="{T[lg]["lang_name"]}">{label}</a>'

    org = {
        "@context": "https://schema.org", "@type": "Organization", "name": "blumixy",
        "url": f"{DOMAIN}/", "logo": f"{DOMAIN}/press/logo-1024.png", "email": EMAIL,
        "sameAs": [u for _, u in SOCIAL],
    }
    ld = f'<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>'
    if extra_ld:
        ld += f'\n<script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False)}</script>'
    beacon = (f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
              f'data-cf-beacon=\'{{"token":"{CF_BEACON}"}}\'></script>') if CF_BEACON else ""
    full_title = title if key == "home" else f"{title} — blumixy"
    verify = f'\n<meta name="msvalidate.01" content="{BING_VERIFY}">' if BING_VERIFY and key == "home" else ""

    foot_company = "".join(f'<li><a href="{url(lang, k)}">{e(l)}</a></li>' for k, l in t["nav"])
    foot_company += f'<li><a href="{url(lang, "subscribe")}">{e(t["subscribe"])}</a></li>'
    foot_follow = "".join(f'<li><a href="{u}" rel="me noopener">{n}</a></li>' for n, u in SOCIAL)

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
{hreflang}<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon-180x180.png" sizes="180x180">
<link rel="alternate" type="application/rss+xml" title="blumixy — News" href="{DOMAIN}/news/rss.xml">
<meta name="theme-color" content="#f6f5ff">{verify}
<meta property="og:site_name" content="blumixy">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}{og_image}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{LOCALE[lang]}"><meta property="og:locale:alternate" content="{LOCALE[other]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@blumixyofficial">
<link rel="preload" href="/assets/fonts/unbounded-{'cyrillic' if lang == 'uk' else 'latin'}-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={CSS_VERSION}">
{beacon}
{ld}
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<header class="site-head">
  <div class="wrap head-row">
    <a class="brand" href="{url(lang, 'home')}" aria-label="blumixy">{mark_svg()}<span>blumixy</span></a>
    <nav class="menu" aria-label="Main">{nav}</nav>
    <div class="lang">{lang_switch}</div>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="{url(lang, 'home')}" aria-label="blumixy">{mark_svg(26)}<span>blumixy</span></a>
        <p class="muted" style="margin-top:14px;max-width:22em">{e(t["foot_studio"])}</p>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
      <div><h2>{e(t["foot_company"])}</h2><ul>{foot_company}</ul></div>
      <div><h2>{e(t["foot_follow"])}</h2><ul>{foot_follow}</ul></div>
      <div><h2>{e(t["foot_legal"])}</h2><ul>
        <li><a href="{url(lang, 'privacy')}">{e(t["privacy"])}</a></li>
        <li><a href="{url(lang, 'terms')}">{e(t["terms"])}</a></li></ul></div>
    </div>
    <p class="foot-note">© 2025–{BUILD_DATE.year} blumixy. {e(t["rights"])}</p>
  </div>
</footer>
<script>
(function(){{var h=document.querySelector('.site-head');function s(){{h.classList.toggle('scrolled',window.scrollY>8)}}addEventListener('scroll',s,{{passive:true}});s();
  // on phones the menu scrolls sideways: bring the current page into view
  var m=document.querySelector('.menu'),a=m&&m.querySelector('[aria-current]');if(a)m.scrollLeft=a.offsetLeft-m.offsetLeft-(m.clientWidth-a.offsetWidth)/2;}})();
</script>
</body>
</html>
"""


# ---------------------------------------------------------------- pages
def home(lang: str) -> str:
    c = {
        "en": dict(
            title="blumixy — AI software, integrations and mobile apps",
            desc="blumixy is a product studio building AI-powered software, integrations and mobile apps.",
            h1="AI software, pragmatic integrations and polished apps",
            lead="We help teams ship fast and clean: AI assistants, workflow automation, web and mobile apps. We also make our own: the first one, Retsepty, is coming soon to Android.",
            what_h="What we build",
            what_p="Three things, done properly. Every project starts small and earns its next step.",
            how_h="How a project runs", how_p="Short cycles with a measurable result at the end of each one.",
            spot_when="Coming soon to Android", spot_h="Retsepty",
            spot_p="Recipes from TikTok, Instagram and photos in one book. The shopping list writes itself.",
            contact_h="Have a project in mind?",
            contact_p="Tell us what you want to automate or build.",
            board_label="Animated blumixy tiles merging into the logo",
        ),
        "uk": dict(
            title="blumixy — ПЗ зі ШІ, інтеграції та застосунки",
            desc="blumixy — продуктова студія: програмне забезпечення зі ШІ, інтеграції та мобільні застосунки.",
            h1="ПЗ зі ШІ, практичні інтеграції та якісні застосунки",
            lead="Допомагаємо командам запускатися швидко й чисто: ШІ-асистенти, автоматизація процесів, веб- і мобільні застосунки. А ще розвиваємо власні: перший, «Рецепти», незабаром вийде на Android.",
            what_h="Що ми робимо",
            what_p="Три напрями, зроблені як слід. Кожен проєкт починається з малого і переходить на наступний етап лише після результату.",
            how_h="Як іде проєкт", how_p="Короткі цикли з вимірюваним результатом наприкінці кожного.",
            spot_when="Незабаром на Android", spot_h="Рецепти",
            spot_p="Рецепти з TikTok, Instagram і фото в одній книзі. Список покупок складеться сам.",
            contact_h="Маєте задачу?",
            contact_p="Розкажіть, що хочете автоматизувати чи створити.",
            board_label="Анімація: плитки blumixy зливаються в логотип",
        ),
    }[lang]
    t = T[lang]

    cells = "".join(
        f'<span class="cell" style="left:calc(var(--gap) + {x} * (var(--cell) + var(--gap)));top:calc(var(--gap) + {y} * (var(--cell) + var(--gap)))"></span>'
        for y in range(3) for x in range(3))
    # final positions = the mark; data-from = where each tile starts before merging
    tiles = "".join(
        f'<span class="tile" style="--x:{x};--y:{y}" data-from="{fx},{fy}"></span>'
        for (x, y), (fx, fy) in zip([(0, 0), (2, 0), (0, 2), (2, 2)], [(1, 0), (2, 1), (0, 1), (1, 2)]))
    board = (f'<div class="board merged" id="board" role="img" aria-label="{e(c["board_label"])}">{cells}{tiles}'
             f'<span class="tile core" style="--x:1;--y:1"></span></div>')

    offers = ""
    for kind, name, p, items in SERVICES[lang]:
        offers += (f'<article class="offer">{glyph(kind)}<div><h3>{e(name)}</h3><p>{e(p)}</p></div>'
                   f'<ul>{"".join(f"<li>{e(i)}</li>" for i in items)}</ul></article>')
    steps = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in STEPS[lang])
    post = POSTS[0]

    body = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <h1>{e(c["h1"])}</h1>
      <p class="lead">{e(c["lead"])}</p>
      <div class="actions">
        <a class="btn primary" href="{contact_href(lang)}">{e(t["contact_us"])}</a>
        <a class="btn" href="{url(lang, 'services')}">{e(t["see_services"])}</a>
      </div>
    </div>
    {board}
  </div>
</section>
<script>
(function(){{
  var b=document.getElementById('board');
  if(!b||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var ts=b.querySelectorAll('.tile:not(.core)'),fin=[];
  b.classList.remove('merged');
  ts.forEach(function(t,i){{var f=t.dataset.from.split(',');fin.push([t.style.getPropertyValue('--x'),t.style.getPropertyValue('--y')]);
    t.style.transition='none';t.style.setProperty('--x',f[0]);t.style.setProperty('--y',f[1]);}});
  b.offsetWidth;
  setTimeout(function(){{ts.forEach(function(t,i){{t.style.transition='';t.style.transitionDelay=(i*0.12)+'s';t.style.setProperty('--x',fin[i][0]);t.style.setProperty('--y',fin[i][1]);}});
    b.classList.add('merged');}},350);
}})();
</script>

<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>{e(c["what_h"])}</h2><p>{e(c["what_p"])}</p></div>
    {offers}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>{e(c["how_h"])}</h2><p>{e(c["how_p"])}</p></div>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section class="section" style="border-top:0;padding-top:0">
  <div class="wrap">
    <div class="spot">
      <div>
        <div class="app-id"><img src="{post['app']['icon']}" alt="" width="64" height="64"><span class="when">{e(c["spot_when"])}</span></div>
        <h2>{e(c["spot_h"])}</h2>
        <p>{e(c["spot_p"])}</p>
        <div class="actions"><a class="btn on-dark" href="{url(lang, post['slug'])}">{e(t["read_more"])}</a></div>
      </div>
      {app_card(lang)}
    </div>
  </div>
</section>

<section class="section contact" id="contact">
  <div class="wrap{' contact-grid' if WEB3FORMS_KEY else ''}">
    <div>
      <h2>{e(c["contact_h"])}</h2>
      <p class="lead" style="margin-top:16px">{e(c["contact_p"])}</p>
      <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
      {social_list()}
    </div>
    {contact_form(lang, "home")}
  </div>
</section>
"""
    return page(lang, "home", url(lang, "home"), c["title"], c["desc"], body, url("uk" if lang == "en" else "en", "home"))


def about(lang: str) -> str:
    c = {
        "en": dict(title="About", desc="About blumixy: a small product studio for AI software, integrations and mobile apps.",
                   h1="About blumixy",
                   lead="We are a small product studio. We design and ship AI-powered software and pragmatic integrations for other teams, and we make our own mobile apps.",
                   ph="What we believe",
                   p=[("Clarity over noise", "If an interface or a report needs explaining, it isn’t finished yet."),
                      ("Pragmatic engineering", "The simplest stack that does the job, with room to grow when it’s needed."),
                      ("Outcomes over output", "We measure success by what changed for you, not by hours or features shipped.")],
                   wh="How we work",
                   w=["Short cycles with a measurable milestone at the end of each one.",
                      "A lean stack with logging and monitoring from day one.",
                      "Care for performance and UX in everything we ship, from internal tools to mobile apps."]),
        "uk": dict(title="Про нас", desc="Про blumixy: невелика продуктова студія — ПЗ зі ШІ, інтеграції та мобільні застосунки.",
                   h1="Про blumixy",
                   lead="Ми невелика продуктова студія. Проєктуємо та запускаємо ПЗ зі ШІ та практичні інтеграції для інших команд, а також робимо власні мобільні застосунки.",
                   ph="У що ми віримо",
                   p=[("Ясність замість шуму", "Якщо інтерфейс чи звіт треба пояснювати, роботу ще не завершено."),
                      ("Прагматична інженерія", "Найпростіший стек, що виконує задачу, із запасом для росту."),
                      ("Результат, а не активність", "Успіх — це те, що змінилося для вас, а не години чи кількість фіч.")],
                   wh="Як ми працюємо",
                   w=["Короткі цикли з вимірюваною віхою наприкінці кожного.",
                      "Легкий стек із логуванням і моніторингом з першого дня.",
                      "Увага до швидкодії та UX у всьому — від внутрішніх інструментів до мобільних застосунків."]),
    }[lang]
    kinds = ["ai", "software", "kitchen"]
    trio = "".join(f"<div>{glyph(k)}<h3>{e(a)}</h3><p>{e(b)}</p></div>" for k, (a, b) in zip(kinds, c["p"]))
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>{e(c["h1"])}</h1><p class="lead">{e(c["lead"])}</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><h2>{e(c["ph"])}</h2></div>
  <div class="trio">{trio}</div>
</div></section>
<section class="section"><div class="wrap prose">
  <h2 style="margin-top:0">{e(c["wh"])}</h2>
  <ul>{"".join(f"<li>{e(x)}</li>" for x in c["w"])}</ul>
  <div class="actions"><a class="btn primary" href="{contact_href(lang)}">{e(T[lang]["contact_us"])}</a></div>
</div></section>
"""
    return page(lang, "about", url(lang, "about"), c["title"], c["desc"], body, url("uk" if lang == "en" else "en", "about"))


def services(lang: str) -> str:
    c = {
        "en": dict(title="Services", desc="AI and automation, software delivery, UX/UI and release by blumixy.",
                   h1="Services", lead="From prototype to production: clear scope, a lean stack and quick feedback loops.",
                   how="How a project runs",
                   cta_h="Start with a short call", cta_p="Send us a few lines about the problem. We’ll get back to you, ask a few clarifying questions and suggest several possible solutions."),
        "uk": dict(title="Послуги", desc="ШІ та автоматизація, розробка ПЗ, UX/UI та реліз від blumixy.",
                   h1="Послуги", lead="Від прототипу до продакшну: чіткий обсяг робіт, легкий стек і швидкий зворотний зв’язок.",
                   how="Як іде проєкт",
                   cta_h="Почнімо з короткої розмови", cta_p="Напишіть кілька рядків про задачу. Ми вам відповімо, поставимо кілька уточнювальних питань і запропонуємо кілька варіантів рішення."),
    }[lang]
    offers = "".join(
        f'<article class="offer">{glyph(k)}<div><h3>{e(n)}</h3><p>{e(p)}</p></div>'
        f'<ul>{"".join(f"<li>{e(i)}</li>" for i in items)}</ul></article>'
        for k, n, p, items in SERVICES[lang])
    steps = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in STEPS[lang])
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>{e(c["h1"])}</h1><p class="lead">{e(c["lead"])}</p>
</div></section>
<section><div class="wrap">{offers}</div></section>
<section class="section" style="border-top:0"><div class="wrap">
  <div class="section-head"><h2>{e(c["how"])}</h2></div>
  <ol class="steps">{steps}</ol>
</div></section>
<section class="section contact" id="contact"><div class="wrap{' contact-grid' if WEB3FORMS_KEY else ''}"><div>
  <h2>{e(c["cta_h"])}</h2><p class="lead" style="margin-top:16px">{e(c["cta_p"])}</p>
  <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
</div>{contact_form(lang, "services")}</div></section>
"""
    return page(lang, "services", url(lang, "services"), c["title"], c["desc"], body, url("uk" if lang == "en" else "en", "services"))


BLACKSEA = "https://nookbyte.blacksea.in.ua"
GUMROAD = "https://bzhurev.gumroad.com/l"

SHOP = {
    "en": dict(
        title="Shop", desc="Digital products by blumixy: Telegram bot source code with PDF guides. Shared Planner bot and AI assistant bot.",
        h1="Shop", lead="Small digital products we build and use ourselves. Each one comes in English and Ukrainian.",
        buy="Buy on BlackSea ({p})", buy2="Buy on Gumroad ({p})", where="Choose where to pay: BlackSea accepts Ukrainian and international cards, Gumroad accepts cards and PayPal.", also="Pick the English or Ukrainian version on the product page.",
        pay="Pay directly", pay_usd="Pay by card ({p})", pay_uah="Pay by card in UAH ({p})",
        deliver="After payment, you receive the PDF and the ZIP by email.",
        note="Pay with PayPal or card from abroad, or with a Ukrainian card. Files are delivered right after payment.",
        ai="These guides and the code were created by blumixy with the help of AI (Claude by Anthropic). Not affiliated with or endorsed by Telegram or Anthropic.",
        use="You may use the code in your own personal and commercial projects. Please do not resell or share the guides themselves.",
        products=[
            dict(key="planner", url=BLACKSEA + "/l/gho", gr=GUMROAD + "/shared-planner-telegram-bot", price="$13",
                 name="Shared Planner Telegram Bot", tag="Python source code + 32-page PDF guide",
                 intro="A private Telegram bot for two: couples, families or flatmates. Build it, run it, change it.",
                 feats=["Shared shopping list and tasks", "Important dates with warnings 7, 3 and 1 days ahead",
                        "Reminders in plain English, morning and evening digest", "Random picker and a daily question (answers stay hidden until both answer)",
                        "Memories box, watch list and a recipe book with step-by-step cooking mode",
                        "Private: only the Telegram IDs you list can use it", "Python 3.10+, aiogram 3, SQLite. No paid API needed",
                        "Runs on Windows, Linux (systemd) or Docker; automated tests included"]),
            dict(key="aibot", url=BLACKSEA + "/l/sjw", gr=GUMROAD + "/ai-assistant-telegram-bot", price="$14.95",
                 name="AI Assistant Telegram Bot", tag="Python source code + 24-page PDF guide",
                 intro="Your own AI assistant in Telegram, powered by Claude. Build it in a weekend and make it yours.",
                 feats=["Conversation memory per user, with /reset to start fresh", "Daily request limit per user (/usage) to control costs",
                        "Private by default: only the Telegram IDs you list can use it", "Editable system prompt: change the bot's role and tone",
                        "Python 3.10+, aiogram 3, SQLite, Anthropic SDK",
                        "Needs your own Anthropic API key (usage is billed by Anthropic)",
                        "Runs on Windows, Linux or Docker; step-by-step guide from BotFather to deployment"],
                 roles_h="Roles you can give your bot (just edit one text)",
                 roles=["Language tutor that gently corrects your mistakes", "Study helper that explains hard topics simply",
                        "Editor that fixes emails, CVs and posts and makes the text clearer or shorter", "Interview practice partner",
                        "Cook that suggests recipes from what is in your fridge", "Day and trip planner",
                        "Bedtime story teller for kids", "Idea generator that helps name anything, pick a gift and find ideas for posts and videos",
                        "Copywriter for product descriptions and customer replies in your own style"]),
        ],
    ),
    "uk": dict(
        title="Магазин", desc="Цифрові продукти blumixy: код Telegram-ботів і PDF-гайди. Бот-планувальник для двох та ШІ-асистент.",
        h1="Магазин", lead="Невеликі цифрові продукти, які ми робимо й використовуємо самі. Кожен доступний українською та англійською.",
        buy="Купити на BlackSea ({p})", buy2="Купити на Gumroad ({p})", where="Оберіть, де платити: BlackSea приймає українські та міжнародні картки, Gumroad приймає картки й PayPal.", also="Українську або англійську версію обираєте на сторінці продукту.",
        pay="Оплатити напряму", pay_usd="Оплатити карткою ({p})", pay_uah="Оплатити карткою в гривнях ({p})",
        deliver="Після оплати PDF і ZIP надходять на вашу пошту.",
        note="Оплата карткою (в тому числі українською) або PayPal із-за кордону. Файли надходять одразу після оплати.",
        ai="Гайди й код створені в blumixy за допомогою ШІ (Claude, Anthropic). Не пов’язано з Telegram чи Anthropic і не схвалено ними.",
        use="Код можна використовувати у власних особистих і комерційних проєктах. Гайди не можна перепродавати чи поширювати.",
        products=[
            dict(key="planner", url=BLACKSEA + "/l/gho", gr=GUMROAD + "/shared-planner-telegram-bot", price="$13",
                 name="Спільний Telegram-бот-планувальник", tag="Код Python + PDF-гайд на 33 сторінки",
                 intro="Приватний Telegram-бот для двох: пари, родини чи сусідів. Зберіть, запустіть і змініть під себе.",
                 feats=["Спільний список покупок і завдання", "Важливі дати з нагадуванням за 7, 3 та 1 день",
                        "Нагадування простою мовою, ранковий і вечірній дайджест", "Випадковий вибір і питання дня (відповіді приховані, поки не відповіли обоє)",
                        "Скринька спогадів, список фільмів і книга рецептів з покроковим режимом",
                        "Приватність: бот відповідає лише Telegram ID зі списку", "Python 3.10+, aiogram 3, SQLite. Платні API не потрібні",
                        "Працює на Windows, Linux (systemd) або Docker; є автотести"]),
            dict(key="aibot", url=BLACKSEA + "/l/sjw", gr=GUMROAD + "/ai-assistant-telegram-bot", price="$14.95",
                 name="Telegram-бот із ШІ-асистентом", tag="Код Python + PDF-гайд на 24 сторінки",
                 intro="Власний ШІ-асистент у Telegram на базі Claude. Зберіть за вихідні й налаштуйте під себе.",
                 feats=["Пам’ять розмови для кожного користувача, /reset для чистого старту", "Денний ліміт запитів на користувача (/usage), щоб контролювати витрати",
                        "Приватність: бот відповідає лише Telegram ID зі списку", "Редагований системний промпт: змініть роль і тон бота",
                        "Python 3.10+, aiogram 3, SQLite, Anthropic SDK",
                        "Потрібен власний ключ Anthropic API (використання оплачується в Anthropic)",
                        "Працює на Windows, Linux або Docker; покроковий гайд від BotFather до розгортання"],
                 roles_h="Ролі, які можна задати боту (достатньо змінити один текст)",
                 roles=["Репетитор мови, який м’яко виправляє помилки", "Помічник з навчання, що просто пояснює складні теми",
                        "Редактор текстів: править листи, резюме та пости, робить текст зрозумілішим або коротшим", "Партнер для підготовки до співбесіди",
                        "Кухар, який радить рецепти з того, що є в холодильнику", "Планувальник дня й подорожей",
                        "Казкар для дітей на ніч", "Генератор ідей: допомагає придумати назву для чого завгодно, підібрати подарунок і знайти ідеї для постів та відео",
                        "Копірайтер: описи товарів і відповіді клієнтам у притаманному вам стилі"]),
        ],
    ),
}


def shop(lang: str) -> str:
    c = SHOP[lang]
    items = ""
    for pr in c["products"]:
        feats = "".join(f"<li>{e(f)}</li>" for f in pr["feats"])
        roles = ""
        if pr.get("roles"):
            rl = "".join(f"<li>{e(r)}</li>" for r in pr["roles"])
            roles = f'<h3 style="margin:28px 0 8px">{e(pr["roles_h"])}</h3><ul style="margin:0;padding-left:1.2em;line-height:1.7">{rl}</ul>'
        items += f"""<section class="section" style="border-top:0"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px;align-items:start">
<div><h2>{e(pr["name"])}</h2><p style="margin-top:10px"><strong>{e(pr["tag"])}</strong></p><p>{e(pr["intro"])}</p>
<p class="actions"><a class="btn primary" href="{e(pr["url"])}" rel="noopener">{e(c["buy"].format(p=pr["price"]))}</a><a class="btn" href="{e(pr["gr"])}" rel="noopener">{e(c["buy2"].format(p=pr["price"]))}</a></p>
<p class="muted">{e(c["also"])}</p></div>
<div><ul style="margin:0;padding-left:1.2em;line-height:1.7">{feats}</ul>{roles}</div></div></section>
"""
    extra = ""
    market = "".join(f'<a class="btn" href="{e(u)}" rel="noopener">{e(n)}</a> '
                     for n, u in SHOP_LINKS.items() if u)
    if market:
        extra += f'<p class="actions">{market}</p>'
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>{e(c["h1"])}</h1><p class="lead">{e(c["lead"])}</p>
</div></section>
{items}<section class="section" style="border-top:0"><div class="wrap">
  {extra}<p class="muted" style="max-width:46em">{e(c["where"])}</p>
  <p class="muted" style="margin-top:24px;max-width:46em">{e(c["use"])}</p>
</div></section>
"""
    return page(lang, "shop", url(lang, "shop"), c["title"], c["desc"], body, url("uk" if lang == "en" else "en", "shop"))


def news_index(lang: str) -> str:
    c = {"en": dict(title="News", desc="Company news, releases and devlogs from blumixy.", lead="Company updates, releases and devlogs."),
         "uk": dict(title="Новини", desc="Новини студії, релізи та девлоги blumixy.", lead="Оновлення студії, релізи та девлоги.")}[lang]
    items = "".join(
        f'<li><a href="{url(lang, p["slug"])}"><time datetime="{p["date"].isoformat()}">{fmt_date(lang, p["date"])}</time>'
        f'<div><h3>{e(p[lang]["title"])}</h3><p>{e(p[lang]["summary"])}</p></div></a></li>'
        for p in sorted(POSTS, key=lambda p: p["date"], reverse=True))
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>{e(c["title"])}</h1><p class="lead">{e(c["lead"])}</p>
</div></section>
<section><div class="wrap"><ul class="posts">{items}</ul></div></section>
"""
    return page(lang, "news", url(lang, "news"), c["title"], c["desc"], body, url("uk" if lang == "en" else "en", "news"))


def news_post(lang: str, p: dict) -> str:
    c = p[lang]
    path = url(lang, p["slug"])
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": c["title"],
          "datePublished": p["date"].isoformat(), "dateModified": p["date"].isoformat(), "inLanguage": lang,
          "image": f"{DOMAIN}{p.get('og', '/news-og.png')}",
          "author": {"@type": "Organization", "name": "blumixy"},
          "publisher": {"@type": "Organization", "name": "blumixy",
                        "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/press/logo-1024.png"}},
          "mainEntityOfPage": f"{DOMAIN}{path}"}
    paras = render_blocks(c["blocks"]) if "blocks" in c else "".join(f"<p>{e(x)}</p>" for x in c["body"])
    body = f"""
<article>
<section class="page-head"><div class="wrap{' post-hero' if p.get('hero') else ' prose'}"><div>
  <a class="crumb" href="{url(lang, 'news')}">{e(T[lang]["all_news"])}</a>
  <time class="article-meta" datetime="{p["date"].isoformat()}">{fmt_date(lang, p["date"])}</time>
  {app_id(p, lang)}
  <h1>{e(c["title"])}</h1>
  <p class="lead">{e(c["lead"])}</p>
</div>{app_card(lang, MOTO_CARD if p.get('card') == 'motohodyny' else None) if p.get('hero') else ''}</div></section>
<div class="wrap"><div class="prose post-body">
  {paras}
  {'' if any(k == 'cta' for k, _ in c.get('blocks', [])) else social_list()}
</div></div>
</article>
"""
    return page(lang, "news", path, c["title"], c["summary"], body,
                url("uk" if lang == "en" else "en", p["slug"]), og_image=p.get("og", "/news-og.png"), og_type="article", extra_ld=ld)


def press(lang: str) -> str:
    c = {
        "en": dict(title="Press kit", desc="Press kit: logos, assets and facts about blumixy.",
                   lead="Logos, images and short facts for articles, posts and partner pages.",
                   facts_h="Quick facts", assets_h="Logos and images", boiler_h="About blumixy, in two sentences",
                   f=[("Focus", "AI integrations, software products, automation, mobile apps"),
                      ("Website", f'<a href="{DOMAIN}/">blumixy.store</a>'),
                      ("Email", f'<a href="mailto:{EMAIL}">{EMAIL}</a>')],
                   dl="Download", zip="Download the full press kit (ZIP)",
                   boiler="blumixy is a product studio designing and shipping AI-powered software and integrations. We combine clean design, pragmatic engineering and measurable outcomes, and make our own mobile apps."),
        "uk": dict(title="Пресматеріали", desc="Пресматеріали: логотипи, зображення та факти про blumixy.",
                   lead="Логотипи, зображення та короткі факти для статей, публікацій і сторінок партнерів.",
                   facts_h="Коротко", assets_h="Логотипи та зображення", boiler_h="Про blumixy у двох реченнях",
                   f=[("Напрями", "ШІ-інтеграції, програмні продукти, автоматизація, мобільні застосунки"),
                      ("Сайт", f'<a href="{DOMAIN}/">blumixy.store</a>'),
                      ("Пошта", f'<a href="mailto:{EMAIL}">{EMAIL}</a>')],
                   dl="Завантажити", zip="Завантажити всі пресматеріали (ZIP)",
                   boiler="blumixy — продуктова студія, що проєктує та запускає ПЗ зі ШІ та інтеграції. Поєднуємо чистий дизайн, прагматичну інженерію та вимірюваний результат, а також робимо власні мобільні застосунки."),
    }[lang]
    social = '<a href="{0}" rel="me noopener">{1}</a>'
    facts = "".join(f"<dt>{e(a)}</dt><dd>{b}</dd>" for a, b in c["f"])
    facts += f'<dt>{"Social" if lang == "en" else "Соцмережі"}</dt><dd>{", ".join(social.format(u, n) for n, u in SOCIAL)}</dd>'
    assets = [("logo.svg", "Logo (SVG)"), ("logo-1024.png", "Logo (PNG, 1024)"),
              ("app-icon-1024.png", "App icon (1024)"), ("social-avatar-1024.png", "Social avatar (1024)"),
              ("twitter-header-1500x500.png", "X header (1500×500)"), ("youtube-banner-2560x1440.png", "YouTube banner (2560×1440)")]
    if lang == "uk":
        names = ["Логотип (SVG)", "Логотип (PNG, 1024)", "Іконка (1024)", "Аватар для соцмереж (1024)",
                 "Обкладинка для X (1500×500)", "Банер для YouTube (2560×1440)"]
        assets = [(f, n) for (f, _), n in zip(assets, names)]
    figs = "".join(
        f'<li><figure><img src="/press/{f}" alt="{e(n)}" loading="lazy">'
        f'<figcaption><span>{e(n)}</span><a href="/press/{f}" download>{e(c["dl"])}</a></figcaption></figure></li>'
        for f, n in assets)
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>{e(c["title"])}</h1><p class="lead">{e(c["lead"])}</p>
  <div class="actions"><a class="btn primary" href="/press/Blumixy-PressKit.zip" download>{e(c["zip"])}</a></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><h2>{e(c["facts_h"])}</h2></div>
  <dl class="facts">{facts}</dl>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><h2>{e(c["assets_h"])}</h2></div>
  <ul class="assets">{figs}</ul>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><h2>{e(c["boiler_h"])}</h2></div>
  <p class="boiler">{e(c["boiler"])}</p>
</div></section>
"""
    return page(lang, "press", url(lang, "press"), c["title"], c["desc"], body, url("uk" if lang == "en" else "en", "press"))


def subscribe(lang: str) -> str:
    c = {
        "en": dict(title="Get updates", desc="Get product and release news from blumixy by email.",
                   lead="Leave your email to hear about releases and early access. We only write when there is something worth reading.",
                   label="Email address", btn="Subscribe",
                   note="We use your email only to send blumixy updates. Unsubscribe any time by replying “stop”."),
        "uk": dict(title="Отримувати новини", desc="Новини про продукти та релізи blumixy на пошту.",
                   lead="Залиште email, щоб дізнаватися про релізи та ранній доступ. Пишемо лише тоді, коли є що сказати.",
                   label="Електронна пошта", btn="Підписатися",
                   note="Використовуємо вашу пошту лише для новин blumixy. Відписатися можна будь-коли, відповівши «стоп»."),
    }[lang]
    if WEB3FORMS_KEY:
        ok_sub = "You’re subscribed. We’ll write when there’s news." if lang == "en" else "Ви підписані. Напишемо, коли буде новина."
        form = (f'<form class="form" {w3f_data(lang).replace(e(FORM_T[lang]["ok"]), e(ok_sub))}>'
                f'{w3f_hidden(f"blumixy.store: new subscriber ({lang})")}'
                f'<label for="em">{e(c["label"])}</label>'
                f'<input id="em" type="email" name="email" required autocomplete="email" placeholder="you@example.com">'
                f'<button class="btn primary" type="submit">{e(c["btn"])}</button><p class="note">{e(c["note"])}</p>'
                f'<p class="status" role="status" aria-live="polite"></p></form>{FORM_JS}')
    else:  # no form backend yet: open the visitor's mail app with a ready message
        form = (f'<form class="form" action="mailto:{EMAIL}" method="GET">'
                f'<input type="hidden" name="subject" value="Subscribe">'
                f'<button class="btn primary" type="submit">{e(c["btn"])}</button><p class="note">{e(c["note"])}</p></form>')
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>{e(c["title"])}</h1><p class="lead">{e(c["lead"])}</p>
  {form}
</div></section>
"""
    return page(lang, "subscribe", url(lang, "subscribe"), c["title"], c["desc"], body, url("uk" if lang == "en" else "en", "subscribe"))


LEGAL = {
    "privacy": {
        "en": ("Privacy policy", "How blumixy.store handles your data.", [
            ("What we collect", ["This website does not use cookies or ad trackers.",
                                 "We use Cloudflare Web Analytics to count visits. It does not use cookies and does not identify individual visitors.",
                                 "If you email us or subscribe to updates, we keep your email address and the messages you send.",
                                 "Messages from the contact and subscribe forms are delivered to our inbox by Web3Forms."]),
            ("How we use it", ["To reply to you and, if you subscribed, to send blumixy news.",
                               "We do not sell or share your data with third parties for marketing."]),
            ("Your choices", [f"Ask us to delete your messages or email address at any time: {EMAIL}."]),
        ]),
        "uk": ("Політика конфіденційності", "Як blumixy.store поводиться з вашими даними.", [
            ("Що ми збираємо", ["Сайт не використовує cookie та рекламні трекери.",
                                "Для підрахунку відвідувань ми використовуємо Cloudflare Web Analytics. Він не використовує cookie і не ідентифікує окремих відвідувачів.",
                                "Якщо ви пишете нам або підписуєтеся на новини, ми зберігаємо вашу адресу та листи.",
                                "Повідомлення з форм зворотного зв’язку та підписки доставляє нам сервіс Web3Forms."]),
            ("Як ми це використовуємо", ["Щоб відповісти вам, а якщо ви підписалися — щоб надсилати новини blumixy.",
                                         "Ми не продаємо і не передаємо ваші дані третім особам для маркетингу."]),
            ("Ваш вибір", [f"Ви можете будь-коли попросити видалити ваші листи чи адресу: {EMAIL}."]),
        ]),
    },
    "terms": {
        "en": ("Terms of use", "Terms of use for blumixy.store.", [
            ("Using this site", ["The content on this site is provided for general information about blumixy and its products.",
                                 "Logos and images from the press kit may be used to write about blumixy. Please don’t alter them."]),
            ("Projects and products", ["Client work is governed by a separate agreement for each project.",
                                       "Our apps have their own terms, shown in the respective app store."]),
            ("Contact", [f"Questions about these terms: {EMAIL}."]),
        ]),
        "uk": ("Умови використання", "Умови використання blumixy.store.", [
            ("Використання сайту", ["Матеріали сайту надано для загальної інформації про blumixy та її продукти.",
                                    "Логотипи та зображення з пресматеріалів можна використовувати в публікаціях про blumixy. Просимо не змінювати їх."]),
            ("Проєкти та продукти", ["Роботу для клієнтів регулює окрема угода для кожного проєкту.",
                                     "Наші застосунки мають власні умови, вказані у відповідних магазинах застосунків."]),
            ("Контакт", [f"Питання щодо цих умов: {EMAIL}."]),
        ]),
    },
}


# ---------- Застосунок «Рецепти»: політика конфіденційності і видалення акаунта (для Google Play) ----------
APP_EMAIL = "support@blumixy.store"
APP_LEGAL_DATE = date(2026, 12, 22)
APP_LEGAL_DATES = {"retsepty-privacy": date(2026, 12, 23), "motohodyny-privacy": date(2026, 12, 30), "motohodyny-terms": date(2026, 12, 29)}  # per-page dates; others use APP_LEGAL_DATE
APP_LEGAL = {
    "retsepty-privacy": {
        "en": ("Retsepty privacy policy", "What data the Retsepty recipe app collects, why, who processes it, and how to delete it.", [
            ("Who we are", [
                f"Retsepty (“Рецепти”) is an Android recipe app made by blumixy. Questions about your data: {APP_EMAIL}.",
            ]),
            ("What we collect", [
                "The name you type when you start (it can be any name). We don’t ask for an email, phone number or password. Your account is a random key stored on your phone, plus a recovery key shown in the app.",
                "What you add to the app: links to posts and videos, text you paste, photos of recipes and of dishes you cooked, the recipes themselves, notes, ratings, cooking history, weekly menu, shopping list and your categories.",
                "Family features: people in your family see the shared recipe book, menu and shopping list, who added or bought an item, who is “in the store” right now, and who cooked a dish.",
                "Technical data: request time and the network address your phone connects from, kept in server logs used only to fix errors. For up to a day the server also counts, in memory only, new accounts and wrong codes from one network address, to stop abuse.",
                "Reports: if you report a recipe, we get the reason, your comment and a copy of that recipe. We use them only to review the report and improve recipes.",
                "On your phone the app keeps a copy of your recipes, covers and shopping list so they work without internet, plus your settings.",
            ]),
            ("Who processes it", [
                "Our server stores your recipes, photos and lists. Traffic goes over an encrypted connection through Cloudflare.",
                "Anthropic (Claude API) turns posts, pages and photos into recipes. To do this we send Anthropic the text of the post or page, a transcript of the video’s audio, recipe photos you add, your shopping list items (to merge duplicates) the products you list in “What can I cook”, and, when you ask for an AI menu, the titles, categories and times of your recipes, the number of people and your wishes, including what you don’t eat. Under Anthropic’s commercial terms this data is not used to train models and is deleted within 30 days, unless it must be kept longer to enforce Anthropic’s usage policy or by law. Please don’t photograph documents or other personal information.",
                "YouTube links: Google (Gemini API) watches the public video and returns a text description of the recipe. We send Google only the link to the video, without your name or any account details.",
                "Audio from other videos is transcribed on our own server, without third-party services. It is downloaded only to read the recipe and is not kept.",
                "To find a cover photo, the dish name is sent to the open image catalogues Openverse and Wikimedia Commons.",
                "Voice commands in cooking mode (“next”, “back”) are recognised by your phone’s speech service (for example, Google). The app only receives the text and listens only after you tap the microphone.",
                "Daily backups of the server are kept for up to 30 days in Google Drive storage that only the developer can access.",
            ]),
            ("Ads", [
                "The free version shows ads from Google AdMob in the recipe and shopping lists. Premium has no ads, and the ad service isn’t started there.",
                "To show ads, limit repeats and prevent fraud, Google may process your device’s advertising ID, network address, approximate location based on it, device data and how you interact with ads. We don’t send Google your name, recipes, photos or lists for advertising. More: https://policies.google.com/technologies/partner-sites",
                "Where the law requires it, the app asks for your choice before loading ads, and you can change it in Family → Ad settings. You can reset or delete the advertising ID in your phone’s settings.",
            ]),
            ("What we don’t do", [
                "We don’t sell your data and don’t use separate analytics services.",
            ]),
            ("Permissions", [
                "Camera and photos — only when you choose to add a photo. Microphone — only for voice commands in cooking mode. Notifications and alarms — for cooking timers and family updates.",
            ]),
            ("How long we keep it, and deleting your account", [
                "We keep your data while your account exists. Reports are kept for up to 90 days and are deleted with your account.",
                "When someone adds a recipe from a public link, our server keeps the parsed recipe for up to 180 days so the same link doesn’t have to be parsed again. This copy has no name, family, notes or edits attached, so it isn’t linked to your account and isn’t removed with it. Recipes from your photos and text are never kept this way.",
                "Delete your account in the app: Family tab → Delete account. If you are the only person in your family, all recipes, photos, notes, menus, history and the shopping list are deleted immediately. If other people stay in your family, the shared book stays with them and your name is removed from history and lists.",
                "Without the app: email us — see the link “How to delete your account” below. Deleted data disappears from backups within 30 days.",
            ]),
            ("Children", [
                "Retsepty is not intended for children under 13 and we don’t knowingly collect their data.",
            ]),
            ("Changes", [
                "If this policy changes, we’ll update this page and the date above.",
            ]),
        ]),
        "uk": ("Політика конфіденційності «Рецептів»", "Які дані збирає застосунок «Рецепти», навіщо, хто їх обробляє і як їх видалити.", [
            ("Хто ми", [
                f"«Рецепти» (Retsepty) — застосунок для Android від blumixy. Питання щодо ваших даних: {APP_EMAIL}.",
            ]),
            ("Що ми збираємо", [
                "Ім’я, яке ви вводите на початку (можна будь-яке). Ми не просимо email, телефон чи пароль. Ваш акаунт — це випадковий ключ на телефоні та ключ відновлення, який показує застосунок.",
                "Те, що ви додаєте: посилання на дописи й відео, вставлений текст, фото рецептів і приготованих страв, самі рецепти, нотатки, оцінки, історію приготувань, меню на тиждень, список покупок і ваші категорії.",
                "Сім’я: учасники вашої сім’ї бачать спільну книгу рецептів, меню і список покупок, хто додав чи купив продукт, хто зараз «у магазині» і хто приготував страву.",
                "Технічні дані: час запиту і мережева адреса, з якої підключається телефон, — у журналах сервера лише для пошуку помилок. Щоб зупинити зловживання, сервер також до доби рахує, лише в пам’яті, нові акаунти й неправильні коди з однієї мережевої адреси.",
                "Скарги: якщо ви скаржитеся на рецепт, ми отримуємо причину, ваш коментар і копію цього рецепта. Використовуємо їх лише щоб розглянути скаргу і покращити рецепти.",
                "На телефоні застосунок зберігає копію рецептів, обкладинок і списку покупок, щоб вони працювали без інтернету, та ваші налаштування.",
            ]),
            ("Хто обробляє дані", [
                "Наш сервер зберігає рецепти, фото і списки. Дані передаються зашифрованим з’єднанням через Cloudflare.",
                "Anthropic (Claude API) перетворює дописи, сторінки і фото на рецепти. Для цього ми передаємо Anthropic текст допису чи сторінки, розшифровку звуку з відео, фото рецептів, які ви додаєте, продукти зі списку покупок (щоб об’єднати однакові), продукти, які ви вписуєте в «Що приготувати», а коли ви просите меню від ШІ — назви, категорії й час приготування ваших рецептів, кількість людей і ваші побажання, зокрема чого ви не їсте. За комерційними умовами Anthropic ці дані не використовуються для навчання моделей і видаляються протягом 30 днів, крім випадків, коли їх треба зберегти довше через порушення правил використання або вимоги закону. Будь ласка, не фотографуйте документи чи іншу особисту інформацію.",
                "Посилання на YouTube: публічне відео переглядає Google (Gemini API) і повертає текстовий опис рецепта. Ми передаємо Google лише посилання на відео, без вашого імені та даних акаунта.",
                "Звук з інших відео розпізнається на нашому сервері, без сторонніх сервісів. Він завантажується лише щоб прочитати рецепт і не зберігається.",
                "Щоб знайти фото для обкладинки, назва страви надсилається у відкриті каталоги зображень Openverse і Wikimedia Commons.",
                "Голосові команди в режимі готування («далі», «назад») розпізнає служба мовлення вашого телефона (наприклад, Google). Застосунок отримує лише текст і слухає тільки після натискання на мікрофон.",
                "Щоденні резервні копії сервера зберігаються до 30 днів у сховищі Google Drive, доступ до якого має лише розробник.",
            ]),
            ("Реклама", [
                "У безкоштовній версії є реклама Google AdMob: у списку рецептів і в покупках. У преміумі реклами немає, і рекламний сервіс там не запускається.",
                "Щоб показувати рекламу, обмежувати повтори й запобігати шахрайству, Google може обробляти рекламний ідентифікатор телефона, мережеву адресу, приблизне місце за нею, дані про пристрій і вашу взаємодію з рекламою. Ми не передаємо Google для реклами ваше ім’я, рецепти, фото чи списки. Докладніше: https://policies.google.com/technologies/partner-sites",
                "Там, де цього вимагає закон, застосунок питає ваш вибір до завантаження реклами. Змінити його можна у «Сім’я» → «Налаштування реклами». Скинути або видалити рекламний ідентифікатор можна в налаштуваннях телефона.",
            ]),
            ("Чого ми не робимо", [
                "Ми не продаємо ваші дані й не використовуємо окремих сервісів аналітики.",
            ]),
            ("Дозволи", [
                "Камера і фото — лише коли ви самі додаєте фото. Мікрофон — лише для голосових команд у режимі готування. Сповіщення і будильники — для таймерів готування і новин від сім’ї.",
            ]),
            ("Скільки зберігаємо і як видалити акаунт", [
                "Ми зберігаємо дані, поки існує ваш акаунт. Скарги зберігаються до 90 днів і видаляються разом з акаунтом.",
                "Коли хтось додає рецепт із публічного посилання, сервер зберігає розібраний рецепт до 180 днів, щоб не розбирати те саме посилання знову. У цій копії немає імені, сім’ї, нотаток чи правок, тож вона не пов’язана з вашим акаунтом і не видаляється разом із ним. Рецепти з ваших фото й тексту так не зберігаються.",
                "Видалити акаунт у застосунку: вкладка «Сім’я» → «Видалити акаунт». Якщо ви єдиний у своїй сім’ї, одразу видаляються всі рецепти, фото, нотатки, меню, історія і список покупок. Якщо в сім’ї лишаються інші, спільна книга лишається їм, а ваше ім’я зникає з історії та списків.",
                "Без застосунку: напишіть нам — дивіться посилання «Як видалити акаунт» нижче. З резервних копій видалені дані зникають протягом 30 днів.",
            ]),
            ("Діти", [
                "«Рецепти» не призначені для дітей до 13 років, і ми свідомо не збираємо їхні дані.",
            ]),
            ("Зміни", [
                "Якщо політика зміниться, ми оновимо цю сторінку і дату вгорі.",
            ]),
        ]),
    },
    "retsepty-delete": {
        "en": ("Delete your Retsepty account", "How to delete your Retsepty account and data, in the app or by email.", [
            ("In the app (fastest)", [
                "Open Retsepty → Family tab → Delete account → Delete forever.",
                "If you are the only person in your family, everything is deleted immediately: recipes, photos, notes, ratings, cooking history, menu, shopping list and categories.",
                "If other people stay in your family, your account is deleted and your name is removed from history and lists. The shared recipe book, menu and list stay with the other members.",
            ]),
            ("Without the app", [
                f"Email {APP_EMAIL} with the subject “Delete Retsepty account”. Include the name shown in the app and your family code (Family tab), so we can find the account.",
                "We delete the account within 7 days and confirm by email. The same rules apply as in the app.",
            ]),
            ("What may remain", [
                "Server backups are kept for up to 30 days, after which the deleted data is gone from them too.",
                "Recipes parsed from public links stay on the server for up to 180 days without any name, family, notes or edits, so the same link isn’t parsed twice.",
                "Data sent to Anthropic to read a recipe is deleted by Anthropic within 30 days, unless it must be kept longer to enforce its usage policy or by law.",
            ]),
        ]),
        "uk": ("Видалення акаунта «Рецептів»", "Як видалити акаунт і дані застосунку «Рецепти» — у застосунку або листом.", [
            ("У застосунку (найшвидше)", [
                "Відкрийте «Рецепти» → вкладка «Сім’я» → «Видалити акаунт» → «Видалити назавжди».",
                "Якщо ви єдиний у своїй сім’ї, одразу видаляється все: рецепти, фото, нотатки, оцінки, історія приготувань, меню, список покупок і категорії.",
                "Якщо в сім’ї лишаються інші, видаляється ваш акаунт, а ваше ім’я зникає з історії та списків. Спільна книга рецептів, меню і список лишаються іншим учасникам.",
            ]),
            ("Без застосунку", [
                f"Напишіть на {APP_EMAIL} з темою «Видалити акаунт Рецептів». Вкажіть ім’я, яке показує застосунок, і код сім’ї (вкладка «Сім’я»), щоб ми знайшли акаунт.",
                "Ми видалимо акаунт протягом 7 днів і підтвердимо листом. Діють ті самі правила, що й у застосунку.",
            ]),
            ("Що може залишитися", [
                "Резервні копії сервера зберігаються до 30 днів, після чого видалених даних немає і в них.",
                "Рецепти, розібрані з публічних посилань, лишаються на сервері до 180 днів без імені, сім’ї, нотаток і правок, щоб не розбирати те саме посилання двічі.",
                "Дані, які передавалися Anthropic для розбору рецепта, Anthropic видаляє протягом 30 днів, крім випадків, коли їх треба зберегти довше через порушення правил використання або вимоги закону.",
            ]),
        ]),
    },
}


# Сторінка застосунку: опис, а нижче документи. Адреси документів вказані в Google Play — не змінювати.
RETSEPTY = {
    "en": dict(
        name="Retsepty", status="Coming soon to Android",
        desc="Retsepty is a recipe book for Android that fills itself: recipes from links and photos, a weekly menu and a shared shopping list.",
        lead="A recipe book that fills itself. Send a link or a photo, and get a recipe with ingredients, steps and a shopping list.",
        feats_h="What it does",
        feats=[
            ("ai", "Recipes from links and photos", ["TikTok, Instagram, YouTube, Threads and cooking sites", "Photos of cookbook pages and handwritten recipes", "Ideas for what to cook from what you have at home"]),
            ("ux", "Clear quantities", ["Grams with spoons next to them, plus a measuring calculator", "Servings recalculate, even from the amount of a product you have"]),
            ("software", "Menu and shopping", ["A weekly menu that turns into one shopping list", "Premium: AI puts the week’s menu together from your book", "One recipe book and list for the whole family"]),
            ("kitchen", "In the kitchen", ["Cooking mode with timers and voice commands", "Saved recipes open without internet"]),
        ],
        docs_h="Privacy and your data", docs_p="Short version here, full documents one tap away.",
        priv_h="Privacy policy",
        priv=["No email, phone number or password: just a name, and it can be any name.", "Post texts, recipe photos and product lists are sent to Anthropic (Claude) to read recipes and tidy the shopping list.", "The free version has Google AdMob ads. Premium has no ads. We don’t sell your data."],
        priv_b="Read the privacy policy",
        del_h="Delete your account",
        dele=["In the app: Family tab → Delete account.", f"Without the app: email {APP_EMAIL}.", "If you are the only person in your family, all recipes and photos are deleted too. Otherwise the shared book stays with the others."],
        del_b="How to delete your account"),
    "uk": dict(
        name="Рецепти", status="Незабаром на Android",
        desc="«Рецепти» — книга рецептів для Android, яка наповнюється сама: рецепти з посилань і фото, меню на тиждень і спільний список покупок.",
        lead="Книга рецептів, яка наповнюється сама. Надішліть посилання або фото й отримайте рецепт з інгредієнтами, кроками та списком покупок.",
        feats_h="Що вміє",
        feats=[
            ("ai", "Рецепти з посилань і фото", ["TikTok, Instagram, YouTube, Threads і кулінарні сайти", "Фото сторінок з книг і рукописних рецептів", "Ідеї, що приготувати з того, що є вдома"]),
            ("ux", "Зрозумілі кількості", ["Біля грамів показано ложки, є мірний калькулятор", "Порції перераховуються, навіть від кількості продукту, яка у вас є"]),
            ("software", "Меню і покупки", ["Меню на тиждень перетворюється на один список покупок", "Преміум: ШІ сам складає меню на тиждень з вашої книги", "Одна книга рецептів і один список на всю сім’ю"]),
            ("kitchen", "На кухні", ["Режим готування з таймерами й голосовими командами", "Збережені рецепти відкриваються без інтернету"]),
        ],
        docs_h="Конфіденційність і ваші дані", docs_p="Тут коротко, а повні документи відкриваються одним натиском.",
        priv_h="Політика конфіденційності",
        priv=["Без email, телефону й пароля: потрібне лише ім’я, і воно може бути будь-яким.", "Тексти дописів, фото рецептів і списки продуктів передаються Anthropic (Claude), щоб розібрати рецепт і впорядкувати покупки.", "У безкоштовній версії є реклама Google AdMob, у преміумі її немає. Ми не продаємо ваші дані."],
        priv_b="Читати політику",
        del_h="Видалення акаунта",
        dele=["У застосунку: вкладка «Сім’я» → «Видалити акаунт».", f"Без застосунку: лист на {APP_EMAIL}.", "Якщо ви єдиний у своїй сім’ї, видаляються й усі рецепти та фото. Інакше спільна книга лишається іншим."],
        del_b="Як видалити акаунт"),
}
APPS_T = {
    "en": dict(title="Apps", desc="Mobile apps by blumixy.", lead="Mobile apps we make ourselves."),
    "uk": dict(title="Застосунки", desc="Мобільні застосунки від blumixy.", lead="Мобільні застосунки, які ми робимо самі."),
}


def apps(lang: str) -> str:
    c, r, m, k = APPS_T[lang], RETSEPTY[lang], MOTOHODYNY[lang], KHVOSTY[lang]
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>{e(c["title"])}</h1><p class="lead">{e(c["lead"])}</p>
</div></section>
<section style="padding-bottom:clamp(56px,8vw,104px)"><div class="wrap"><ul class="applist">
  <li><a href="{url(lang, 'retsepty')}"><img src="/assets/apps/retsepty-icon-192.png" alt="" width="88" height="88">
  <div><h2>{e(r["name"])}</h2><p>{e(r["lead"])}</p></div><span class="when">{e(r["status"])}</span></a></li>
  <li><a href="{url(lang, 'motohodyny')}"><img src="/assets/apps/motohodyny-icon-192.png" alt="" width="88" height="88">
  <div><h2>{e(m["name"])}</h2><p>{e(m["lead"])}</p></div><span class="when">{e(m["status"])}</span></a></li>
  <li><a href="{url(lang, 'khvosty')}"><img src="/assets/apps/khvosty-icon-192.png" alt="" width="88" height="88">
  <div><h2>{e(k["name"])}</h2><p>{e(k["lead"])}</p></div><span class="when">{e(k["status"])}</span></a></li>
</ul></div></section>
"""
    return page(lang, "apps", url(lang, "apps"), c["title"], c["desc"], body, url("uk" if lang == "en" else "en", "apps"))


def retsepty(lang: str) -> str:
    c = RETSEPTY[lang]

    def doc(h: str, items: list, b: str, key: str) -> str:
        li = "".join(f"<li>{e(i)}</li>" for i in items)
        return f'<article><h3>{e(h)}</h3><ul>{li}</ul><a class="btn" href="{url(lang, key)}">{e(b)}</a></article>'

    body = f"""
<section class="page-head"><div class="wrap post-hero"><div>
  <a class="crumb" href="{url(lang, 'apps')}">← {e(APPS_T[lang]["title"])}</a>
  <div class="app-id app-top"><img src="/assets/apps/retsepty-icon-192.png" alt="" width="64" height="64"><div><span class="when">{e(c["status"])}</span></div></div>
  <h1>{e(c["name"])}</h1><p class="lead">{e(c["lead"])}</p>
</div>{app_card(lang)}</div></section>
<section class="section"><div class="wrap"><div class="prose">
  <h2 style="margin-top:0">{e(c["feats_h"])}</h2>{render_blocks([("featurelist", c["feats"])])}
</div></div></section>
<section class="section" id="privacy"><div class="wrap">
  <div class="section-head"><h2>{e(c["docs_h"])}</h2><p>{e(c["docs_p"])}</p></div>
  <div class="docs">{doc(c["priv_h"], c["priv"], c["priv_b"], "retsepty-privacy")}{doc(c["del_h"], c["dele"], c["del_b"], "retsepty-delete")}</div>
</div></section>
"""
    return page(lang, "apps", url(lang, "retsepty"), c["name"], c["desc"], body, url("uk" if lang == "en" else "en", "retsepty"))


# ---------- Застосунок «Мотогодини»: сторінка ----------
MOTOHODYNY = {
    "en": dict(
        name="Engine Hours", status="Coming soon to Android",
        desc="Engine Hours is an Android app for generators, tillers, mowers and any other machine with an engine: it counts run hours and reminds you about oil, filters and spark plugs.",
        lead="For generators, tillers, mowers, tractors and other machines. Counts how long each one has run and reminds you when it’s time to change the oil, filters or spark plug.",
        feats_h="What it does",
        feats=[
            ("ai", "Run hours", ["A Start / Stop timer, with a running counter in your notifications", "Forgot to start it? Add the time by hand or fix a run later", "A reminder if you forget to stop the timer"]),
            ("ux", "Service on time", ["Oil, air and fuel filters, spark plug and your own tasks", "Enter how many hours are left until the next service, and the app counts from there", "Alerts when a service is coming up and when it’s due, by hours or by date"]),
            ("software", "Any number of machines", ["Each one has its own icon colour, schedule and service history", "Statistics for the week, month, year and all time"]),
            ("kitchen", "Your data stays with you", ["No sign-up and no server: everything is kept on your phone", "Save a backup file to Google Drive, Telegram or email"]),
        ],
        docs_h="Privacy and terms", docs_p="Short version here, full documents one tap away.",
        priv_h="Privacy policy",
        priv=["The app stores only what you enter, on your phone. If Google Backup is on, there is also a copy in your Google account.", "No name, email, phone number or location.", "The free version has Google AdMob ads. Pro has no ads. We don’t sell your data."],
        priv_b="Read the privacy policy",
        terms_h="Terms of use",
        terms=["Reminders are a helper: take service intervals from your machine’s manual.", "We have no copy of your data, so save a backup from time to time."],
        terms_b="Read the terms"),
    "uk": dict(
        name="Мотогодини", status="Незабаром на Android",
        desc="«Мотогодини» — застосунок для Android для генераторів, мотоблоків, газонокосарок та іншої техніки з двигуном: рахує мотогодини й нагадує про мастило, фільтри та свічку.",
        lead="Для генератора, мотоблока, газонокосарки, трактора та іншої техніки. Рахує, скільки вона відпрацювала, і нагадує, коли час міняти мастило, фільтри чи свічку.",
        feats_h="Що вміє",
        feats=[
            ("ai", "Облік мотогодин", ["Таймер «Старт / Стоп» із лічильником у сповіщеннях", "Забули запустити таймер? Додайте час вручну або виправте запуск пізніше", "Нагадування, якщо забули зупинити таймер"]),
            ("ux", "Обслуговування вчасно", ["Мастило, повітряний і паливний фільтри, свічка та ваші власні роботи", "Вкажіть, скільки годин лишилося до найближчої заміни, і застосунок рахуватиме далі сам", "Сповіщення, коли заміна вже скоро і коли пора: за годинами або за датою"]),
            ("software", "Будь-яка кількість техніки", ["У кожної одиниці свій колір іконки, регламент та історія робіт", "Статистика за тиждень, місяць, рік і весь час"]),
            ("kitchen", "Дані лишаються у вас", ["Без реєстрації та сервера: усе зберігається на вашому телефоні", "Резервну копію можна зберегти файлом на Google Диск, у Telegram чи на пошту"]),
        ],
        docs_h="Конфіденційність та умови", docs_p="Тут коротко, а повні документи відкриваються одним натиском.",
        priv_h="Політика конфіденційності",
        priv=["Застосунок зберігає на телефоні лише те, що ви вводите самі. Якщо увімкнено «Резервне копіювання Google», копія є і у вашому Google-акаунті.", "Без імені, email, номера телефону й геолокації.", "У безкоштовній версії є реклама Google AdMob, у Pro її немає. Ми не продаємо ваші дані."],
        priv_b="Читати політику",
        terms_h="Умови користування",
        terms=["Нагадування — це підказка: інтервали беріть з інструкції до вашої техніки.", "Копії ваших даних у нас немає, тож час від часу зберігайте резервну копію."],
        terms_b="Читати умови"),
}


def motohodyny(lang: str) -> str:
    c = MOTOHODYNY[lang]

    def doc(k: str, key: str) -> str:
        li = "".join(f"<li>{e(i)}</li>" for i in c[k])
        return f'<article><h3>{e(c[k + "_h"])}</h3><ul>{li}</ul><a class="btn" href="{url(lang, key)}">{e(c[k + "_b"])}</a></article>'

    body = f"""
<section class="page-head"><div class="wrap post-hero"><div>
  <a class="crumb" href="{url(lang, 'apps')}">← {e(APPS_T[lang]["title"])}</a>
  <div class="app-id app-top"><img src="/assets/apps/motohodyny-icon-192.png" alt="" width="64" height="64"><div><span class="when">{e(c["status"])}</span></div></div>
  <h1>{e(c["name"])}</h1><p class="lead">{e(c["lead"])}</p>
</div>{app_card(lang, MOTO_CARD)}</div></section>
<section class="section"><div class="wrap"><div class="prose">
  <h2 style="margin-top:0">{e(c["feats_h"])}</h2>{render_blocks([("featurelist", c["feats"])])}
</div></div></section>
<section class="section" id="privacy"><div class="wrap">
  <div class="section-head"><h2>{e(c["docs_h"])}</h2><p>{e(c["docs_p"])}</p></div>
  <div class="docs">{doc("priv", "motohodyny-privacy")}{doc("terms", "motohodyny-terms")}</div>
</div></section>
"""
    return page(lang, "apps", url(lang, "motohodyny"), c["name"], c["desc"], body, url("uk" if lang == "en" else "en", "motohodyny"))


# ---------- Застосунок «Мотогодини»: політика конфіденційності (для Google Play) ----------
APP_LEGAL["motohodyny-privacy"] = {
    "en": ("Engine Hours privacy policy", "Engine Hours (Мотогодини) keeps your data on your phone. What it stores and how to delete it.", [
        ("Who we are", [
            f"Engine Hours (“Мотогодини”) is an Android app made by blumixy for tracking the run hours of machines and service reminders. Questions: {APP_EMAIL}.",
        ]),
        ("What the app stores", [
            "Only what you enter: your machines (name, model, icon, colour, tank size and fuel use), run times, service schedules and service history, refuels, costs and notes, what to buy for a service (brand, part number, price), photos you add, and your settings.",
            "Photos are optional. The app gets only the photo you take or pick yourself, and keeps a copy of it on your phone. The copy is saved without hidden photo data such as the place it was taken or the phone model (since version 1.3).",
            "This data is stored on your phone. We have no server for this app and don’t receive your data.",
            "We don’t ask for your name, email, phone number or location, and there is no sign-up.",
        ]),
        ("Backups", [
            "If Google Backup is turned on in your phone’s settings, Android saves a copy of the app’s data to your Google account and can move it to a new phone. This is managed by Android and Google, not by us, and you can turn it off in the phone’s settings.",
            "You can also save a backup file yourself and send it wherever you choose (for example, Google Drive, Telegram or email) through the Share menu, or copy it to the clipboard. The file also contains the photos you added; the clipboard copy does not. The file goes only where you send it.",
        ]),
        ("Reports and QR stickers", [
            "PDF and Excel reports and stickers are made on your phone. A file goes only where you send it, and you choose whether a report shows costs.",
            "The QR code on a sticker holds a link to our site with a random machine code, without the name or any other data. The code comes after the # sign, so the browser doesn’t send it to our site, and the page has no analytics. The machine opens only on a phone that has it in the app.",
        ]),
        ("Ads", [
            "The free version shows ads from Google AdMob in the machine list, below the run history and at the end of the statistics. Pro has no ads.",
            "To show ads, limit repeats and prevent fraud, Google may process your device’s advertising ID, network address, approximate location based on it, device data and how you interact with ads. We don’t send Google your machines, run times, service history, costs or photos for advertising. More: https://policies.google.com/technologies/partner-sites",
            "Where the law requires it, the app asks for your choice before loading ads, and you can change it in Settings → Ad settings. You can reset or delete the advertising ID in your phone’s settings.",
        ]),
        ("What we don’t do", [
            "We don’t sell your data and don’t use separate analytics services.",
        ]),
        ("Permissions", [
            "Notifications: to show the running timer and remind you about service. Run at startup: to restore scheduled reminders after the phone restarts. Vibration: for reminders. Internet and advertising ID: only for ads. The app doesn’t ask for access to your camera or gallery: photos are taken in your phone’s camera app and picked in the system photo picker.",
        ]),
        ("Deleting your data", [
            "Delete a machine in the app to remove it and all its history, or uninstall the app to remove all its data from the phone. You can also delete a single run, cost or photo; the app’s copy of a photo is erased from the phone the next time the app starts. The original in your gallery stays. Copies in your Google backup or in files you saved are deleted from there by you.",
        ]),
        ("Children", [
            "Engine Hours is not intended for children under 13.",
        ]),
        ("Changes", [
            "If this policy changes, we’ll update this page and the date above.",
        ]),
    ]),
    "uk": ("Політика конфіденційності «Мотогодин»", "«Мотогодини» зберігають ваші дані на телефоні. Що саме зберігається і як це видалити.", [
        ("Хто ми", [
            f"«Мотогодини» (Engine Hours) — застосунок для Android від blumixy для обліку мотогодин техніки й нагадувань про обслуговування. Питання: {APP_EMAIL}.",
        ]),
        ("Що зберігає застосунок", [
            "Лише те, що ви вводите самі: ваша техніка (назва, модель, іконка, колір, об’єм бака й витрата пального), час роботи, регламенти й історія обслуговування, заправки, витрати та примітки, що купувати для обслуговування (марка, артикул, ціна), додані вами фото, а також налаштування.",
            "Фото додавати необов’язково. Застосунок отримує лише те фото, яке ви самі зняли чи вибрали, і зберігає його копію на телефоні. Копія зберігається без прихованих даних знімка, як-от місце зйомки чи модель телефона (починаючи з версії 1.3).",
            "Ці дані зберігаються на вашому телефоні. Сервера для цього застосунку в нас немає, і ваші дані до нас не потрапляють.",
            "Ми не просимо ім’я, email, телефон чи геолокацію, реєстрації немає.",
        ]),
        ("Резервні копії", [
            "Якщо в налаштуваннях телефона увімкнено «Резервне копіювання Google», Android зберігає копію даних застосунку у вашому Google-акаунті й може перенести її на новий телефон. Цим керують Android і Google, а не ми, і вимкнути це можна в налаштуваннях телефона.",
            "Ви також можете самі зберегти файл резервної копії й надіслати його куди захочете (наприклад, на Google Диск, у Telegram чи на пошту) через меню «Поділитися» або скопіювати в буфер обміну. У файлі є й додані вами фото, а в копії для буфера обміну їх немає. Файл потрапляє лише туди, куди ви його надішлете.",
        ]),
        ("Звіти й QR-наклейки", [
            "Звіти PDF та Excel і наклейки створюються на вашому телефоні. Файл потрапляє лише туди, куди ви його надішлете, а чи показувати у звіті витрати, вирішуєте ви.",
            "QR-код на наклейці містить посилання на наш сайт із випадковим кодом техніки, без назви та інших даних. Код стоїть після знака #, тож браузер не надсилає його на сайт, а аналітики на цій сторінці немає. Техніка відкриється лише на телефоні, де вона є в застосунку.",
        ]),
        ("Реклама", [
            "У безкоштовній версії є реклама Google AdMob: у списку техніки, під історією запусків і в кінці статистики. У Pro реклами немає.",
            "Щоб показувати рекламу, обмежувати повтори й запобігати шахрайству, Google може обробляти рекламний ідентифікатор телефона, мережеву адресу, приблизне місце за нею, дані про пристрій і вашу взаємодію з рекламою. Ми не передаємо Google для реклами вашу техніку, час роботи, історію обслуговування, витрати чи фото. Докладніше: https://policies.google.com/technologies/partner-sites",
            "Там, де цього вимагає закон, застосунок питає ваш вибір до завантаження реклами. Змінити його можна в «Налаштування» → «Налаштування реклами». Скинути або видалити рекламний ідентифікатор можна в налаштуваннях телефона.",
        ]),
        ("Чого ми не робимо", [
            "Ми не продаємо ваші дані й не використовуємо окремих сервісів аналітики.",
        ]),
        ("Дозволи", [
            "Сповіщення — щоб показувати таймер роботи й нагадувати про обслуговування. Запуск після увімкнення телефона — щоб відновити заплановані нагадування після перезавантаження. Вібрація — для нагадувань. Інтернет і рекламний ідентифікатор — лише для реклами. Доступу до камери чи галереї застосунок не просить: фото знімає камера телефона, а вибираєте ви його в системному вікні.",
        ]),
        ("Як видалити дані", [
            "Видаліть техніку в застосунку, щоб прибрати її разом з усією історією, або видаліть застосунок, щоб стерти всі його дані з телефона. Можна видалити й окремий запуск, витрату чи фото; копія фото в застосунку зникає з телефона під час наступного запуску застосунку. Оригінал у вашій галереї лишається. Копії у вашому Google-акаунті чи у збережених файлах ви видаляєте там самі.",
        ]),
        ("Діти", [
            "«Мотогодини» не призначені для дітей до 13 років.",
        ]),
        ("Зміни", [
            "Якщо політика зміниться, ми оновимо цю сторінку і дату вгорі.",
        ]),
    ]),
}


APP_LEGAL["motohodyny-terms"] = {
    "en": ("Engine Hours terms of use", "Terms of use for the Engine Hours (Мотогодини) app.", [
        ("About these terms", [
            f"Engine Hours (“Мотогодини”) is an Android app made by blumixy. By using the app you agree to these terms. Questions: {APP_EMAIL}.",
        ]),
        ("What the app is for", [
            "The app helps you track how long your machines have run and reminds you about service. It works only with what you enter: it is not connected to the machine and does not check its condition.",
        ]),
        ("Reminders are a helper, not a manual", [
            "Take service intervals, oil grades and safety rules from your machine’s manual. If the app and the manual differ, follow the manual.",
            "A reminder can be late or not appear at all, for example if notifications are turned off, the phone is off or the system limits the app to save battery. Don’t rely on the app alone for service that matters.",
        ]),
        ("Your data and backups", [
            "Your data is stored on your phone. We have no copy of it and can’t restore it, so save a backup file from time to time.",
            "How data is handled is described in the privacy policy, linked below.",
        ]),
        ("Using the app", [
            "You may use the app for your own needs and at work, and add any number of machines.",
            "The free version is supported by ads. Pro is a one-time purchase through Google Play that removes them; the price is shown before you buy.",
            "Please don’t resell the app, pass it off as your own or publish modified copies of it.",
        ]),
        ("Responsibility", [
            "We try to keep the app accurate and reliable, but we provide it as is and can’t promise it will work without errors.",
            "As far as the law allows, we are not responsible for machine breakdowns, lost data or other losses connected with using the app. This does not limit the rights the law gives you as a consumer.",
        ]),
        ("Changes", [
            "We may update the app and these terms. When the terms change, we’ll update this page and the date above.",
        ]),
    ]),
    "uk": ("Умови користування «Мотогодинами»", "Умови користування застосунком «Мотогодини».", [
        ("Про ці умови", [
            f"«Мотогодини» (Engine Hours) — застосунок для Android від blumixy. Користуючись ним, ви погоджуєтеся з цими умовами. Питання: {APP_EMAIL}.",
        ]),
        ("Для чого застосунок", [
            "Застосунок допомагає рахувати, скільки відпрацювала ваша техніка, і нагадує про обслуговування. Він працює лише з тим, що ви вводите: до техніки не підключається і її стан не перевіряє.",
        ]),
        ("Нагадування не замінюють інструкцію", [
            "Інтервали обслуговування, марку мастила й правила безпеки беріть з інструкції до вашої техніки. Якщо застосунок та інструкція розходяться, дотримуйтеся інструкції.",
            "Нагадування може запізнитися або не прийти зовсім: наприклад, якщо сповіщення вимкнені, телефон вимкнений або система обмежує застосунок, щоб заощадити заряд. Не покладайтеся лише на застосунок, коли обслуговування важливе.",
        ]),
        ("Ваші дані й резервні копії", [
            "Дані зберігаються на вашому телефоні. У нас немає їхньої копії, і відновити їх ми не зможемо, тому час від часу зберігайте резервну копію у файл.",
            "Як обробляються дані, описано в політиці конфіденційності, посилання на неї нижче.",
        ]),
        ("Користування застосунком", [
            "Застосунком можна користуватися для власних потреб і на роботі. Можна додати будь-яку кількість техніки.",
            "Безкоштовна версія містить рекламу. Pro — разова покупка через Google Play, яка її прибирає; ціну видно до оплати.",
            "Просимо не перепродавати застосунок, не видавати його за свій і не поширювати змінені копії.",
        ]),
        ("Відповідальність", [
            "Ми намагаємося, щоб застосунок працював точно й надійно, але надаємо його «як є» і не можемо обіцяти роботу без помилок.",
            "Наскільки це дозволяє закон, ми не відповідаємо за поломки техніки, втрату даних чи інші збитки, пов’язані з користуванням застосунком. Це не обмежує прав, які закон дає вам як споживачу.",
        ]),
        ("Зміни", [
            "Ми можемо оновлювати застосунок і ці умови. Якщо умови зміняться, ми оновимо цю сторінку і дату вгорі.",
        ]),
    ]),
}


# ---------- «Хвости»: тексти документів спільні із застосунком (репозиторій khvosty, tools/khvosty_legal.py).
# Адреси документів вказуються в Google Play — не змінювати.
APP_LEGAL.update(khvosty_legal.LEGAL)
APP_LEGAL_DATES.update({k: khvosty_legal.DATE for k in khvosty_legal.LEGAL})

KHVOSTY = {
    "en": dict(
        name="Khvosty", status="Coming soon to Android",
        desc="Khvosty is an Android app where pet owners meet through their pets: nearby friends, walks, dog walking and lost-pet alerts.",
        lead="An app where pet owners meet through their pets. Find friends nearby, go for a walk together and help each other.",
        feats_h="What it does",
        feats=[
            ("ux", "Meet through pets", ["See owners nearby on the map, at an approximate distance", "Say “Hi”: a chat opens only when both people do", "Share photos and 24-hour stories"]),
            ("software", "Walks and dog walking", ["Group walks and your own walk tracker", "Find a dog walker by reviews and watch the walk live on the map"]),
            ("kitchen", "Care", ["Lost-pet alerts for people nearby", "Pet-friendly places added by owners", "Medical card and health reminders that only you can see"]),
        ],
        docs_h="Safety, privacy and your data", docs_p="The full documents are one tap away."),
    "uk": dict(
        name="Хвости", status="Незабаром на Android",
        desc="«Хвости» — застосунок для Android, у якому власники тварин знайомляться через улюбленців: друзі поруч, прогулянки, вигул і тривоги про загублених тварин.",
        lead="Застосунок, у якому власники тварин знайомляться через своїх улюбленців. Знаходьте друзів поруч, гуляйте разом і допомагайте одне одному.",
        feats_h="Що вміє",
        feats=[
            ("ux", "Знайомства через тварин", ["Власники поруч на мапі, з приблизною відстанню", "«Привіт»: чат відкривається, лише коли привіталися обоє", "Фото й історії на 24 години"]),
            ("software", "Прогулянки й вигул", ["Спільні прогулянки і власний трекер", "Вигульник за відгуками і прогулянка наживо на мапі"]),
            ("kitchen", "Турбота", ["Тривога про загублену тварину для людей поруч", "Місця, куди можна з тваринами, які додають самі власники", "Медична картка й нагадування про здоров’я, які бачите лише ви"]),
        ],
        docs_h="Безпека, конфіденційність і ваші дані", docs_p="Повні документи відкриваються одним натиском."),
}


def khvosty(lang: str) -> str:
    c = KHVOSTY[lang]
    docs = "".join(f'<article><h3>{e(t)}</h3><ul><li>{e(d)}</li></ul><a class="btn" href="{url(lang, k)}">{e("Read" if lang == "en" else "Читати")}</a></article>'
                   for k in khvosty_legal.LEGAL for t, d, _ in [APP_LEGAL[k][lang]])
    body = f"""
<section class="page-head"><div class="wrap"><div>
  <a class="crumb" href="{url(lang, 'apps')}">← {e(APPS_T[lang]["title"])}</a>
  <div class="app-id app-top"><img src="/assets/apps/khvosty-icon-192.png" alt="" width="64" height="64"><div><span class="when">{e(c["status"])}</span></div></div>
  <h1>{e(c["name"])}</h1><p class="lead">{e(c["lead"])}</p>
</div></div></section>
<section class="section"><div class="wrap"><div class="prose">
  <h2 style="margin-top:0">{e(c["feats_h"])}</h2>{render_blocks([("featurelist", c["feats"])])}
</div></div></section>
<section class="section" id="privacy"><div class="wrap">
  <div class="section-head"><h2>{e(c["docs_h"])}</h2><p>{e(c["docs_p"])}</p></div>
  <div class="docs">{docs}</div>
</div></section>
"""
    return page(lang, "apps", url(lang, "khvosty"), c["name"], c["desc"], body, url("uk" if lang == "en" else "en", "khvosty"))


def app_legal(lang: str, key: str) -> str:
    title, desc, sections = APP_LEGAL[key][lang]
    upd = ("Last updated: " if lang == "en" else "Оновлено: ") + fmt_date(lang, APP_LEGAL_DATES.get(key, APP_LEGAL_DATE))
    if key.startswith("retsepty-"):
        other = "retsepty-delete" if key == "retsepty-privacy" else "retsepty-privacy"
        link_text = {("en", "retsepty-delete"): "How to delete your account →",
                     ("uk", "retsepty-delete"): "Як видалити акаунт →",
                     ("en", "retsepty-privacy"): "Retsepty privacy policy →",
                     ("uk", "retsepty-privacy"): "Політика конфіденційності «Рецептів» →"}[(lang, other)]
        crumb_key, crumb = "retsepty", RETSEPTY[lang]["name"]
        foot = f'<p style="margin-top:28px"><a href="{url(lang, other)}">{e(link_text)}</a></p>'
    elif key.startswith("khvosty-"):
        crumb_key, crumb = "khvosty", KHVOSTY[lang]["name"]
        links = "".join(f'<li><a href="{url(lang, k)}">{e(APP_LEGAL[k][lang][0])} →</a></li>' for k in khvosty_legal.LEGAL if k != key)
        foot = f'<ul style="margin-top:28px">{links}</ul>'
    else:
        other = "motohodyny-terms" if key == "motohodyny-privacy" else "motohodyny-privacy"
        link_text = APP_LEGAL[other][lang][0] + " →"
        crumb_key, crumb = "motohodyny", MOTOHODYNY[lang]["name"]
        foot = f'<p style="margin-top:28px"><a href="{url(lang, other)}">{e(link_text)}</a></p>'
    secs = "".join(f"<h2>{e(h)}</h2><ul>{''.join(f'<li>{e(x)}</li>' for x in items)}</ul>" for h, items in sections)
    body = f"""
<section class="page-head"><div class="wrap prose">
  <a class="crumb" href="{url(lang, crumb_key)}">← {e(crumb)}</a>
  <h1>{e(title)}</h1><p class="muted" style="margin-top:16px">{e(upd)}</p>
  {secs}
  {foot}
</div></section>
"""
    return page(lang, "apps", url(lang, key), title, desc, body, url("uk" if lang == "en" else "en", key))


def legal(lang: str, key: str) -> str:
    title, desc, sections = LEGAL[key][lang]
    upd = ("Last updated: " if lang == "en" else "Оновлено: ") + fmt_date(lang, LEGAL_DATES[key])
    secs = "".join(f"<h2>{e(h)}</h2><ul>{''.join(f'<li>{e(x)}</li>' for x in items)}</ul>" for h, items in sections)
    body = f"""
<section class="page-head"><div class="wrap prose">
  <h1>{e(title)}</h1><p class="muted" style="margin-top:16px">{e(upd)}</p>
  {secs}
</div></section>
"""
    return page(lang, key, url(lang, key), title, desc, body, url("uk" if lang == "en" else "en", key))


def not_found() -> str:
    body = f"""
<section class="page-head lost"><div class="wrap">
  <h1>Page not found</h1>
  <p class="lead">The link may be old or mistyped. Сторінку не знайдено — можливо, посилання застаріло.</p>
  <div class="actions"><a class="btn primary" href="/">Go to the home page</a><a class="btn" href="/uk/">На головну</a></div>
</div></section>
"""
    return page("en", "404", "/404.html", "Page not found", "This page doesn’t exist.", body)


# ---------------------------------------------------------------- feeds, sitemap
def feeds() -> dict[str, str]:
    posts = sorted(POSTS, key=lambda p: p["date"], reverse=True)
    rfc = lambda d: d.strftime("%a, %d %b %Y 12:00:00 +0000")
    items = "".join(
        f"""  <item>
    <title>{e(p["en"]["title"])}</title>
    <link>{DOMAIN}{url("en", p["slug"])}</link>
    <guid isPermaLink="true">{DOMAIN}{url("en", p["slug"])}</guid>
    <pubDate>{rfc(p["date"])}</pubDate>
    <description>{e(p["en"]["summary"])}</description>
  </item>
""" for p in posts)
    rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>blumixy — News</title>
  <link>{DOMAIN}/news/</link>
  <atom:link href="{DOMAIN}/news/rss.xml" rel="self" type="application/rss+xml"/>
  <description>Company updates, releases and devlogs</description>
  <language>en</language>
  <lastBuildDate>{rfc(posts[0]["date"])}</lastBuildDate>
{items}</channel>
</rss>
"""
    entries = "".join(
        f"""  <entry>
    <title>{e(p["en"]["title"])}</title>
    <link href="{DOMAIN}{url("en", p["slug"])}"/>
    <id>{DOMAIN}{url("en", p["slug"])}</id>
    <updated>{p["date"].isoformat()}T12:00:00Z</updated>
    <summary>{e(p["en"]["summary"])}</summary>
  </entry>
""" for p in posts)
    atom = f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>blumixy — News</title>
  <link href="{DOMAIN}/news/"/>
  <link href="{DOMAIN}/news/atom.xml" rel="self"/>
  <updated>{posts[0]["date"].isoformat()}T12:00:00Z</updated>
  <id>{DOMAIN}/news/</id>
  <author><name>blumixy</name></author>
{entries}</feed>
"""
    jf = {"version": "https://jsonfeed.org/version/1.1", "title": "blumixy — News",
          "home_page_url": f"{DOMAIN}/news/", "feed_url": f"{DOMAIN}/news/index.json",
          "items": [{"id": f"{DOMAIN}{url('en', p['slug'])}", "url": f"{DOMAIN}{url('en', p['slug'])}",
                     "title": p["en"]["title"], "content_text": p["en"]["summary"],
                     "date_published": f"{p['date'].isoformat()}T12:00:00Z"} for p in posts]}
    return {"news/rss.xml": rss, "feed.xml": rss, "news/atom.xml": atom,
            "news/index.json": json.dumps(jf, ensure_ascii=False, indent=2) + "\n"}


def sitemap() -> str:
    keys = (["home", "about", "services", "apps", "retsepty", "motohodyny", "khvosty", "shop", "news", "press", "subscribe", "privacy", "terms"]
            + list(APP_LEGAL) + [p["slug"] for p in POSTS])
    out = []
    for k in keys:
        for lg in LANGS:
            alts = "".join(f'\n  <xhtml:link rel="alternate" hreflang="{a}" href="{DOMAIN}{url(a, k)}"/>' for a in LANGS)
            alts += f'\n  <xhtml:link rel="alternate" hreflang="x-default" href="{DOMAIN}{url("en", k)}"/>'
            out.append(f"<url>\n  <loc>{DOMAIN}{url(lg, k)}</loc>\n  <lastmod>{BUILD_DATE.isoformat()}</lastmod>{alts}\n</url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(out) + "\n</urlset>\n")


# ---------- QR-наклейки «Мотогодин»: https://blumixy.store/m/#код ----------
# Відбиток ключа, яким підписано APK. Після публікації в Google Play додати сюди ще відбиток
# із Play Console (App integrity → App signing), інакше версія з магазину не відкриватиме посилання сама.
MOTO_CERTS = ["ED:85:1B:C9:A1:9B:13:72:B3:B8:85:C6:1B:ED:8B:81:40:CD:05:FE:79:6D:0F:88:C4:93:57:4D:FC:C4:35:FB"]


def app_links() -> str:
    return json.dumps([{"relation": ["delegate_permission/common.handle_all_urls"],
                        "target": {"namespace": "android_app", "package_name": "ua.bzhurev.generator_hours",
                                   "sha256_cert_fingerprints": MOTO_CERTS}}], indent=2) + "\n"


def moto_link() -> str:
    """Сторінка для QR, якщо застосунок не перехопив посилання. Без аналітики; код після # на сайт не надходить."""
    return """<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Мотогодини</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
body{margin:0;min-height:100vh;display:grid;place-items:center;background:#14120f;color:#f5efe6;font:16px/1.5 system-ui,sans-serif;text-align:center}
main{padding:32px 24px;max-width:420px}
img{border-radius:22px}
h1{font-size:26px;margin:20px 0 8px}
p{color:#b8ada0;margin:0 0 24px}
a.b{display:block;padding:16px;border-radius:16px;background:#ff8c1a;color:#241300;font-weight:700;text-decoration:none}
a.s{display:inline-block;margin-top:20px;color:#ffb765}
</style>
</head>
<body>
<main>
<img src="/assets/apps/motohodyny-icon-192.png" alt="" width="96" height="96">
<h1 id="h">Наклейка «Мотогодин»</h1>
<p id="p">Ця техніка відкривається в застосунку «Мотогодини» на Android.</p>
<a class="b" id="b" href="/uk/motohodyny/">Відкрити в застосунку</a>
<a class="s" id="s" href="/uk/motohodyny/">Про застосунок</a>
</main>
<script>
var T = {
  en: ["Engine Hours sticker", "This machine opens in the Engine Hours app on Android.", "Open in the app", "About the app"],
  pl: ["Naklejka Motogodziny", "Ta maszyna otwiera się w aplikacji Motogodziny na Androidzie.", "Otwórz w aplikacji", "O aplikacji"],
  de: ["Betriebsstunden-Aufkleber", "Diese Maschine öffnet sich in der Android-App Betriebsstunden.", "In der App öffnen", "Über die App"]
};
var l = (navigator.language || "uk").slice(0, 2), t = T[l] || (l === "uk" || l === "ru" ? null : T.en);
function $(i) { return document.getElementById(i); }
if (t) {
  document.documentElement.lang = T[l] ? l : "en";
  $("h").textContent = t[0]; $("p").textContent = t[1]; $("b").textContent = t[2]; $("s").textContent = t[3];
  $("s").href = "/motohodyny/";
}
var c = location.hash.slice(1);
if (/^[a-z0-9]{6,20}$/.test(c) && /Android/i.test(navigator.userAgent)) {
  $("b").href = "intent://m/" + c + "#Intent;scheme=motohodyny;package=ua.bzhurev.generator_hours;end";
} else {
  $("b").style.display = "none";
}
</script>
</body>
</html>
"""


def path_to_file(p: str) -> str:
    p = p.lstrip("/")
    return p + "index.html" if (p == "" or p.endswith("/")) else p


def main() -> None:
    files: dict[str, str] = {}
    for lg in LANGS:
        for fn in (home, about, services, apps, retsepty, motohodyny, khvosty, shop, news_index, press, subscribe):
            key = fn.__name__.replace("news_index", "news")
            files[path_to_file(url(lg, key))] = fn(lg)
        for k in ("privacy", "terms"):
            files[path_to_file(url(lg, k))] = legal(lg, k)
        for k in APP_LEGAL:
            files[path_to_file(url(lg, k))] = app_legal(lg, k)
        for p in POSTS:
            files[path_to_file(url(lg, p["slug"]))] = news_post(lg, p)
    files["404.html"] = not_found()
    files.update(feeds())
    files["sitemap.xml"] = sitemap()
    files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n"
    files["m/index.html"] = moto_link()
    files[".well-known/assetlinks.json"] = app_links()
    files[".nojekyll"] = ""  # інакше GitHub Pages не віддає теку .well-known
    files["CNAME"] = DOMAIN.split("//")[1] + "\n"
    for rel, content in files.items():
        f = ROOT / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(content, encoding="utf-8")
    print(f"wrote {len(files)} files")


if __name__ == "__main__":
    main()
