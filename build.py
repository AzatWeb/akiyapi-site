# -*- coding: utf-8 -*-
"""
Akı Yapı — statik site üreticisi (yalnızca Python 3.8+ standart kütüphanesi).

    python build.py          # siteyi dist/ klasörüne üretir
    python build.py --serve  # üretir ve http://localhost:8000 adresinde açar

İçerik: content.py · Stiller: assets/css/style.css · Betikler: assets/js/main.js
Görsel varyantları (isteğe bağlı): python tools/optimize_images.py
"""
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

from content import (SITE, IMG, LOGO, FAVICON, HERO_SLIDES, HOME_INTRO, REGION_GROUPS, REGIONS, KEY_REGIONS,
                     SERVICE_GROUPS, SERVICES, KEY_SERVICES, STEPS, PROJECT_TYPES, PROJECTS, REVIEWS,
                     FAQ_HOME, FAQ_ALL, POSTS, ABOUT_VALUES)

import hashlib

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
# Önbellek kırıcı: CSS/JS içeriği değişince sürüm otomatik değişir
ASSET_VER = hashlib.md5(b"".join((ROOT / p).read_bytes() for p in ("assets/css/style.css", "assets/js/main.js"))).hexdigest()[:8]
IMG_DIR = "/assets/img/aki/"
OPT_DIR = ROOT / "assets" / "img" / "aki" / "opt"
PLACEHOLDER = "/assets/img/placeholder/facade-light.svg"

SVC = {s["slug"]: s for s in SERVICES}
REG = {r["slug"]: r for r in REGIONS}
PTYPE = dict(PROJECT_TYPES)

P_PROJ, P_SVC, P_REG, P_ABOUT, P_BLOG, P_FAQ, P_CONTACT = "/projeler/", "/hizmetler/", "/bolgeler/", "/hakkimizda/", "/rehber/", "/sss/", "/iletisim/"
SIZES_THIRD = "(min-width: 1024px) 380px, (min-width: 640px) 50vw, 100vw"


# ============================================================== yardımcılar
def e(s):
    return html.escape(str(s), quote=True)


def variants(stem):
    out = []
    for f in OPT_DIR.glob(f"{stem}-*.webp"):
        tail = f.stem[len(stem) + 1:]
        if tail.isdigit():
            out.append((int(tail), IMG_DIR + "opt/" + f.name))
    return sorted(out)


def sources(key):
    """(srcset | None, varsayılan src)"""
    f = IMG[key][0]
    vs = variants(Path(f).stem)
    if not vs:
        return None, IMG_DIR + f
    srcset = ", ".join(f"{url} {w}w" for w, url in vs)
    default = next((url for w, url in vs if w >= 800), vs[-1][1])
    return srcset, default


def img(key, alt, sizes="100vw", cls="", lazy=True, priority=False):
    f, w, h = IMG[key]
    srcset, src = sources(key)
    attrs = [f'src="{src}"']
    if srcset:
        attrs += [f'srcset="{srcset}"', f'sizes="{sizes}"']
    attrs += [f'alt="{e(alt)}"', f'width="{w}"', f'height="{h}"']
    if cls:
        attrs.append(f'class="{cls}"')
    if priority:
        attrs.append('fetchpriority="high" decoding="async"')
    elif lazy:
        attrs.append('loading="lazy" decoding="async"')
    return "<img " + " ".join(attrs) + ">"


def abs_u(key):
    return SITE["domain"] + sources(key)[1]


ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chev": '<path d="M9 6l6 6-6 6"/>',
    "left": '<path d="M15 6l-6 6 6 6"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "pause": '<path d="M9 6v12M15 6v12"/>',
    "play": '<path d="M8 5.5v13l11-6.5z"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/>',
    "key": '<circle cx="7.5" cy="15.5" r="4.5"/><path d="M10.7 12.3L20 3M16 7l3 3M14 9l2 2"/>',
    "compass": '<path d="M12 3v3M8.5 20.5L12 6l3.5 14.5M6 15h12"/><circle cx="12" cy="5" r="1.6"/>',
    "cube": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/>',
    "grid": '<rect x="3" y="3" width="8" height="8"/><rect x="13" y="3" width="8" height="8"/><rect x="3" y="13" width="8" height="8"/><rect x="13" y="13" width="8" height="8"/>',
    "light": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
    "tool": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    "building": '<path d="M4 21V6l8-3 8 3v15"/><path d="M9 21v-5h6v5M8 9h2M14 9h2M8 12.5h2M14 12.5h2M2 21h20"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "home": '<path d="M3 11l9-7 9 7"/><path d="M5 9.5V21h14V9.5M10 21v-6h4v6"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "wa": '<path d="M3.5 20.5l1.3-4.6A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 8.5c0 3.5 2.6 6.5 6.5 6.5l1-1.6-2-1-1 .9c-1.1-.5-2.3-1.6-2.8-2.8l.9-1-1-2z"/>',
    "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/>',
}


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def logo():
    vs = variants(Path(LOGO).stem)
    if vs:
        srcset = ", ".join(f"{url} {w}w" for w, url in vs)
        im = (f'<img class="logo__img" src="{vs[0][1]}" srcset="{srcset}" sizes="(max-width: 639px) 100px, 124px" '
              f'alt="{e(SITE["legal"])}" width="640" height="285">')
    else:
        im = f'<img class="logo__img" src="{IMG_DIR}{LOGO}" alt="{e(SITE["legal"])}" width="640" height="285">'
    return f'<a class="logo" href="/" aria-label="{e(SITE["name"])} — ana sayfa">{im}</a>'


def wa_link(text="Merhaba, bir proje hakkında görüşmek istiyorum."):
    return f'https://wa.me/{SITE["whatsapp"]}?text={quote(text)}'


def eyebrow(text):
    return f'<p class="eyebrow">{e(text)}</p>'


def arrow_link(href, text, cls="text-link"):
    return f'<a class="{cls}" href="{href}">{e(text)}{icon("arrow")}</a>'


def breadcrumbs(items):
    lis = []
    for label, href in items:
        if href:
            lis.append(f'<li><a href="{href}">{e(label)}</a></li>')
        else:
            lis.append(f'<li><span aria-current="page">{e(label)}</span></li>')
    return f'<nav class="breadcrumbs" aria-label="Sayfa yolu"><ol role="list">{"".join(lis)}</ol></nav>'


def breadcrumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": label,
                                 "item": SITE["domain"] + (href or "")} for i, (label, href) in enumerate(items)]}


# ---- iletişim: müşteri bilgi vermeden gerçek bağlantı üretilmez ----
HAS_PHONE = bool(SITE.get("phone") and SITE.get("phone_href"))
HAS_WA = bool(SITE.get("whatsapp"))
HAS_MAIL = bool(SITE.get("email"))
HAS_ADDR = bool(SITE.get("address_1") or SITE.get("address_2"))


def ph(text):
    """Müşteri bilgisi gelene kadar gösterilen nötr yer tutucu."""
    return f'<span class="ph">{e(text)}</span><!-- TODO: replace with real material from client -->'


def phone_link():
    return f'<a href="tel:{SITE["phone_href"]}">{e(SITE["phone"])}</a>' if HAS_PHONE else ph("Telefon eklenecek")


def mail_link():
    return f'<a href="mailto:{SITE["email"]}">{e(SITE["email"])}</a>' if HAS_MAIL else ph("E-posta eklenecek")


def city():
    return e(SITE["address_2"]) if SITE.get("address_2") else ph("Adres eklenecek")


def wa_button(cls="btn btn--outline", label="WhatsApp", text=None):
    if not HAS_WA:
        return ""
    href = wa_link(text) if text else wa_link()
    return f'<a class="{cls}" href="{href}" target="_blank" rel="noopener">{icon("wa")}{e(label)}</a>'


def socials():
    out = []
    if SITE.get("instagram"):
        out.append(f'<a href="{SITE["instagram"]}" target="_blank" rel="noopener" aria-label="Instagram">{icon("ig")}</a>')
    if HAS_MAIL:
        out.append(f'<a href="mailto:{SITE["email"]}" aria-label="E-posta gönderin">{icon("mail")}</a>')
    return f'<div class="socials">{"".join(out)}</div>' if out else ""


