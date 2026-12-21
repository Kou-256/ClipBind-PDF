"""Build the homepage from site-src/index.html.

Writes site/index.html (Japanese, /) and site/en/index.html (English, /en/).
Each page keeps only its own language, with its own title, description,
canonical URL, hreflang links and structured data, so search engines see
one language per URL.

    python scripts/build-site.py
"""
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site-src" / "index.html"
SITE = ROOT / "site"
BASE = "https://clipbind-pdf.vercel.app"
REPO = "https://github.com/Kou-256/ClipBind-PDF"

PAGES = {
    "ja": {
        "path": "/",
        "out": SITE / "index.html",
        "title": "ClipBind PDF — スクショ・コピーした画像をまとめて 1 つの PDF に (Windows 無料)",
        "description": "ClipBind PDF は、Windows のクリップボード履歴 (Win+V) にある画像やスクリーンショットを、コピーした順にまとめて 1 つの PDF にする無料アプリ。画像を 1 枚ずつ保存する必要はありません。オフラインで動き、画像はアップロードしません。",
        "og_title": "ClipBind PDF — コピーした画像をまとめて PDF に",
        "og_description": "Windows のクリップボード履歴にある画像をまとめて 1 つの PDF に。無料・オフラインで使えます。",
        "og_alt": "ClipBind PDF。クリップボードの画像をまとめて1つのPDFに。Windows 10 / 11 対応。",
        "og_locale": "ja_JP",
        "items_label": "取り込んだ画像 (表示例)",
        "screenshot": "/assets/app-ja.png",
        "app_description": "Windows のクリップボード履歴 (Win+V) にある画像やスクリーンショットを、コピーした順にまとめて 1 つの PDF にするアプリ。",
        "features": [
            "コピーした画像を自動で追加",
            "クリップボード履歴 (Win+V) からまとめて取り込み",
            "ドラッグで並べ替え・回転・元に戻す",
            "A3・A4・A5・B4・B5・Letter・Legal・Tabloid・はがき、または画像サイズのページ",
            "画質 3 段階 (高画質・標準・軽量)",
            "オフラインで動作し、画像をアップロードしない",
        ],
    },
    "en": {
        "path": "/en/",
        "out": SITE / "en" / "index.html",
        "title": "ClipBind PDF — Combine screenshots and copied images into one PDF (free for Windows)",
        "description": "ClipBind PDF is a free Windows app that turns the images and screenshots in your clipboard history (Win+V) into a single PDF, in the order you copied them. No saving images one by one. Works offline; nothing is uploaded.",
        "og_title": "ClipBind PDF — Combine clipboard images into one PDF",
        "og_description": "Turn the images in your Windows clipboard history into one PDF. Free, and works offline.",
        "og_alt": "ClipBind PDF. Combine clipboard images into one PDF. For Windows 10 / 11.",
        "og_locale": "en_US",
        "items_label": "Imported images (example)",
        "screenshot": "/assets/app-en.png",
        "app_description": "A Windows app that combines the images and screenshots in your clipboard history (Win+V) into one PDF, in the order you copied them.",
        "features": [
            "Auto-adds every image you copy",
            "Imports your Win+V clipboard history at once",
            "Drag to reorder, rotate, undo",
            "A3, A4, A5, B4, B5, Letter, Legal, Tabloid, postcard, or one page per image size",
            "Three quality levels (High, Standard, Small)",
            "Works offline; images are never uploaded",
        ],
    },
}

