"""Build the localized GitHub Pages guides with Python 3 and the standard library."""
from html import escape
import json
from pathlib import Path
import os
import re
import shutil
import sys

BASE = "https://urbortex.github.io/fartuk-resto/"
REPO = "https://github.com/URBoRTEX/fartuk-resto"
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "pages"
POS_PUBLISHED = "2026-12-25"
HOTEL_PUBLISHED = "2026-12-30"
MODIFIED = "2026-12-30"
LANGS = {
    "ru": ("", "Русский", "ru", "Как выбрать лучший аналог Айки для кафе и ресторана",
           "Проверка альтернативы iiko и r_keeper за одну смену. Таблица для расчёта затрат, перенос меню, кухня и замеры Фартук POS на 900 заказах.",
           "Команда Фартука · Обновлено 30 декабря 2026", "Репозиторий на GitHub", "О Фартук POS", "Язык"),
    "en": ("en/", "English", "en", "How to choose an iiko or r_keeper alternative",
           "A one-shift restaurant POS checklist, a cost worksheet and results from 900 synthetic Fartuk POS orders. Evaluate migration and hardware requirements.",
           "Fartuk team · Updated December 30, 2026", "GitHub repository", "About Fartuk POS", "Language"),
    "zh-CN": ("zh-cn/", "简体中文", "zh", "如何选择替代 iiko 或 r_keeper 的餐饮收银系统",
           "用一个班次核对收银、后厨和出餐流程，下载单店成本测算表，查看 Fartuk POS 的 900 笔模拟订单测试数据。",
           "Fartuk 团队 · 更新于 2026 年 12 月 30 日", "GitHub 仓库", "了解 Fartuk POS", "语言")
}

HOTELS = {
    "ru": ("Как проверить рум-сервис и запись на услугу за одну смену",
           "Лист приёмки для управляющего отелем. Проверьте доставку ужина, подтверждение времени бани и передачу смены. Рассчитайте, сколько заказов покроют доплату.",
           "Команда Фартука · 30 декабря 2026", "О рум-сервисе Фартука"),
    "en": ("How to test room service and sauna bookings in one shift",
           "A printable checklist for hotel managers. Test dinner delivery, a sauna booking and the shift handover. Work out how many orders cover extra shift pay.",
           "Fartuk team · December 30, 2026", "About Fartuk room service"),
    "zh-CN": ("酒店如何在一个班次内验收客房送餐和桑拿预约",
              "酒店值班经理可打印这份验收表，逐项核对扫码点餐、送餐房号、桑拿预约时间和交接班记录，并测算送几单晚餐能抵掉当班补贴。",
              "Fartuk 团队 · 2026 年 12 月 30 日", "了解 Fartuk 客房送餐（英文）"),
}