# ============================================================== yerleşim
NAV = [(P_PROJ, "Projeler"), (P_SVC, "Hizmetler"), (P_REG, "Bölgeler"),
       (P_ABOUT, "Hakkımızda"), (P_BLOG, "Rehber"), (P_FAQ, "SSS")]


def header(path):
    def cur(href):
        return ' aria-current="page"' if path.startswith(href) else ""
    links = "".join(f'<a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    mlinks = "".join(f'<a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV + [(P_CONTACT, "İletişim")])
    call = f'<a class="icon-btn" href="tel:{SITE["phone_href"]}" aria-label="Arayın: {e(SITE["phone"])}">{icon("phone")}</a>' if HAS_PHONE else ""
    foot_items = []
    if HAS_PHONE:
        foot_items.append(f'<a href="tel:{SITE["phone_href"]}">{icon("phone")}{e(SITE["phone"])}</a>')
    if HAS_WA:
        foot_items.append(f'<a href="{wa_link()}" target="_blank" rel="noopener">{icon("wa")}WhatsApp</a>')
    foot = f'<div class="container mobile-menu__foot">{"".join(foot_items)}</div>' if foot_items else ""
    return f'''<header class="site-header" id="site-header">
  <div class="container site-header__inner">
    {logo()}
    <nav class="nav" aria-label="Ana menü">{links}<a class="nav__cta" href="{P_CONTACT}"{cur(P_CONTACT)}>İletişim</a></nav>
    <div class="header-actions">
      {call}
      <button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Menüyü aç"><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu" inert>
  <nav class="container mobile-menu__nav" aria-label="Mobil menü">{mlinks}</nav>
  {foot}
</div>'''


def footer():
    svc = "".join(f'<li><a href="{P_SVC}{s}/">{e(SVC[s]["name"])}</a></li>' for s in KEY_SERVICES)
    reg = "".join(f'<li><a href="{P_REG}{r}/">{e(REG[r]["name"])}</a></li>' for r in KEY_REGIONS)
    corp = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in
                   [(P_ABOUT, "Hakkımızda"), (P_PROJ, "Projeler"), (P_BLOG, "Rehber"), (P_FAQ, "SSS"), (P_CONTACT, "İletişim")])
    fab = (f'<a class="fab" href="{wa_link()}" target="_blank" rel="noopener" aria-label="WhatsApp ile yazın">'
           f'{icon("wa")}<span>WhatsApp</span></a>') if HAS_WA else ""
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <p class="footer-top__title">Projenizi konuşalım</p>
      <a class="btn btn--gold" href="{P_CONTACT}">Keşif Randevusu{icon("arrow")}</a>
    </div>
    <div class="footer-grid">
      <div class="footer-brand">
        {logo()}
        <p>Mimari proje, tadilat ve renovasyon; İstanbul genelinde.</p>
        <ul class="footer-contact" role="list">
          <li>{phone_link()}</li>
          <li>{mail_link()}</li>
        </ul>
      </div>
      <nav class="footer-col" aria-labelledby="ft-svc"><h2 class="footer-col__title" id="ft-svc">Hizmetler</h2>
        <ul role="list">{svc}<li><a class="footer-more" href="{P_SVC}">Tüm hizmetler</a></li></ul></nav>
      <nav class="footer-col" aria-labelledby="ft-corp"><h2 class="footer-col__title" id="ft-corp">Kurumsal</h2>
        <ul role="list">{corp}</ul></nav>
      <nav class="footer-col" aria-labelledby="ft-reg"><h2 class="footer-col__title" id="ft-reg">Bölgeler</h2>
        <ul role="list">{reg}<li><a class="footer-more" href="{P_REG}">Tüm bölgeler</a></li></ul></nav>
    </div>
    <div class="footer-bottom">
      <p>© <span data-year>{date.today().year}</span> {e(SITE["legal"])}</p>
      {socials()}
    </div>
  </div>
</footer>
{fab}'''


def org_ld():
    ld = {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": SITE["domain"] + "/#org",
        "name": SITE["legal"], "alternateName": SITE["name"], "url": SITE["domain"] + "/",
        "logo": SITE["domain"] + IMG_DIR + LOGO, "image": abs_u("zsa"),
        "areaServed": "İstanbul",
    }
    # Yalnızca müşteri tarafından verilen bilgiler yapılandırılmış veriye eklenir
    if HAS_PHONE:
        ld["telephone"] = SITE["phone"]
    if HAS_MAIL:
        ld["email"] = SITE["email"]
    if HAS_ADDR:
        ld["address"] = {"@type": "PostalAddress", "streetAddress": SITE["address_1"], "addressLocality": SITE["address_2"], "addressCountry": "TR"}
    if SITE.get("instagram"):
        ld["sameAs"] = [SITE["instagram"]]
    return ld


def layout(path, title, desc, body, og_img="zsa", ld=None, preload=""):
    ld_all = [org_ld()] + (ld or [])
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld_all)
    canonical = SITE["domain"] + path
    cfg = json.dumps({"whatsapp": SITE["whatsapp"], "email": SITE["email"]})
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#131A1F">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="{e(SITE["legal"])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{abs_u(og_img)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{IMG_DIR}{FAVICON}" type="image/jpeg">
<link rel="apple-touch-icon" href="{IMG_DIR}{FAVICON}">
{preload}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/css/style.css?v={ASSET_VER}">
<script>document.documentElement.classList.add("js");window.SITE_CFG={cfg};</script>
{ld_html}
</head>
<body>
<a class="skip-link" href="#main">İçeriğe geç</a>
{header(path)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/main.js?v={ASSET_VER}" defer></script>
</body>
</html>'''


# ============================================================== ortak bloklar
def btn_contact(label="Keşif randevusu alın", cls="btn btn--primary"):
    return f'<a class="{cls}" href="{P_CONTACT}">{e(label)}{icon("arrow")}</a>'


def page_hero(crumbs, title_html, lead="", eyebrow_text="", bg=None, cta=False, facts=None, tall=False, alt=""):
    bg_html = f'<div class="page-hero__bg">{img(bg, alt, lazy=False, priority=True)}</div>' if bg else ""
    lead_html = f'<p class="page-hero__lead">{lead}</p>' if lead else ""
    eb = eyebrow(eyebrow_text) if eyebrow_text else ""
    cta_html = f'<div class="page-hero__actions">{btn_contact(cls="btn btn--light")}</div>' if cta else ""
    facts_html = ""
    if facts:
        items = "".join(f'<div><dt>{e(a)}</dt><dd>{b}</dd></div>' for a, b in facts)
        facts_html = f'<dl class="facts">{items}</dl>'
    cls = "page-hero" + (" page-hero--image" if bg else "") + (" page-hero--tall" if tall else "")
    return f'''<section class="{cls}">
  {bg_html}
  <div class="container page-hero__inner">
    {breadcrumbs(crumbs)}
    {eb}
    <h1>{title_html}</h1>
    {lead_html}
    {cta_html}
    {facts_html}
  </div>
</section>'''


def work_card(p, sizes=SIZES_THIRD, extra=""):
    reg = REG[p["region"]]["name"]
    return f'''<a class="work reveal" href="{P_PROJ}{p["slug"]}/"{extra}>
  {img(p["cover"], p["name"], sizes=sizes, cls="work__img")}
  <span class="work__body"><span class="work__meta">{e(reg)} · {e(p["use"])}</span>
  <h3 class="work__title">{e(p["name"])}</h3></span>
  <span class="work__cta">{e(p["cta"])}{icon("arrow")}</span>
</a>'''


def work_cta_card():
    return f'''<a class="work work--cta reveal" href="{P_CONTACT}">
  <span class="work__body">
    <span class="work__meta">Sıradaki proje</span>
    <h3 class="work__title">Sizin yapınız olsun</h3>
    <span class="work__text">Arsanızı ya da mevcut yapınızı anlatın; kapsamı ve takvimi birlikte planlayalım.</span>
  </span>
  <span class="work__cta">Keşif randevusu{icon("arrow")}</span>
</a>'''