# Elements that carry one language's text. None of them nest an element of
# the same tag inside, so a non-greedy match is enough.
LANG_BLOCK = r'<(span|details|p|li|div)\b[^>]*\blang="{l}"[^>]*>.*?</\1>'
LANG_VOID = r'<img\b[^>]*\blang="{l}"[^>]*>\s*'


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def head(l, p, version):
    url = BASE + p["path"]
    other = "en" if l == "ja" else "ja"
    lines = [
        f'<title>{esc(p["title"])}</title>',
        f'<meta name="description" content="{esc(p["description"])}">',
        '<meta name="theme-color" content="#e6e4dd" media="(prefers-color-scheme: light)">',
        '<meta name="theme-color" content="#141516" media="(prefers-color-scheme: dark)">',
        f'<link rel="canonical" href="{url}">',
        f'<link rel="alternate" hreflang="ja" href="{BASE}/">',
        f'<link rel="alternate" hreflang="en" href="{BASE}/en/">',
        f'<link rel="alternate" hreflang="x-default" href="{BASE}/">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="ClipBind PDF">',
        f'<meta property="og:title" content="{esc(p["og_title"])}">',
        f'<meta property="og:description" content="{esc(p["og_description"])}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:locale" content="{p["og_locale"]}">',
        f'<meta property="og:locale:alternate" content="{PAGES[other]["og_locale"]}">',
        f'<meta property="og:image" content="{BASE}/assets/og-clipbind.png">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{esc(p["og_alt"])}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    return "\n".join(lines)


def faq_entities(html):
    out = []
    for q, a in re.findall(r"<summary>(.*?)</summary>\s*<div class=\"a\">(.*?)</div>", html, re.S):
        text = re.sub(r"<[^>]+>", "", a).strip()
        out.append({"@type": "Question", "name": q.strip(),
                    "acceptedAnswer": {"@type": "Answer", "text": text}})
    return out


def jsonld(l, p, version, html):
    url = BASE + p["path"]
    graph = [
        {
            "@type": "SoftwareApplication",
            "@id": BASE + "/#app",
            "name": "ClipBind PDF",
            "alternateName": "ClipBind-PDF",
            "url": url,
            "description": p["app_description"],
            "applicationCategory": "UtilitiesApplication",
            "operatingSystem": "Windows 10 (1809+), Windows 11 (64-bit)",
            "softwareVersion": version,
            "inLanguage": ["ja", "en"],
            "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY" if l == "ja" else "USD"},
            "downloadUrl": f"{REPO}/releases/latest",
            "installUrl": f"{REPO}/releases/latest",
            "screenshot": BASE + p["screenshot"],
            "image": BASE + "/assets/icon-128.png",
            "featureList": p["features"],
            "license": f"{REPO}/blob/main/LICENSE",
            "sameAs": [REPO],
        },
        {
            "@type": "WebSite",
            "@id": BASE + "/#website",
            "url": BASE + "/",
            "name": "ClipBind PDF",
            "inLanguage": l,
        },
        {
            "@type": "FAQPage",
            "@id": url + "#faq",
            "inLanguage": l,
            "mainEntity": faq_entities(html),
        },
    ]
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return f'<script type="application/ld+json">\n{data}\n</script>'


def build(l, p, src, version):
    other = "en" if l == "ja" else "ja"
    html = src
    for pat in (LANG_BLOCK, LANG_VOID):
        html = re.sub(pat.format(l=other), "", html, flags=re.S)
    leftover = re.findall(rf'<(?!a\b)[a-z]+\b[^>]*\blang="{other}"', html)
    assert not leftover, f"{l}: {other} text left: {leftover[:3]}"
    html = (html
            .replace("{{LANG}}", l)
            .replace("{{HEAD}}", head(l, p, version))
            .replace("{{ITEMS_LABEL}}", p["items_label"])
            .replace("{{CUR_JA}}", ' aria-current="page"' if l == "ja" else "")
            .replace("{{CUR_EN}}", ' aria-current="page"' if l == "en" else ""))
    html = html.replace("{{JSONLD}}", jsonld(l, p, version, html))
    assert "{{" not in html, re.findall(r"\{\{\w+\}\}", html)
    p["out"].parent.mkdir(parents=True, exist_ok=True)
    p["out"].write_text(html, encoding="utf-8", newline="\n")
    print("wrote", p["out"].relative_to(ROOT))


def sitemap():
    today = date.today().isoformat()
    urls = []
    for p in PAGES.values():
        alts = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{k}" href="{BASE}{q["path"]}"/>'
            for k, q in PAGES.items())
        urls.append(f"  <url>\n    <loc>{BASE}{p['path']}</loc>\n    <lastmod>{today}</lastmod>\n{alts}\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    (SITE / "sitemap.xml").write_text(xml, encoding="utf-8", newline="\n")
    print("wrote site/sitemap.xml")


def main():
    src = SRC.read_text(encoding="utf-8")
    m = re.search(r"/releases/download/v([\d.]+)/", src)
    version = m.group(1)
    for l, p in PAGES.items():
        build(l, p, src, version)
    sitemap()


if __name__ == "__main__":
    main()
