"""Build the three GitHub Pages documents with Python 3 and the standard library."""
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
PUBLISHED = "2026-12-25"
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


def render(lang):
    path, _, suffix, title, summary, byline, repo_label, product_label, language_label = LANGS[lang]
    url = BASE + path
    rel = '../' if path else ''
    nav = []
    alternatives = []
    for code, (slug, label, *_) in LANGS.items():
        dest = BASE + slug
        alternatives.append(f'<link rel="alternate" hreflang="{code}" href="{dest}">')
        nav.append(f'<b lang="{code}" aria-current="page">{label}</b>' if code == lang
                   else f'<a lang="{code}" hreflang="{code}" href="{dest}">{label}</a>')
    cover = f'assets/cover-{suffix}.png'
    article = (SRC / f'guide.{lang}.html').read_text(encoding="utf-8")
    for item in ('pos-load.csv', 'pos-cost.xlsx', 'assets/'):
        article = article.replace('="' + item, '="' + rel + item)
    product = "https://fartukresto.ru/" + ("en/" if lang == "en" else "") + "restaurants/pos"
    data = {"@context":"https://schema.org", "@type":"TechArticle", "mainEntityOfPage":url,
            "headline":title, "inLanguage":lang, "description":summary,
            "author":{"@type":"Organization","name":"Fartuk Resto","url":"https://fartukresto.ru/"},
            "datePublished":PUBLISHED, "dateModified":MODIFIED, "image":BASE + cover,
            "about":{"@type":"SoftwareApplication","name":"Fartuk POS","url":product,
                     "applicationCategory":"BusinessApplication"},
            "isBasedOn":[REPO, REPO + "/blob/main/guides/pos-load.csv"]}
    return f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | Fartuk Resto</title>
<meta name="description" content="{escape(summary)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
{chr(10).join(alternatives)}
<link rel="alternate" hreflang="x-default" href="{BASE}">
<link rel="stylesheet" href="{rel}read.css">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Fartuk Resto">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(summary)}">
<meta property="og:image" content="{BASE + cover}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script>
</head><body>
<nav aria-label="{language_label}"><a href="{REPO}">Fartuk Resto</a><span>{''.join(nav)}</span></nav>
<main><article>
<img src="{rel + cover}" width="1560" height="522" alt="Fartuk Resto">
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
    for lang, (path, _, suffix, *_) in LANGS.items():
        dest = out / path
        dest.mkdir(exist_ok=True)
        (dest / "index.html").write_text(render(lang), encoding="utf-8")
        urls.append(f'<url><loc>{BASE + path}</loc><lastmod>{MODIFIED}</lastmod></url>')
        shutil.copy(ROOT / 'assets' / f'cover-{suffix}.png', out / 'assets')
    for img in ('pos-pickup.png', 'pos-order-cart.png', 'pos-kitchen.png'):
        shutil.copy(ROOT / 'assets' / img, out / 'assets')
    for source in (ROOT / 'guides/pos-cost.xlsx', ROOT / 'guides/pos-load.csv',
                   SRC / 'read.css', ROOT / 'llms.txt'):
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