def faq_list(items, open_first=False):
    out = []
    for i, (q, a) in enumerate(items):
        op = " open" if open_first and i == 0 else ""
        out.append(f'<details{op}><summary><h3>{e(q)}</h3><span class="plus" aria-hidden="true"></span></summary><div class="faq__a"><p>{e(a)}</p></div></details>')
    return f'<div class="faq">{"".join(out)}</div>'


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def points(items, cls=""):
    out = "".join(f'<li class="point reveal"><span class="point__num" aria-hidden="true">0{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>'
                  for i, (t, d) in enumerate(items))
    return f'<ol class="points {cls}" role="list">{out}</ol>'


def contact_rows():
    def row(label, value, href=None, external=False):
        if href:
            ext = ' target="_blank" rel="noopener"' if external else ""
            return (f'<li><a class="contact-row" href="{href}"{ext}><span class="contact-row__label">{label}</span>'
                    f'<span class="contact-row__value">{value}</span>{icon("arrow")}</a></li>')
        return (f'<li><div class="contact-row contact-row--ph"><span class="contact-row__label">{label}</span>'
                f'<span class="contact-row__value">{value}</span></div></li>')
    rows = [
        row("Telefon", e(SITE["phone"]), f'tel:{SITE["phone_href"]}') if HAS_PHONE else row("Telefon", ph("Eklenecek")),
        row("E-posta", e(SITE["email"]), f'mailto:{SITE["email"]}') if HAS_MAIL else row("E-posta", ph("Eklenecek")),
        row("WhatsApp", "Mesaj gönderin", wa_link(), True) if HAS_WA else row("WhatsApp", ph("Eklenecek")),
    ]
    return f'<ul class="contact-rows" role="list">{"".join(rows)}</ul>'


def visit_card():
    hours = e(SITE["hours"]) if SITE.get("hours") else ph("Yakında eklenecek")
    addr = f'{e(SITE["address_1"])}<br>{e(SITE["address_2"])}' if HAS_ADDR else ph("Adres bilgisi eklenecek")
    if SITE.get("map_query"):
        map_ctrl = f'<button class="map__btn" type="button" data-map data-q="{e(SITE["map_query"])}">{icon("map")}<span>Ofisi haritada göster</span></button>'
    else:
        map_ctrl = f'<span class="map__btn map__btn--ph">{icon("map")}<span>Harita eklenecek</span></span><!-- TODO: replace with real material from client — harita adresi -->'
    return f'''<aside class="visit" aria-labelledby="visit-title">
  <h3 class="visit__title" id="visit-title">Ofis</h3>
  <address>{addr}</address>
  <dl class="visit__meta"><div><dt>Çalışma saatleri</dt><dd>{hours}</dd></div></dl>
  <div class="map">
    <img src="{PLACEHOLDER}" alt="" width="800" height="1000" loading="lazy" decoding="async">
    {map_ctrl}
  </div>
</aside>'''


def cta_band(title, text, tone="bone"):
    return f'''<section class="section section--{tone} section--sm">
  <div class="container cta-band reveal">
    <div class="cta-band__text"><h2>{e(title)}</h2><p>{e(text)}</p></div>
    <div class="cta-band__actions">{btn_contact("İletişime geçin")}{wa_button()}</div>
  </div>
</section>'''


def process_link():
    return arrow_link(f"{P_ABOUT}#surec", "Sürecimizi inceleyin")


def timeline():
    steps = "".join(f'<li class="timeline__step reveal"><span class="timeline__num" aria-hidden="true">0{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>'
                    for i, (t, d) in enumerate(STEPS))
    return f'<ol class="timeline" role="list">{steps}</ol>'


def gallery_html(p):
    keys = p["gallery"]
    rest = len(keys) - 1
    parts = []
    for i, k in enumerate(keys):
        cls = ["reveal"]
        sizes = "(min-width: 900px) 380px, 50vw"
        if i == 0:
            sizes = "(min-width: 1240px) 1160px, 100vw"
        else:
            pos = i - 1
            if rest % 3 == 1 and pos == rest - 1:
                cls.append("g-full")
                sizes = "(min-width: 1240px) 1160px, 100vw"
            elif rest % 3 == 2 and pos == 0:
                cls.append("g-span2")
                sizes = "(min-width: 900px) 770px, 100vw"
            if rest % 2 == 1 and pos == rest - 1:
                cls.append("m-full")
        _, full = sources(k)
        vs = variants(Path(IMG[k][0]).stem)
        big = vs[-1][1] if vs else full
        alt = p["name"] + " — görsel " + str(i + 1)
        parts.append(f'<button type="button" class="{" ".join(cls)}" data-lightbox="{big}" '
                     f'aria-label="Görseli büyüt: {i + 1} / {len(keys)}">{img(k, alt, sizes=sizes)}</button>')
    return f'<div class="gallery">{"".join(parts)}</div>'


def link_list(items, cls="link-list"):
    lis = "".join(f'<li><a href="{h}">{e(t)}{icon("arrow")}</a></li>' for h, t in items)
    return f'<ul class="{cls}" role="list">{lis}</ul>'