def render(lang, section):
    path, _, suffix, title, summary, byline, repo_label, product_label, language_label = LANGS[lang]
    url = BASE + path + section
    rel = '../' * (path + section).count('/')
    nav = []
    alternatives = []
    for code, (slug, label, *_) in LANGS.items():
        dest = BASE + slug + section
        alternatives.append(f'<link rel="alternate" hreflang="{code}" href="{dest}">')
        nav.append(f'<b lang="{code}" aria-current="page">{label}</b>' if code == lang
                   else f'<a lang="{code}" hreflang="{code}" href="{dest}">{label}</a>')
    if section == 'hotel/':
        title, summary, byline, product_label = HOTELS[lang]
        cover = f'assets/hotel-{suffix}.jpg'
        hero = ''
        source = f'hotel.{lang}.html'
        published = HOTEL_PUBLISHED
        main_attrs = ' class="hotel-guide"'
        scripts = f'<script src="{rel}checklist.js" defer></script>'
        site = 'https://fartukresto.ru/' + ('en/' if lang != 'ru' else '')
        product = site + 'hotels/room-service'
        about = {"@type": "SoftwareApplication", "name": "Fartuk Resto", "url": product,
                 "applicationCategory": "BusinessApplication"}
        based_on = [site + 'hotels/video', REPO + '/blob/main/guides/after-shift.xlsx']
    else:
        cover = f'assets/cover-{suffix}.png'
        hero = f'<img src="{rel + cover}" width="1560" height="522" alt="Fartuk Resto">'
        source = f'guide.{lang}.html'
        published = POS_PUBLISHED
        main_attrs = ''
        scripts = ''
        product = 'https://fartukresto.ru/' + ('en/' if lang == 'en' else '') + 'restaurants/pos'
        about = {"@type": "SoftwareApplication", "name": "Fartuk POS", "url": product,
                 "applicationCategory": "BusinessApplication"}
        based_on = [REPO, REPO + '/blob/main/guides/pos-load.csv']
    article = (SRC / source).read_text(encoding="utf-8")
    for item in ('pos-load.csv', 'pos-cost.xlsx', 'after-shift.xlsx', 'assets/'):
        article = article.replace('="' + item, '="' + rel + item)
    data = {"@context":"https://schema.org", "@type":"TechArticle", "mainEntityOfPage":url,
            "headline":title, "inLanguage":lang, "description":summary,
            "author":{"@type":"Organization","name":"Fartuk Resto","url":"https://fartukresto.ru/"},
            "datePublished":published, "dateModified":MODIFIED, "image":BASE + cover,
            "about":about, "isBasedOn":based_on}
    return f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | Fartuk Resto</title>
<meta name="description" content="{escape(summary)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
{chr(10).join(alternatives)}
<link rel="alternate" hreflang="x-default" href="{BASE + section}">
<link rel="stylesheet" href="{rel}read.css">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Fartuk Resto">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(summary)}">
<meta property="og:image" content="{BASE + cover}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script>
{scripts}
</head><body>
<nav aria-label="{language_label}"><a href="{REPO}">Fartuk Resto</a><span>{''.join(nav)}</span></nav>
<main{main_attrs}><article>
{hero}
<h1>{escape(title)}</h1>
<p class="byline">{byline}</p>
{article}
</article></main>
<footer><a href="{REPO}">{repo_label}</a><a href="{product}">{product_label}</a></footer>
</body></html>"""


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    (out / 'assets').mkdir(exist_ok=True)
    urls = []
    for section in ('', 'hotel/'):
        for lang, (path, _, suffix, *_) in LANGS.items():
            route = path + section
            dest = out / route
            dest.mkdir(parents=True, exist_ok=True)
            (dest / "index.html").write_text(render(lang, section), encoding="utf-8")
            urls.append(f'<url><loc>{BASE + route}</loc><lastmod>{MODIFIED}</lastmod></url>')
            cover = f'hotel-{suffix}.jpg' if section else f'cover-{suffix}.png'
            shutil.copy(ROOT / 'assets' / cover, out / 'assets')
    for img in ('pos-pickup.png', 'pos-order-cart.png', 'pos-kitchen.png'):
        shutil.copy(ROOT / 'assets' / img, out / 'assets')
    for source in (ROOT / 'guides/pos-cost.xlsx', ROOT / 'guides/pos-load.csv',
                   ROOT / 'guides/after-shift.xlsx', SRC / 'read.css', SRC / 'checklist.js', ROOT / 'llms.txt'):
        shutil.copy(source, out)
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + '\n'.join(urls) + '\n</urlset>\n', encoding="utf-8")
    # Search engine ownership challenges are published only in the Pages artifact.
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        google = os.environ['GOOGLE_FILE']
        indexnow = os.environ['INDEXNOW_FILE']
        if not re.fullmatch(r'google[a-f0-9]{16}\.html', google) or not re.fullmatch(r'[a-f0-9]{32}',indexnow):
            raise ValueError('Missing or invalid verification file name')
        (out / google).write_text('google-site-verification: ' + google,encoding='utf-8')
        (out / (indexnow + '.txt')).write_text(indexnow,encoding='utf-8')


if __name__ == '__main__':
    build(Path(sys.argv[1]))