# ============================================================== sayfalar
def page_home():
    slides, dots = [], []
    first_srcset, first_src = sources(HERO_SLIDES[0][0])
    for i, (key, title, sub, slug) in enumerate(HERO_SLIDES):
        f, w, h = IMG[key]
        srcset, src = sources(key)
        active = " is-active" if i == 0 else ""
        if i == 0:
            im = (f'<img class="hero__bg" src="{src}" srcset="{srcset}" sizes="100vw" alt="" width="{w}" height="{h}" decoding="async">'
                  f'<img class="hero__img" src="{src}" srcset="{srcset}" sizes="100vw" alt="" width="{w}" height="{h}" fetchpriority="high" decoding="async">')
        else:
            im = (f'<img class="hero__bg" data-src="{src}" data-srcset="{srcset}" sizes="100vw" alt="" width="{w}" height="{h}" decoding="async">'
                  f'<img class="hero__img" data-src="{src}" data-srcset="{srcset}" sizes="100vw" alt="" width="{w}" height="{h}" decoding="async">')
        slides.append(f'<a class="hero__slide{active}" href="{P_PROJ}{slug}/" tabindex="-1" aria-hidden="true" '
                      f'data-title="{e(title)}" data-sub="{e(sub)}">{im}</a>')
        dots.append(f'<button class="hero__dot{active}" type="button" aria-label="Görsel {i + 1}: {e(title)}" '
                    f'aria-current="{"true" if i == 0 else "false"}"><span></span></button>')
    t0, s0, slug0 = HERO_SLIDES[0][1], HERO_SLIDES[0][2], HERO_SLIDES[0][3]

    hero = f'''<section class="hero" id="hero" aria-label="Giriş">
  <div class="hero__slides">{"".join(slides)}</div>
  <div class="hero__shade" aria-hidden="true"></div>
  <div class="container hero__content">
    <div class="hero__inner">
      <p class="eyebrow eyebrow--light">İstanbul Mimarlık &amp; Renovasyon</p>
      <h1 class="hero__title"><span class="sr-only">Akı Yapı İnşaat — </span>Anahtar Teslim<span class="hero__accent">Mimarlık <span class="amp">&amp;</span><br>Renovasyon</span></h1>
      <ul class="hero__chips" role="list" aria-label="Çalıştığımız yapılar"><li>Konut</li><li>Villa</li><li>Ticari</li><li>Ofis</li></ul>
      <div class="hero__ctas">
        <a class="btn btn--hero" href="{P_CONTACT}"><span class="dot" aria-hidden="true"></span>Keşif Randevusu<span class="arrow" aria-hidden="true">→</span></a>
        <div class="hero__row">
          <a class="btn btn--ghost" href="#projeler">Projelerimiz</a>
          <a class="btn btn--ghost" href="{P_SVC}">Hizmetlerimiz</a>
        </div>
      </div>
    </div>
  </div>
  <div class="hero__bar">
    <div class="container hero__bar-inner">
      <dl class="facts facts--hero">
        <div><dt>Telefon / WhatsApp</dt><dd>{phone_link()}</dd></div>
        <div><dt>Hizmet bölgesi</dt><dd>{e(SITE["area"])}</dd></div>
        <div><dt>Uzmanlık</dt><dd>Proje · Renovasyon</dd></div>
      </dl>
      <div class="hero__controls">
        <a class="hero__caption" id="hero-caption" href="{P_PROJ}{slug0}/"><span class="hero__caption-title">{e(t0)}</span><span class="hero__caption-sub">{e(s0)}</span>{icon("arrow")}</a>
        <div class="hero__nav">
          <div class="hero__dots" role="group" aria-label="Slayt seçimi">{"".join(dots)}</div>
        </div>
      </div>
    </div>
  </div>
</section>'''

    works = "".join(work_card(p, sizes="(min-width: 768px) 560px, 100vw") for p in PROJECTS)
    if len(PROJECTS) % 2:
        works += work_cta_card()
    projects = f'''<section class="section section--dark" id="projeler">
  <div class="container">
    <div class="section-title">{eyebrow("Projelerimiz")}<h2>Tamamlanan<br>Çalışmalarımız</h2></div>
    <div class="works works--stagger">{works}</div>
    <div class="center-actions">
      <a class="btn btn--gold" href="{P_CONTACT}">Projenizi Konuşalım</a>
      <a class="btn btn--outline-light" href="{P_PROJ}">Tüm Projeleri Gör</a>
    </div>
  </div>
</section>'''

    mains = [s for s in SERVICES if s.get("main")]
    cards = "".join(f'''<a class="svc-card reveal" href="{P_SVC}{s["slug"]}/">
  <span class="svc-card__icon">{icon(s["icon"])}</span>
  <h3>{e(s["name"])}</h3><p>{e(s["short"])}</p>
  <span class="svc-card__more">Detaylar <span aria-hidden="true">›</span></span></a>''' for s in mains)
    groups = []
    for gkey, gname in SERVICE_GROUPS:
        items = [(f'{P_SVC}{s["slug"]}/', s["name"]) for s in SERVICES if s["group"] == gkey and not s.get("main")]
        groups.append(f'<div class="chip-group reveal"><h3 class="chip-group__title">{e(gname)}</h3>{link_list(items)}</div>')
    services = f'''<section class="section section--cream" id="hizmetler">
  <div class="container">
    <div class="section-title">{eyebrow("Hizmetlerimiz")}<h2>Her Yapı İçin<br>Doğru Çözüm</h2></div>
    <div class="svc-cards">{cards}</div>
    <div class="chip-groups">{"".join(groups)}</div>
  </div>
</section>'''

    seo = f'''<section class="section section--paper" id="sss">
  <div class="container seo-faq">
    <div class="seo-faq__text reveal">
      {eyebrow("Akı Yapı İnşaat")}
      <h2>İstanbul'da mimarlık, tadilat ve renovasyon</h2>
      <div class="prose">
        <p>{e(HOME_INTRO)}</p>
        <p>Süreç keşifle başlar; ardından <a href="{P_SVC}mimari-proje/">mimari proje</a> ve <a href="{P_SVC}3d-gorsellestirme/">3D görseller</a> hazırlanır. <a href="{P_SVC}ruhsat-yasal-islemler/">Ruhsat ve yasal işlemler</a> sizin adınıza takip edilir; <a href="{P_SVC}tadilat-renovasyon/">tadilat ve renovasyon</a> işleri tek planda yürür.</p>
        <p>Nereden başlayacağınıza karar veremiyorsanız <a href="{P_PROJ}">projelerimiz</a> ve <a href="{P_BLOG}">rehber yazılarımız</a> iyi bir başlangıç. Bölgenize özel bilgiler için <a href="{P_REG}">hizmet bölgeleri</a> sayfasına bakın.</p>
      </div>
    </div>
    <div class="seo-faq__faq reveal">
      <h3 class="seo-faq__title">Sık sorulan sorular</h3>
      {faq_list(FAQ_HOME)}
      <p class="seo-faq__more">Daha fazlası için <a href="{P_FAQ}">sıkça sorulan sorular</a> sayfamıza bakın.</p>
    </div>
  </div>
</section>'''

    rgroups = []
    for gkey, gname, _ in REGION_GROUPS:
        chips = "".join(f'<a class="chip" href="{P_REG}{r["slug"]}/">{e(r["name"])}</a>' for r in REGIONS if r["group"] == gkey)
        rgroups.append(f'<div class="chip-group reveal"><h3 class="chip-group__title">{e(gname)}</h3><div class="chips">{chips}</div></div>')
    regions = f'''<section class="section section--cream" id="bolgeler">
  <div class="container">
    <div class="section-title section-title--text">
      {eyebrow("Hizmet Bölgelerimiz")}
      <h2>İstanbul'un her bölgesinde mimarlık ve renovasyon</h2>
      <p>Her bölgenin yapı stoku farklı: Zekeriyaköy'de bahçeli villalar, Boğaz hattında izin süreçleri özen isteyen yapılar, merkezde deprem güvenliği öncelikli apartmanlar. Uygulama planını bulunduğunuz bölgeye göre kuruyoruz.</p>
    </div>
    <div class="chip-groups chip-groups--stack">{"".join(rgroups)}</div>
  </div>
</section>'''

    # TODO: replace with real material from client — müşteri görüşleri (REVIEWS doluysa burada gösterilir)
    reviews = ""
    if REVIEWS:
        items = "".join(f'<figure class="review"><blockquote>“{e(t)}”</blockquote><figcaption>{e(n)} · {e(c)}</figcaption></figure>' for n, c, t in REVIEWS)
        reviews = f'<section class="section section--paper"><div class="container"><h2>Müşterilerimiz ne diyor?</h2><div class="reviews">{items}</div></div></section>'

    hours = e(SITE["hours"]) if SITE.get("hours") else ph("Yakında eklenecek")
    addr = f'{e(SITE["address_1"])}<br><small>{e(SITE["address_2"])}</small>' if HAS_ADDR else ph("Adres bilgisi eklenecek")
    contact = f'''<section class="section section--paper" id="iletisim">
  <div class="container contact-m">
    <div class="contact-m__info reveal">
      {eyebrow("İletişim")}
      <h2 class="h-xl">Projenizi<br>Konuşalım</h2>
      <p class="contact-m__lead">Yeni bir yapı ya da renovasyon mu planlıyorsunuz? Kapsamı konuşup <strong>keşif için bir gün</strong> belirleyelim.</p>
      <ul class="info-list" role="list">
        <li><span class="info-list__icon">{icon("phone")}</span><div><span class="info-list__label">Telefon / WhatsApp</span><span class="info-list__value">{phone_link()}</span></div></li>
        <li><span class="info-list__icon">{icon("pin")}</span><div><span class="info-list__label">Adres</span><span class="info-list__value">{addr}</span></div></li>
        <li><span class="info-list__icon">{icon("mail")}</span><div><span class="info-list__label">E-posta</span><span class="info-list__value">{mail_link()}</span></div></li>
      </ul>
    </div>
    <div class="contact-m__side reveal">
      <div class="invite">
        <h3>Keşif Talebi</h3>
        <p>Yapınızı ya da arsanızı yerinde incelemek için sizinle iletişime geçelim.</p>
        <ol class="invite__steps" role="list"><li><span>01</span>Kapsamı birlikte konuşalım</li><li><span>02</span>Keşif gününü belirleyelim</li></ol>
        <a class="btn btn--dark btn--block" href="{P_CONTACT}">Keşif Formuna Git{icon("arrow")}</a>
      </div>
      <div class="map map--card">
        <img src="{PLACEHOLDER}" alt="" width="800" height="1000" loading="lazy" decoding="async">
        <span class="map__btn map__btn--ph">{icon("map")}<span>Harita eklenecek</span></span><!-- TODO: replace with real material from client — harita adresi -->
      </div>
      <p class="contact-m__hours">Çalışma saatleri: {hours}</p>
    </div>
  </div>
</section>'''

    preload = f'<link rel="preload" as="image" href="{first_src}" imagesrcset="{first_srcset}" imagesizes="100vw" fetchpriority="high">'
    body = hero + projects + services + seo + regions + reviews + contact
    return layout("/", "Akı Yapı İnşaat | Mimari Proje, Tadilat ve Renovasyon — İstanbul",
                  "Akı Yapı İnşaat: İstanbul'da mimari proje, tadilat ve renovasyon, ruhsat işlemleri ve anahtar teslim uygulama — tek ekip, şeffaf süreç.",
                  body, ld=[faq_ld(FAQ_HOME)], preload=preload)


def page_projects():
    crumbs = [("Ana Sayfa", "/"), ("Projeler", None)]
    filters_html = ""
    if len(PROJECTS) >= 5:
        f = "".join(f'<button class="filter" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(v)}</button>' for k, v in PROJECT_TYPES)
        filters_html = f'<div class="filters" role="group" aria-label="Proje filtresi">{f}</div><p class="sr-only" id="filter-status" aria-live="polite"></p>'
    cards = "".join(work_card(p, extra=f' data-type="{p["type"]}"') for p in PROJECTS)
    body = page_hero(crumbs, 'Tamamlanan <span class="accent">projelerimiz</span>',
                     "Zekeriyaköy'den İstanbul geneline; butik konutlar, karma kullanımlı yapılar ve renovasyon uygulamaları.", "Projeler")
    body += f'''<section class="section section--paper">
  <div class="container">
    {filters_html}
    <h2 class="sr-only">Proje listesi</h2>
    <div class="works works--3">{cards}</div>
    <!-- TODO: replace with real material from client — yeni projeler ve vaka çalışmaları onaydan sonra eklenecek -->
  </div>
</section>''' + cta_band("Benzer bir proje mi planlıyorsunuz?", "Arsanızı ya da yapınızı anlatın; kapsamı ve ilk adımları birlikte netleştirelim.")
    return layout(P_PROJ, "Projelerimiz | Akı Yapı İnşaat",
                  "Akı Yapı İnşaat projeleri: Zsa.Zsa.Zsu Binası, Demir Trio Binası ve tamamlanan renovasyon uygulamaları.",
                  body, ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("Projeler", P_PROJ)])])


def page_project(p):
    reg = REG[p["region"]]
    path = f'{P_PROJ}{p["slug"]}/'
    crumbs = [("Ana Sayfa", "/"), ("Projeler", P_PROJ), (p["name"], None)]
    facts = [(a, e(b)) for a, b in p["facts"]] + [("Bölge", f'<a href="{P_REG}{reg["slug"]}/">{e(reg["name"])}</a>')]
    hero = page_hero(crumbs, e(p["name"]), "", PTYPE[p["type"]], bg=p["cover"], facts=facts, tall=True, alt=p["name"])
    services = "".join(f'<li><a href="{P_SVC}{s}/">{e(SVC[s]["name"])}</a></li>' for s in p["services"])
    text = "".join(f"<p>{e(t)}</p>" for t in p["text"])
    dl = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in p["facts"])
    others = [x for x in PROJECTS if x["slug"] != p["slug"]][:3]
    others_html = ""
    if others:
        others_html = f'''<div class="subsection">
      <div class="section-head"><div><h2>Diğer projeler</h2></div>{arrow_link(P_PROJ, "Tüm projeler")}</div>
      <div class="works works--3">{"".join(work_card(x) for x in others)}</div>
    </div>'''
    body = hero + f'''<section class="section section--paper">
  <div class="container">
    <div class="section-head"><div>{eyebrow("Proje görselleri")}<h2>Projeden kareler</h2></div><p class="section-head__note">Görsele dokunarak büyütün; oklarla ya da kaydırarak gezinin.</p></div>
    {gallery_html(p)}
  </div>
</section>
<section class="section section--dark">
  <div class="container">
    <div class="project-body">
      <div class="reveal">{eyebrow("Proje hakkında")}<h2>Tasarım ve uygulama</h2><div class="prose">{text}</div></div>
      <aside class="passport reveal" aria-labelledby="passport-title">
        <h2 id="passport-title">Proje künyesi</h2>
        <dl>{dl}</dl>
        <h3>Uygulanan hizmetler</h3><ul class="passport__list" role="list">{services}</ul>
        <!-- TODO: replace with real material from client — vaka çalışması: süre, alan, ekip, müşteri görüşü -->
        <p class="passport__note">Süreç, ölçüler ve müşteri görüşü bu alana eklenecek.</p>
      </aside>
    </div>
    {others_html}
  </div>
</section>
<dialog class="lightbox" id="lightbox" aria-label="Görsel görüntüleyici">
  <img src="data:," alt="">
  <button class="lightbox__btn lightbox__close" type="button" aria-label="Kapat">{icon("close")}</button>
  <button class="lightbox__btn lightbox__prev" type="button" aria-label="Önceki görsel">{icon("left")}</button>
  <button class="lightbox__btn lightbox__next" type="button" aria-label="Sonraki görsel">{icon("chev")}</button>
  <span class="lightbox__count"></span>
</dialog>''' + cta_band(f'{p["name"]} gibi bir yapı mı düşünüyorsunuz?',
               f'{reg["name"]} ya da başka bir bölgedeki projeniz için kapsamı ve takvimi birlikte planlayalım.')
    return layout(path, f'{p["name"]} | Akı Yapı İnşaat Projeleri', p["text"][0][:155], body, og_img=p["cover"],
                  ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("Projeler", P_PROJ), (p["name"], path)])])


def svc_rows(items):
    rows = "".join(f'''<li><a class="row-link reveal" href="{P_SVC}{s["slug"]}/">
  <span class="row-link__icon">{icon(s["icon"])}</span><span class="row-link__name">{e(s["name"])}</span>
  <span class="row-link__desc">{e(s["short"])}</span>{icon("arrow", "row-link__arrow")}</a></li>''' for s in items)
    return f'<ul class="rows" role="list">{rows}</ul>'


def page_services():
    crumbs = [("Ana Sayfa", "/"), ("Hizmetler", None)]
    hero = page_hero(crumbs, 'Mimarlık ve renovasyon <span class="accent">hizmetlerimiz</span>',
                     "Mimari proje, tadilat ve renovasyon, ruhsat işlemleri, anahtar teslim projeler ve gayrimenkul danışmanlığı.",
                     "Hizmetler", bg="trio-on", alt="Demir Trio Binası ön cephe")
    groups = "".join(f'<div class="rows-group"><h2 class="rows-group__title">{e(gname)}</h2>{svc_rows([s for s in SERVICES if s["group"] == gkey])}</div>'
                     for gkey, gname in SERVICE_GROUPS)
    at = SVC["anahtar-teslim"]
    includes = "".join(f"<li>{e(x)}</li>" for x in at["includes"])
    body = hero + f'''<section class="section section--cream"><div class="container">{groups}</div></section>
<section class="section section--paper">
  <div class="container content-grid">
    <div class="reveal">{eyebrow("Anahtar teslim")}<h2>Tek sözleşme, tek muhatap</h2>
      <div class="prose"><p>{e(at["intro"][0])}</p></div>
      <p class="links-row">{arrow_link(P_SVC + "anahtar-teslim/", "Anahtar teslim projeler")}{process_link()}</p></div>
    <aside class="aside reveal"><h3>Pakete dahil olanlar</h3><ul class="check-list" role="list">{includes}</ul></aside>
  </div>
</section>''' + cta_band("Hangi hizmete ihtiyacınız olduğundan emin değil misiniz?", "Kısaca anlatın; doğru kapsamı ve ilk adımı birlikte belirleyelim.")
    return layout(P_SVC, "Hizmetlerimiz | Mimari Proje, Tadilat ve Renovasyon | Akı Yapı",
                  "Akı Yapı hizmetleri: mimari proje, iç mimari, 3D görselleştirme, ruhsat, tadilat ve renovasyon, cephe yenileme, deprem güvenliği, anahtar teslim projeler.",
                  body, og_img="trio-on", ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("Hizmetler", P_SVC)])])


def page_service(s):
    path = f'{P_SVC}{s["slug"]}/'
    gname = dict(SERVICE_GROUPS)[s["group"]]
    crumbs = [("Ana Sayfa", "/"), ("Hizmetler", P_SVC), (s["name"], None)]
    hero = page_hero(crumbs, e(s["h1"]), e(s["lead"]), gname, bg=s["img"], cta=True, alt=s["name"])
    intro = "".join(f"<p>{e(t)}</p>" for t in s["intro"])
    includes = "".join(f"<li>{e(x)}</li>" for x in s["includes"])
    related = [x for x in SERVICES if x["group"] == s["group"] and x["slug"] != s["slug"]][:3]
    if len(related) < 3:
        related += [x for x in SERVICES if x["slug"] != s["slug"] and x not in related][:3 - len(related)]
    rel_projects = [p for p in PROJECTS if s["slug"] in p["services"]]
    rel_projects = (rel_projects + [p for p in PROJECTS if p not in rel_projects])[:3]
    q, a = s["question"]
    body = hero + f'''<section class="section section--paper">
  <div class="container content-grid">
    <div class="reveal">{eyebrow(s["name"])}<h2>Yaklaşımımız</h2><div class="prose">{intro}</div></div>
    <aside class="aside reveal"><h2 class="aside__title">Hizmete dahil olanlar</h2><ul class="check-list" role="list">{includes}</ul></aside>
  </div>
</section>
<section class="section section--cream">
  <div class="container">
    <div class="section-head"><div>{eyebrow("Teknik konular")}<h2>Sonucu belirleyen konular</h2></div></div>
    {points(s["points"])}
  </div>
</section>
<section class="section section--dark">
  <div class="container">
    <div class="section-head"><div>{eyebrow("Projeler")}<h2>Uygulamalarımızdan</h2></div>{arrow_link(P_PROJ, "Tüm projeler")}</div>
    <div class="works works--3">{"".join(work_card(p) for p in rel_projects)}</div>
  </div>
</section>
<section class="section section--paper">
  <div class="container split">
    <div class="reveal"><h2 class="h3-size">Sık sorulan bir soru</h2>{faq_list([(q, a)], open_first=True)}
      <p class="links-row">{arrow_link(P_FAQ, "Tüm sorular")}{process_link()}</p></div>
    <div class="reveal"><h2 class="h3-size">İlgili hizmetler</h2>{link_list([(f'{P_SVC}{x["slug"]}/', x["name"]) for x in related])}</div>
  </div>
</section>''' + cta_band(f'{s["name"]} için keşif planlayalım', "Yapınızı yerinde inceleyip kapsamı ve takvimi birlikte netleştirelim.")
    return layout(path, f'{s["name"]} İstanbul | Akı Yapı İnşaat', s["short"], body, og_img=s["img"],
                  ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("Hizmetler", P_SVC), (s["name"], path)]),
                      {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["short"],
                       "provider": {"@id": SITE["domain"] + "/#org"}, "areaServed": "İstanbul"}])


def page_regions():
    crumbs = [("Ana Sayfa", "/"), ("Bölgeler", None)]
    hero = page_hero(crumbs, 'Hizmet <span class="accent">bölgelerimiz</span>',
                     "İstanbul genelinde; her bölgenin yapı stokuna ve izin süreçlerine göre planlama.",
                     "Bölgeler", bg="karma-1", alt="Tamamlanan konut uygulaması")
    groups = []
    for gkey, gname, gdesc in REGION_GROUPS:
        rows = "".join(f'''<li><a class="row-link row-link--region reveal" href="{P_REG}{r["slug"]}/">
  <span class="row-link__name">{e(r["name"])}</span><span class="row-link__desc">{e(r["lead"])}</span>{icon("arrow", "row-link__arrow")}</a></li>'''
                       for r in REGIONS if r["group"] == gkey)
        groups.append(f'<div class="rows-group"><h2 class="rows-group__title">{e(gname)}</h2><p class="rows-group__desc">{e(gdesc)}</p><ul class="rows" role="list">{rows}</ul></div>')
    body = hero + f'<section class="section section--cream"><div class="container">{"".join(groups)}</div></section>' + \
        cta_band("Bölgenizi listede göremediniz mi?", "İstanbul genelindeki talepleri konuma ve kapsama göre değerlendiriyoruz.", tone="paper")
    return layout(P_REG, "Hizmet Bölgeleri | İstanbul Mimarlık ve Renovasyon | Akı Yapı",
                  "Akı Yapı İnşaat hizmet bölgeleri: Zekeriyaköy, Uskumruköy, Kilyos, Bahçeköy, Göktürk, Tarabya, Yeniköy, İstinye, Beşiktaş ve İstanbul geneli.",
                  body, og_img="karma-1", ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("Bölgeler", P_REG)])])


def page_region(r):
    path = f'{P_REG}{r["slug"]}/'
    n = r["name"]
    crumbs = [("Ana Sayfa", "/"), ("Bölgeler", P_REG), (n, None)]
    reg_projects = [p for p in PROJECTS if p["region"] == r["slug"]]
    cover = reg_projects[0]["cover"] if reg_projects else "trio-on"
    hero = page_hero(crumbs, f'{e(n)} <span class="accent">mimarlık ve renovasyon</span>', e(r["lead"]), "Bölge", bg=cover, cta=True, alt=n)
    key_svcs = [(f'{P_SVC}{k}/', SVC[k]["name"]) for k in KEY_SERVICES] + [(P_SVC, "Tüm hizmetler")]
    others = [(f'{P_REG}{x["slug"]}/', x["name"]) for x in REGIONS if x["slug"] != r["slug"]]
    q, a = r["question"]
    projects_html = ""
    if reg_projects:
        projects_html = f'''<section class="section section--dark">
  <div class="container">
    <div class="section-head"><div>{eyebrow("Bölgedeki projeler")}<h2>{e(n)} projelerimiz</h2></div></div>
    <div class="works works--3">{"".join(work_card(p) for p in reg_projects)}</div>
  </div>
</section>'''
    body = hero + f'''<section class="section section--paper">
  <div class="container content-grid">
    <div class="reveal">{eyebrow(n)}<h2>Bölgeye özel yaklaşım</h2><div class="prose"><p>{e(r["intro"])}</p></div></div>
    <aside class="aside reveal"><h2 class="aside__title">Öne çıkan hizmetler</h2>{link_list(key_svcs)}</aside>
  </div>
</section>
<section class="section section--cream">
  <div class="container">
    <div class="section-head"><div>{eyebrow("Bölge notları")}<h2>Dikkat ettiğimiz konular</h2></div></div>
    {points(r["notes"])}
  </div>
</section>''' + projects_html + f'''<section class="section section--paper">
  <div class="container split">
    <div class="reveal"><h2 class="h3-size">Sık sorulan bir soru</h2>{faq_list([(q, a)], open_first=True)}
      <p class="links-row">{arrow_link(P_FAQ, "Tüm sorular")}{process_link()}</p></div>
    <div class="reveal"><h2 class="h3-size">Diğer bölgeler</h2>{link_list(others, "link-list link-list--2col")}</div>
  </div>
</section>''' + cta_band(f"{n} için keşif planlayalım", "Yapınızı yerinde görüp bölgenin koşullarına göre bir yol haritası çıkaralım.")
    return layout(path, f'{n} Mimarlık, Tadilat ve Renovasyon | Akı Yapı',
                  f'{n}: mimari proje, tadilat ve renovasyon. {r["lead"]}',
                  body, og_img=cover, ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("Bölgeler", P_REG), (n, path)])])


def page_about():
    crumbs = [("Ana Sayfa", "/"), ("Hakkımızda", None)]
    hero = page_hero(crumbs, 'Estetik ve <span class="accent">güvenli yapılar</span>',
                     "Akı Yapı olarak estetik, huzurlu, kaliteli ve güvenli butik yapılar projelendiriyor ve inşa ediyoruz.",
                     "Hakkımızda", bg="trio", alt="Demir Trio Binası")
    works = "".join(work_card(p) for p in PROJECTS[:3])
    items = []
    if HAS_PHONE:
        items.append(f'<li><a href="tel:{SITE["phone_href"]}">{icon("phone")}{e(SITE["phone"])}</a></li>')
    if HAS_WA:
        items.append(f'<li><a href="{wa_link()}" target="_blank" rel="noopener">{icon("wa")}WhatsApp</a></li>')
    if HAS_MAIL:
        items.append(f'<li><a href="mailto:{SITE["email"]}">{icon("mail")}{e(SITE["email"])}</a></li>')
    if not items:  # müşteri bilgileri gelene kadar yalnızca iletişim sayfasına yönlendir
        items.append(f'<li><a href="{P_CONTACT}">{icon("arrow")}İletişim sayfası</a></li><li>{ph("Telefon ve e-posta eklenecek")}</li>')
    strip_items = f'<ul class="strip__list" role="list">{"".join(items)}</ul>'
    body = hero + f'''<section class="section section--paper">
  <div class="container about-intro">
    <div class="about-intro__img reveal">{img("kesit", "Modern konut kesit illüstrasyonu", sizes="(min-width: 1024px) 560px, 100vw")}</div>
    <div class="reveal">{eyebrow("Akı Yapı İnşaat")}<h2>Tasarımdan teslime tek ekip</h2>
      <div class="prose"><p>Akı Yapı olarak estetik ve huzuru bir arada sunan, yüksek kaliteli ve güvenli butik yaşam alanları projelendirip inşa ediyoruz. Yaşam kalitenizi artırmayı hedefleyen vizyonumuzla hayalinizdeki mekânları gerçeğe dönüştürüyoruz.</p>
      <p>Mevcut alanlarınızı modern çağın gereksinimlerine göre yenilerken, tüm ruhsat ve yasal işlemler sürecini sizin adınıza takip ederek bürokratik yükleri ortadan kaldırıyoruz.</p>
      <p>Müşteri memnuniyetini odağımıza alarak sunduğumuz anahtar teslim projelerde bütçe ve zaman planlamasına sadık kalıyor, tasarımdan teslime kadar her aşamada şeffaf bir süreç yürütüyoruz.</p></div>
      <!-- TODO: replace with real material from client — kuruluş yılı, ekip, sertifikalar (yalnızca gerçek bilgiler) -->
    </div>
  </div>
</section>
<section class="section section--cream">
  <div class="container">
    <div class="section-head"><div>{eyebrow("Neden Akı Yapı?")}<h2>İlkelerimiz</h2></div></div>
    {points(ABOUT_VALUES, "points--4")}
  </div>
</section>
<section class="section section--dark" id="surec">
  <div class="container">
    <div class="section-head"><div>{eyebrow("Süreç")}<h2>Nasıl Çalışıyoruz?</h2></div><p class="section-head__lead">Beş net aşama. Her adımda kapsamı, takvimi ve sıradaki kararı bilirsiniz.</p></div>
    {timeline()}
  </div>
</section>
<section class="section section--cream">
  <div class="container">
    <div class="section-head"><div>{eyebrow("Projeler")}<h2>Seçilmiş işler</h2></div>{arrow_link(P_PROJ, "Tüm projeler")}</div>
    <div class="works works--3">{works}</div>
  </div>
</section>
<section class="section section--paper section--sm">
  <div class="container strip">
    <h2 class="strip__title">Bizimle iletişime geçin</h2>
    {strip_items}
  </div>
</section>'''
    return layout(P_ABOUT, "Hakkımızda | Akı Yapı İnşaat Ticaret Ltd. Şti.",
                  "Akı Yapı İnşaat: estetik, huzurlu, kaliteli ve güvenli butik yapılar. Mimari proje, renovasyon, ruhsat ve anahtar teslim uygulama.",
                  body, og_img="trio", ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("Hakkımızda", P_ABOUT)])])


def fmt_date(d):
    months = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
    y, m, dd = d.split("-")
    return f"{int(dd)} {months[int(m) - 1]} {y}"


def post_card(p, featured=False, compact=False):
    sizes = "(min-width: 900px) 640px, 100vw" if featured else SIZES_THIRD
    excerpt = "" if compact else f'<span class="post-card__excerpt">{e(p["excerpt"])}</span>'
    return f'''<a class="post-card{" post-card--featured" if featured else ""} reveal" href="{P_BLOG}{p["slug"]}/">
  <span class="post-card__img">{img(p["img"], p["title"], sizes=sizes)}</span>
  <span class="post-card__body"><span class="post-card__meta">{e(p["cat"])}</span><h3>{e(p["title"])}</h3>{excerpt}</span>
</a>'''


def page_blog():
    crumbs = [("Ana Sayfa", "/"), ("Rehber", None)]
    hero = page_hero(crumbs, 'Mimarlık ve renovasyon <span class="accent">rehberi</span>', "Tadilat, ruhsat, deprem güvenliği ve akıllı binalar üzerine pratik bilgiler.", "Rehber")
    posts = post_card(POSTS[0], True) + "".join(post_card(p) for p in POSTS[1:])
    body = hero + f'''<section class="section section--paper"><div class="container">
  <div class="section-head"><div><h2>Tüm yazılar</h2></div></div>
  <div class="posts">{posts}</div></div></section>''' + \
        cta_band("Yapınız hakkında bir sorunuz mu var?", "Yazılarda yanıtını bulamadığınız konuyu bize iletin; yapınız özelinde değerlendirelim.")
    return layout(P_BLOG, "Rehber | Mimarlık, Tadilat ve Renovasyon Yazıları | Akı Yapı",
                  "Tadilat mı renovasyon mu, tadilat ruhsatı, depreme dayanıklı yapı ve akıllı bina üzerine rehber yazılar.",
                  body, og_img="cizim", ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("Rehber", P_BLOG)])])


def page_post(p):
    path = f'{P_BLOG}{p["slug"]}/'
    crumbs = [("Ana Sayfa", "/"), ("Rehber", P_BLOG), (p["title"], None)]
    hero = page_hero(crumbs, e(p["title"]), e(p["excerpt"]), f'{p["cat"]} · {fmt_date(p["date"])} · {p["read"]}', bg=p["img"], alt=p["title"])
    body_html = "".join(f"<{t}>{e(x)}</{t}>" for t, x in p["body"])
    i = next(n for n, x in enumerate(POSTS) if x["slug"] == p["slug"])
    more = [POSTS[(i + 1) % len(POSTS)], POSTS[(i + 2) % len(POSTS)]]
    body = hero + f'''<section class="section section--paper">
  <article class="container article"><div class="prose">{body_html}</div></article>
</section>
<section class="section section--cream">
  <div class="container">
    <div class="section-head"><div>{eyebrow("Rehberden")}<h2>Diğer yazılar</h2></div>{arrow_link(P_BLOG, "Tüm yazılar")}</div>
    <div class="posts posts--2">{"".join(post_card(x, compact=True) for x in more)}</div>
  </div>
</section>''' + cta_band("Bu konuyu yapınız özelinde konuşalım", p["cta"], tone="paper")
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "datePublished": p["date"], "inLanguage": "tr-TR",
          "image": abs_u(p["img"]), "author": {"@type": "Organization", "name": SITE["legal"]}, "publisher": {"@id": SITE["domain"] + "/#org"}}
    return layout(path, f'{p["title"]} | Akı Yapı Rehber', p["excerpt"], body, og_img=p["img"],
                  ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("Rehber", P_BLOG), (p["title"], path)]), ld])


def page_faq():
    crumbs = [("Ana Sayfa", "/"), ("SSS", None)]
    hero = page_hero(crumbs, 'Sıkça sorulan <span class="accent">sorular</span>', "Süreç, maliyet, ruhsat ve güvenlik hakkında en çok sorulanlar.", "SSS")
    groups = "".join(f'<div class="faq-group reveal"><h2>{e(g)}</h2>{faq_list(items)}</div>' for g, items in FAQ_ALL)
    all_items = [x for _, items in FAQ_ALL for x in items]
    body = hero + f'''<section class="section section--paper">
  <div class="container content-grid">
    <div>{groups}</div>
    <aside class="aside aside--sticky reveal"><h2 class="aside__title">Sorunuz burada yok mu?</h2><p>Bize yazın ya da arayın; en kısa sürede yanıtlayalım.</p>
      {btn_contact("İletişime geçin", "btn btn--primary btn--block")}
      {wa_button("btn btn--outline btn--block", "WhatsApp", "Merhaba, bir sorum var.")}</aside>
  </div>
</section>'''
    return layout(P_FAQ, "Sıkça Sorulan Sorular | Akı Yapı İnşaat",
                  "Tadilat, renovasyon, mimari proje, ruhsat ve anahtar teslim süreç hakkında sıkça sorulan sorular.",
                  body, ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("SSS", P_FAQ)]), faq_ld(all_items)])


def lead_form():
    type_opts = "".join(f'<option>{e(s["name"])}</option>' for s in SERVICES) + "<option>Diğer</option>"
    reg_opts = "".join(f'<option>{e(r["name"])}</option>' for r in REGIONS) + "<option>Diğer</option>"
    req = '<span class="req" aria-hidden="true">*</span>'
    wa_secondary = (f'<button class="btn btn--text" type="submit" name="channel" value="wa">{icon("wa")}WhatsApp ile gönder</button>'
                    if HAS_WA else "")
    note = ("Gönderdiğinizde e-posta ya da WhatsApp uygulamanız hazır mesajla açılır."
            if (HAS_MAIL or HAS_WA) else
            "Tasarım önizlemesi: form gönderimi, iletişim bilgileri eklendiğinde etkinleşecek.")
    return f'''<form class="form lead-form" data-topic="İletişim" novalidate>
  <h2 class="form__title">Keşif talebi</h2>
  <p class="form__hint"><span aria-hidden="true">*</span> işaretli alanlar zorunludur.</p>
  <div class="form__grid">
    <div class="field"><label for="f-name">Ad soyad {req}</label>
      <input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="e-name">
      <p class="field__error" id="e-name">Lütfen adınızı ve soyadınızı yazın.</p></div>
    <div class="field"><label for="f-phone">Telefon {req}</label>
      <input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="e-phone">
      <p class="field__error" id="e-phone">Lütfen geçerli bir telefon numarası yazın.</p></div>
    <div class="field"><label for="f-type">Hizmet {req}</label>
      <select id="f-type" name="type" required aria-describedby="e-type"><option value="">Seçin</option>{type_opts}</select>
      <p class="field__error" id="e-type">Lütfen bir hizmet seçin.</p></div>
    <div class="field"><label for="f-reg">Bölge</label>
      <select id="f-reg" name="region"><option value="">Seçin</option>{reg_opts}</select></div>
    <div class="field field--full"><label for="f-note">Mesajınız</label>
      <textarea id="f-note" name="note" rows="4"></textarea></div>
    <div class="field field--full consent">
      <input id="f-kvkk" name="consent" type="checkbox" required aria-describedby="e-kvkk">
      <label for="f-kvkk">Kişisel verilerimin, talebime dönüş yapılması amacıyla 6698 sayılı KVKK kapsamında işlenmesini kabul ediyorum. {req}</label>
      <!-- TODO: replace with real material from client — KVKK Aydınlatma Metni bağlantısı -->
      <p class="field__error" id="e-kvkk">Devam etmek için onay vermeniz gerekiyor.</p></div>
  </div>
  <div class="form__actions">
    <button class="btn btn--primary" type="submit" name="channel" value="mail">Talebi gönder{icon("arrow")}</button>
    {wa_secondary}
  </div>
  <p class="form__status" id="form-status" role="status" aria-live="polite"></p>
  <p class="form__note">{note}</p>
</form>'''


def page_contacts():
    crumbs = [("Ana Sayfa", "/"), ("İletişim", None)]
    hero = page_hero(crumbs, 'Projenizi <span class="accent">konuşalım</span>',
                     "Arayın, yazın ya da formu doldurun; kapsamı konuşup keşif için bir gün belirleyelim.", "İletişim", bg="zsa", alt="Zsa.Zsa.Zsu Binası")
    prepare = ["Tapu ya da imar bilgisi (varsa)", "Mevcut proje ve çizimler", "Yapının farklı açılardan fotoğrafları", "Beğendiğiniz örnekler", "Yaklaşık bütçe ve takvim"]
    regs = [(f'{P_REG}{r["slug"]}/', r["name"]) for r in REGIONS]
    body = hero + f'''<section class="section section--paper">
  <div class="container contact-page">
    <div class="contact-page__info">
      <h2>Doğrudan ulaşın</h2>
      {contact_rows()}
      {visit_card()}
    </div>
    <div class="contact-page__form">{lead_form()}</div>
  </div>
</section>
<section class="section section--cream">
  <div class="container split">
    <div class="reveal">{eyebrow("Keşiften önce")}<h2>Hazırlamanız faydalı olanlar</h2><ul class="check-list" role="list">{"".join(f"<li>{e(x)}</li>" for x in prepare)}</ul></div>
    <div class="reveal">{eyebrow("Bölgeler")}<h2>Nerelere geliyoruz?</h2>{link_list(regs, "link-list link-list--2col")}</div>
  </div>
</section>'''
    return layout(P_CONTACT, "İletişim | Akı Yapı İnşaat — İstanbul",
                  "Akı Yapı İnşaat ile iletişime geçin: mimari proje, tadilat ve renovasyon talepleriniz için keşif formu.",
                  body, ld=[breadcrumbs_ld([("Ana Sayfa", "/"), ("İletişim", P_CONTACT)])])


def page_404():
    body = f'''<section class="notfound"><div class="container">{eyebrow("Hata 404")}<h1>Sayfa bulunamadı</h1>
  <p>Aradığınız sayfa taşınmış ya da kaldırılmış olabilir.</p>
  <div class="hero__ctas"><a class="btn btn--light" href="/">Ana sayfaya dönün{icon("arrow")}</a>
  <a class="btn btn--ghost" href="{P_PROJ}">Projeleri görün</a></div></div></section>'''
    return layout("/404.html", "Sayfa bulunamadı | Akı Yapı", "Sayfa bulunamadı.", body)


# ============================================================== derleme
_ATTR = re.compile(r'(href|src|data-src|data-lightbox)="/(?!/)([^"#]*)(#[^"]*)?"')
_SRCSET = re.compile(r'(srcset|data-srcset|imagesrcset)="([^"]*)"')


def relativize(content, depth):
    """Kök-göreli yolları sayfaya göre göreli yapar ("/projeler/" -> "../projeler/index.html").
    Böylece site hem sunucuda hem de dosyadan (file://) açıldığında çalışır."""
    prefix = "../" * depth

    def repl(m):
        attr, path, frag = m.group(1), m.group(2), m.group(3) or ""
        if attr == "href" and (path == "" or path.endswith("/")):
            path += "index.html"
        return f'{attr}="{prefix}{path}{frag}"'

    def repl_set(m):
        parts = []
        for item in m.group(2).split(","):
            item = item.strip()
            if item.startswith("/") and not item.startswith("//"):
                item = prefix + item[1:]
            parts.append(item)
        return f'{m.group(1)}="{", ".join(parts)}"'
    return _SRCSET.sub(repl_set, _ATTR.sub(repl, content))


def write(path, content):
    out = DIST / path.strip("/") / "index.html" if not path.endswith(".html") else DIST / path.strip("/")
    depth = len(out.relative_to(DIST).parts) - 1
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(relativize(content, depth), encoding="utf-8")
    return path


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "assets", DIST / "assets")

    pages = [write("/", page_home()), write(P_PROJ, page_projects()), write(P_SVC, page_services()),
             write(P_REG, page_regions()), write(P_ABOUT, page_about()), write(P_BLOG, page_blog()),
             write(P_FAQ, page_faq()), write(P_CONTACT, page_contacts())]
    pages += [write(f'{P_PROJ}{p["slug"]}/', page_project(p)) for p in PROJECTS]
    pages += [write(f'{P_SVC}{s["slug"]}/', page_service(s)) for s in SERVICES]
    pages += [write(f'{P_REG}{r["slug"]}/', page_region(r)) for r in REGIONS]
    pages += [write(f'{P_BLOG}{p["slug"]}/', page_post(p)) for p in POSTS]
    write("/404.html", page_404())

    today = date.today().isoformat()
    urls = "".join(f"<url><loc>{SITE['domain']}{p}</loc><lastmod>{today}</lastmod></url>" for p in pages)
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>', encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE['domain']}/sitemap.xml\n", encoding="utf-8")
    print(f"Tamam: {len(pages) + 1} sayfa -> {DIST}")


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        import functools
        import http.server
        import webbrowser
        port = 8000
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(DIST))
        print(f"Site: http://localhost:{port}  (durdurmak için Ctrl+C)")
        webbrowser.open(f"http://localhost:{port}")
        http.server.ThreadingHTTPServer(("", port), handler).serve_forever()
