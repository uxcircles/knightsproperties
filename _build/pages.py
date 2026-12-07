#!/usr/bin/env python3
"""Build the Knights Properties concept site.

    python3 _build/pages.py

English at /, Simplified Chinese at /sc/, Traditional Chinese (Hong Kong) at /zh/.
Content is written as L(english, simplified[, traditional]). When the traditional text is
left out it is converted from the simplified text with OpenCC (s2hk), then a few words are
switched to Hong Kong property vocabulary (see HK below).
No dependencies beyond the vendored OpenCC in _build/vendor.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "vendor"))
from opencc import OpenCC  # noqa: E402

S2HK = OpenCC("s2hk")
HK = [("看房", "睇樓"), ("房產", "物業"), ("説", "說"), ("裏", "裡")]
V = "8"  # cache-bust: bump on every CSS/JS change

# ---------------------------------------------------------------- languages
LANGS = [
    # code, path prefix, html lang, label in switch
    ("en", "", "en-GB", "EN"),
    ("sc", "sc/", "zh-Hans", "简体"),
    ("zh", "zh/", "zh-Hant-HK", "繁體"),
]


class L:
    def __init__(self, en, sc, tc=None):
        self.en, self.sc, self._tc = en, sc, tc

    @property
    def tc(self):
        if self._tc is not None:
            return self._tc
        t = S2HK.convert(self.sc)
        for a, b in HK:
            t = t.replace(a, b)
        return t

    def get(self, lang):
        return {"en": self.en, "sc": self.sc, "zh": self.tc}[lang]


def t(x, lang):
    """Resolve L objects (and lists/strings) for a language."""
    if isinstance(x, L):
        return x.get(lang)
    if isinstance(x, (list, tuple)):
        return "".join(t(i, lang) for i in x)
    return x


# ---------------------------------------------------------------- facts (sources in README)
PHONE = "03333 444 994"
TEL = "tel:+443333444994"
EMAIL = "info@knightsproperties.co.uk"
WECHAT = "Jimmy_KP"
OFFICIAL = "https://www.knightsproperties.co.uk/"
ZOOPLA_SALE = "https://www.zoopla.co.uk/for-sale/branch/knights-lettings-and-property-sales-london-153143"
ZOOPLA_LET = "https://www.zoopla.co.uk/to-rent/branch/knights-lettings-and-property-sales-london-153143/?page_size=50"
PRIVACY = "https://www.knightsproperties.co.uk/images/kpro/misc/WEBSITE_PRIVACY_COOKIE_POLICY_Oct_2023.pdf"
UXC = "https://ux-circles.com/professionals"
OFFICE = [-0.1282, 51.4822]  # Carnation Way, Thames City (OSM)

# ---------------------------------------------------------------- the signature: the logo's disc and rooftops
HOUSES = ("M8 100V58L23 42L27 46V39H31V50L37 56V100Z"
          "M41 100V36L52 16L56 22V15H60V28L63 33V100Z"
          "M67 100V46L79 28L84 35V29H88V41L94 49V100Z")
_mask_n = [0]


def mark(cls="", label=None):
    _mask_n[0] += 1
    mid = f"kpm{_mask_n[0]}"
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="0 0 100 100" {aria}><defs><mask id="{mid}">'
            f'<rect width="100" height="100" fill="#fff"/><path d="{HOUSES}" transform="translate(0 12)" fill="#000"/></mask></defs>'
            f'<circle cx="50" cy="48" r="46" fill="#d89329" mask="url(#{mid})"/></svg>')


def roofline():
    """A thin line of rooftops, taken from the three houses in the logo, repeated."""
    d, x = ["M0 33"], 0
    shapes = [(46, 14, 34), (60, 4, 22), (52, 10, 28)]
    i = 0
    while x < 1200:
        w, peak, eave = shapes[i % 3]
        d.append(f"H{x + 6}V{eave}L{x + w // 2} {peak}L{x + w - 6} {eave}V33")
        x += w + 8
        i += 1
    d.append("H1200")
    return (f'<svg class="roofline" viewBox="0 0 1200 34" preserveAspectRatio="none" aria-hidden="true">'
            f'<path d="{"".join(d)}"/></svg>')


PIN = ('<svg viewBox="0 0 44 44" width="44" height="44"><circle cx="22" cy="22" r="21" fill="#141215" stroke="#d89329" stroke-width="2"/>'
       '<g transform="translate(7 6) scale(.3)"><defs><mask id="pinm"><rect width="100" height="100" fill="#fff"/>'
       f'<path d="{HOUSES}" transform="translate(0 12)" fill="#000"/></mask></defs><circle cx="50" cy="48" r="46" fill="#d89329" mask="url(#pinm)"/></g></svg>')

ICON = {
    "phone": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M9 4C4.6 4 1 7 1 10.7c0 2.1 1.2 4 3 5.2L3.3 18l2.7-1.4c.9.3 2 .4 3 .4h.4a5.6 5.6 0 0 1-.2-1.4c0-3.6 3.5-6.4 7.7-6.4h.4C16.4 6.2 13 4 9 4zm7.2 6.4c-3.6 0-6.4 2.3-6.4 5.2s2.8 5.2 6.4 5.2c.8 0 1.6-.1 2.3-.4l2.1 1.1-.5-1.8c1.5-1 2.5-2.5 2.5-4.1 0-2.9-2.9-5.2-6.4-5.2z"/></svg>',
    "tick": '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7.5l3 3 7-7" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
}

# ---------------------------------------------------------------- shared text
NAV = [
    ("selling", L("Sell", "卖房", "賣樓")),
    ("landlords", L("Let", "出租", "放租")),
    ("tenants", L("Rent", "租房", "租樓")),
    ("about", L("About", "关于我们")),
    ("contact", L("Contact", "联系我们")),
]
TXT = {
    "skip": L("Skip to content", "跳到正文"),
    "concept": L(f'Redesign concept. Not the official Knights Properties website. <a href="{OFFICIAL}" rel="noopener">Visit the real site</a>',
                 f'重新设计概念，并非 Knights Properties 官方网站。<a href="{OFFICIAL}" rel="noopener">前往官方网站</a>'),
    "by": L(f'<span class="concept-long">Designed by </span><a href="{UXC}" rel="noopener">UX CIRCLES ↗</a>', f'<span class="concept-long">由 </span><a href="{UXC}" rel="noopener">UX CIRCLES ↗</a><span class="concept-long"> 设计</span>'),
    "short": L(f'<a href="{OFFICIAL}" rel="noopener">Not the official site</a>', f'<a href="{OFFICIAL}" rel="noopener">非官方网站</a>'),
    "tag": L("Lettings &amp; property sales · Nine Elms", "伦敦物业买卖及出租"),
    "menu": L("Menu", "菜单"),
    "call": L("Call", "致电"),
    "wechat": L("WeChat", "微信"),
    "valuation": L("Free valuation", "免费估价"),
}

JS_T = {
    "wechatCopied": L(f"WeChat ID copied: {WECHAT}. Open WeChat and search for it to add us",
                      f"已复制微信号 {WECHAT}，打开微信搜索即可添加"),
    "wechatManual": L(f"Our WeChat ID is {WECHAT}", f"我们的微信号是 {WECHAT}"),
    "cmpMore": L("At {x}% + VAT that agent would charge {t}, which is {d} more than Option 1",
                 "按 {x}% + VAT 计算，该中介收费 {t}，比方案一多 {d}"),
    "cmpLess": L("At {x}% + VAT that agent would charge {t}", "按 {x}% + VAT 计算，该中介收费 {t}"),
    "exVat": L("{v} before VAT", "不含 VAT 为 {v}"),
    "minApplied": L("The minimum commission of {m} applies", "适用最低佣金 {m}"),
    "ofRent": L("{p}% of {t} total rent, including VAT", "总租金 {t} 的 {p}%，含 VAT"),
    "required": L("Please fill this in", "请填写此项"),
    "badEmail": L("Please check the email address", "请检查电邮地址"),
    "oneContact": L("Please give a phone number or an email address", "请留下电话或电邮，至少一项"),
    "mailOpened": L("Your email app should open with the message ready to send",
                    "电邮程序应已打开，内容已填好，确认后发送即可"),
    "sentFrom": L("(Sent from the Knights Properties concept website)", "（来自 Knights Properties 概念网站）"),
}


# ---------------------------------------------------------------- layout
def head(lang, page, title, desc, base):
    hl = dict((c, h) for c, _, h, _ in LANGS)[lang]
    alts = "".join(
        f'<link rel="alternate" hreflang="{h.split("-HK")[0] if c != "zh" else "zh-Hant"}" href="https://uxcircles.github.io/knightsproperties/{p}{page_file(page)}">'
        for c, p, h, _ in LANGS)
    zhcss = f'<link rel="stylesheet" href="{base}assets/css/zh-fonts.css?v={V}">' if lang != "en" else ""
    preload = (f'<link rel="preload" href="{base}assets/fonts/RobotoSlab.woff2" as="font" type="font/woff2" crossorigin>'
               f'<link rel="preload" href="{base}assets/fonts/DMMono-400.woff2" as="font" type="font/woff2" crossorigin>')
    return f"""<!DOCTYPE html>
<html lang="{hl}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#141215">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{base}assets/img/favicon-64.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
{alts}
{preload}
<link rel="stylesheet" href="{base}assets/css/site.css?v={V}">
{zhcss}
</head>
"""


def page_file(page):
    return "" if page == "index" else f"{page}.html"


def lang_switch(lang, page, base):
    out = []
    for c, p, h, lab in LANGS:
        cur = ' aria-current="true"' if c == lang else ""
        out.append(f'<a href="{base}{p}{page_file(page) or "./"}" hreflang="{h}" lang="{h}"{cur}>{lab}</a>')
    return '<div class="langs">' + "".join(out) + "</div>"


def header(lang, page, base, pre):
    nav = "".join(
        f'<li><a href="{pre}{k}.html"{" aria-current=\"page\"" if k == page else ""}>{t(lab, lang)}</a></li>'
        for k, lab in NAV)
    return f"""<body>
<a class="skip" href="#main">{t(TXT["skip"], lang)}</a>
<div class="concept"><div class="wrap"><p><span class="concept-tag"><span class="concept-long">Concept / 概念</span><span class="concept-short">{t(L("Concept", "概念"), lang)}</span></span><span class="concept-long">{t(TXT["concept"], lang)}</span><span class="concept-short">{t(TXT["short"], lang)}</span></p><p class="concept-by">{t(TXT["by"], lang)}</p></div></div>
<header class="site-head"><div class="wrap">
<a class="brand" href="{pre}./">{mark(label="Knights Properties")}<span><b>KNIGHTS PROPERTIES</b><small>{t(TXT["tag"], lang)}</small></span></a>
<nav aria-label="{t(L('Main', '主菜单'), lang)}"><ul class="nav">{nav}</ul></nav>
{lang_switch(lang, page, base)}
<a class="head-call" href="{TEL}">{ICON["phone"]}<span>{PHONE}</span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span><b class="sr">{t(TXT["menu"], lang)}</b></button>
</div></header>
<div class="drawer" id="drawer"><ul>{nav}</ul>{lang_switch(lang, page, base)}<a class="head-call" href="{TEL}">{ICON["phone"]}<span>{PHONE}</span></a></div>
<main id="main">
"""


def footer(lang, page, base, pre):
    links = "".join(f'<li><a href="{pre}{k}.html">{t(lab, lang)}</a></li>' for k, lab in NAV)
    js_t = json.dumps({k: t(v, lang) for k, v in JS_T.items()}, ensure_ascii=False)
    return f"""</main>
<footer class="site-foot"><div class="wrap">
<div class="foot-grid">
<div><a class="brand" href="{pre}./">{mark()}<span><b>KNIGHTS PROPERTIES</b><small>Knights Lettings &amp; Property Sales Ltd</small></span></a>
<address style="font-style:normal">Thames City, 8 Carnation Way<br>London SW8 5FS</address></div>
<div><h2>{t(L('PAGES', '页面'), lang)}</h2><ul>{links}</ul></div>
<div><h2>{t(L('TALK TO US', '联系'), lang)}</h2><ul>
<li><a href="{TEL}" class="num">{PHONE}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{t(L('WeChat', '微信'), lang)} <span class="num">{WECHAT}</span></li>
<li><a href="{ZOOPLA_SALE}" rel="noopener">{t(L('Homes for sale on Zoopla', 'Zoopla 上的出售房源'), lang)}</a></li>
<li><a href="{ZOOPLA_LET}" rel="noopener">{t(L('Homes to rent on Zoopla', 'Zoopla 上的出租房源'), lang)}</a></li>
</ul></div>
<div><h2>{t(L('LANGUAGES', '语言'), lang)}</h2><p>{t(L('English, Cantonese and Mandarin spoken in the office', '办公室可用英语、粤语及普通话沟通'), lang)}</p>
<div class="foot-langs">{lang_switch(lang, page, base)}</div></div>
</div>
<div class="regs">
<span>{t(L('Property Redress Scheme membership', 'Property Redress Scheme 会员编号'), lang)} <span class="num">PRS038529</span></span>
<span>{t(L('Client Money Protect membership', 'Client Money Protect 会员编号'), lang)} <span class="num">CMP011744</span></span>
<a href="{PRIVACY}" rel="noopener">{t(L('Privacy and cookie policy (official site)', '隐私及 Cookie 政策（官方网站）'), lang)}</a>
<span>{t(L('Unofficial redesign concept by UX CIRCLES', 'Unofficial redesign concept by UX CIRCLES · 非官方重新设计概念'), lang)}</span>
</div>
</div></footer>
<nav class="actbar" aria-label="{t(L('Quick actions', '快捷操作'), lang)}">
<a href="{TEL}">{ICON["phone"]}{t(TXT["call"], lang)}</a>
<button type="button" data-wechat="{WECHAT}">{ICON["chat"]}{t(TXT["wechat"], lang)}</button>
<a class="go" href="{pre}contact.html#valuation">{t(TXT["valuation"], lang)}</a>
</nav>
<script>window.KP_T={js_t};</script>
<script src="{base}assets/js/site.js?v={V}" defer></script>
{f'<script src="{base}assets/js/map.js?v={V}" defer></script>' if page in ("index", "contact") else ""}
</body>
</html>
"""


# ---------------------------------------------------------------- components
def calc(lang, default="sell", pre=""):
    sel_s = default == "sell"
    svc = [
        ("let", L("Letting service", "只找租客"), "12%", True),
        ("managed", L("Fully managed", "全权管理"), "14.4%", False),
        ("short", L("Short let", "短租"), "24%", False),
    ]
    radios = "".join(
        f'<label><span class="svc"><input type="radio" name="svc" value="{v}"{" checked" if c else ""}>{t(n, lang)}</span>'
        f'<span class="num">{r}</span></label>' for v, n, r, c in svc)
    return f"""<div class="calc" id="calc">
<div class="calc-tabs" role="tablist" aria-label="{t(L('Fee calculator', '费用计算'), lang)}">
<button role="tab" id="tab-sell" aria-controls="panel-sell" aria-selected="{str(sel_s).lower()}" tabindex="{0 if sel_s else -1}">{t(L('Selling', '卖房', '賣樓'), lang)}</button>
<button role="tab" id="tab-let" aria-controls="panel-let" aria-selected="{str(not sel_s).lower()}" tabindex="{-1 if sel_s else 0}">{t(L('Letting', '出租', '放租'), lang)}</button>
</div>
<div class="calc-panel" id="panel-sell" role="tabpanel" aria-labelledby="tab-sell"{"" if sel_s else " hidden"}>
<div class="field"><label for="sale-price">{t(L('Asking price', '叫价'), lang)}</label>
<div class="money"><span>£</span><input id="sale-price" inputmode="decimal" autocomplete="off" value="450,000"></div></div>
<div class="results" aria-live="polite">
<div class="res" id="res-o1"><b>{t(L('Option 1 · fixed fee', '方案一 · 固定收费'), lang)}</b><span class="num" id="o1">£1,320</span>
<small>{t(L('£550 + VAT to start, £550 + VAT on completion. Shown including VAT', '开始时 £550 + VAT，成交时 £550 + VAT。上面金额已含 VAT'), lang)}</small></div>
<div class="res" id="res-o2"><b>{t(L('Option 2 · 1.5%, no sale no fee', '方案二 · 1.5%，不成交不收费'), lang)}</b><span class="num" id="o2">£6,750</span>
<small>{t(L('Paid on completion. <span id="o2v" class="num">£8,100</span> if VAT is added (to be confirmed by Knights)', '成交时支付。如另加 VAT 则为 <span id="o2v" class="num">£8,100</span>（有待 Knights 确认）'), lang)}</small></div>
</div>
<div class="compare"><label for="other-rate">{t(L("Another agent's fee", '其他中介收费'), lang)}</label>
<div class="money"><input id="other-rate" inputmode="decimal" autocomplete="off" placeholder="2"><span class="suffix">%</span></div><span>+ VAT</span>
<output for="other-rate sale-price" id="cmp-out"></output></div>
</div>
<div class="calc-panel" id="panel-let" role="tabpanel" aria-labelledby="tab-let"{" hidden" if sel_s else ""}>
<div class="row2">
<div class="field"><label for="rent">{t(L('Rent per month', '月租'), lang)}</label><div class="money"><span>£</span><input id="rent" inputmode="decimal" autocomplete="off" value="2,200"></div></div>
<div class="field"><label for="months">{t(L('Months', '租期（月）'), lang)}</label><div class="money"><input id="months" inputmode="numeric" autocomplete="off" value="12" style="padding-left:14px"></div></div>
</div>
<fieldset class="services"><legend>{t(L('Service', '服务'), lang)}</legend>{radios}</fieldset>
<div class="results" aria-live="polite">
<div class="res best"><b>{t(L('Commission including VAT', '佣金（含 VAT）'), lang)}</b><span class="num" id="let-fee">£3,168</span>
<small><span id="let-fee-ex"></span> · <span id="let-min"></span></small></div>
</div>
</div>
<p class="calc-note">{t(L(f'An estimate from the fees published on the Knights website, not a quote. Letting set-up fees such as the tenancy agreement (£288) and referencing (£60 per tenant) are extra: <a href="{pre}landlords.html#fees">see every fee</a>',
                         f'根据 Knights 网站公布的收费估算，并非正式报价。出租另有手续费，例如租约 £288、租客背景审查每人 £60：<a href="{pre}landlords.html#fees">查看全部收费</a>'), lang)}</p>
</div>"""


INCLUDED = [
    L("EPC (Energy Performance Certificate)", "EPC 能源性能证书"),
    L("Full colour brochure with photographs and floorplans", "全彩宣传册，附照片及平面图"),
    L("Advertising on social media and Chinese language platforms", "社交媒体及中文平台推广"),
    L("Rightmove, Zoopla and PrimeLocation", "Rightmove、Zoopla 及 PrimeLocation"),
    L("32 other property portals", "另外 32 个房产网站", "另外 32 個物業網站"),
    L("Your own page on knightsproperties.co.uk", "knightsproperties.co.uk 专页"),
    L("Accompanied viewings", "专人陪同看房"),
    L("Feedback after every viewing", "每次看房后反馈"),
    L("Negotiating offers", "协商出价"),
    L("Progressing the sale from offer to completion", "由接受出价跟进至成交"),
]


def sheet(lang):
    ticks = "".join(f"<li>{t(i, lang)}</li>" for i in INCLUDED)
    return f"""<div class="sheet">
<div class="opt"><h3>{t(L('OPTION 1', '方案一'), lang)}</h3><p class="opt-price"><span class="num" style="font-family:inherit">£1,100</span> <small>+ VAT</small></p>
<p>{t(L('£550 + VAT when you instruct Knights and £550 + VAT on completion. £1,320 in all, including VAT, whatever the price of your home.',
        '委托时付 £550 + VAT，成交时再付 £550 + VAT。无论房价多少，合共 £1,320（含 VAT）。'), lang)}</p></div>
<div class="opt"><h3>{t(L('OPTION 2', '方案二'), lang)}</h3><p class="opt-price"><span class="num" style="font-family:inherit">1.5%</span> <small>{t(L('no sale, no fee', '不成交不收费'), lang)}</small></p>
<p>{t(L('Nothing to pay up front. The fee is due on completion, so if your home does not sell, you pay nothing.',
        '无需预付。费用在成交时支付；房子卖不出，就不用付钱。'), lang)}</p></div>
<div class="both"><h3>{t(L('Both options include', '两个方案都包括'), lang)}</h3><ul class="ticks">{ticks}</ul></div>
</div>"""


LET_CARDS = [
    (L("Letting service", "只找租客"), "12%", L("10% + VAT", "10% + VAT"), "£1,440",
     [L("Finding a tenant", "寻找租客"), L("Accompanied viewings", "陪同看房"), L("Advertising on the property portals", "在各大房产网站刊登", "在各大物業網站刊登"),
      L("Setting up the tenant's rent payments", "为租客安排交租方式"), L("HMRC deductions and NRL8 where relevant", "如适用，代扣 HMRC 税款及提供 NRL8"),
      L("Pursuing unpaid rent", "追讨欠租")]),
    (L("Fully managed", "全权管理"), "14.4%", L("12% + VAT", "12% + VAT"), "£1,728",
     [L("Everything in the letting service", "包括只找租客的全部服务"), L("Collecting and sending you the rent each month", "每月代收租金并转账给您"),
      L("Making sure you meet your legal obligations", "确保您符合法定责任"), L("Two property visits a year", "每年两次上门检查"),
      L("Routine repairs by approved contractors", "由认可承办商处理日常维修"), L("Holding keys and negotiating the deposit at the end", "保管钥匙，租约结束时协商押金")]),
    (L("Short let", "短租"), "24%", L("20% + VAT", "20% + VAT"), "£1,440",
     [L("For lets of a few months", "适合数个月的短期出租"), L("Finding a tenant and accompanied viewings", "寻找租客及陪同看房"),
      L("Collecting the rent and chasing arrears", "代收租金及追讨欠租"), L("Utility changes, repairs and keys", "处理水电煤更名、维修及钥匙"),
      L("Deposit negotiations at the end", "租约结束时协商押金")]),
]


def let_cards(lang):
    out = []
    for name, rate, sub, mn, items in LET_CARDS:
        li = "".join(f"<li>{t(i, lang)}</li>" for i in items)
        out.append(f"""<article class="card"><h3>{t(name, lang)}</h3><p class="rate num" style="font-family:var(--slab)">{rate}</p>
<p class="rate-sub">{t(L('of the rent, including VAT', '租金比例，含 VAT'), lang)} · {t(sub, lang)}</p><ul>{li}</ul>
<p class="min">{t(L('Minimum commission', '最低佣金'), lang)} <span class="num">{mn}</span> {t(L('including VAT', '含 VAT'), lang)}</p></article>""")
    return '<div class="cards3">' + "".join(out) + "</div>"


def map_block(lang, base, heading_level="h2"):
    routes = {}
    for key in ("nineelms", "vauxhall"):
        with open(os.path.join(HERE, f"route-{key}.json")) as f:
            r = json.load(f)["routes"][0]
        routes[key] = ([[round(c[0], 5), round(c[1], 5)] for c in r["geometry"]["coordinates"]], round(r["duration"] / 60))
    data = {
        "office": OFFICE,
        "officeLabel": "Knights Properties",
        "pin": PIN,
        "stations": [
            {"label": t(L("Nine Elms", "Nine Elms 站"), lang), "route": routes["nineelms"][0], "anchor": "top", "offset": [0, 6]},
            {"label": t(L("Vauxhall", "Vauxhall 站"), lang), "route": routes["vauxhall"][0], "anchor": "bottom", "offset": [0, -6]},
        ],
    }
    ne, vx = routes["nineelms"][1], routes["vauxhall"][1]
    return f"""<div class="find">
<div class="find-info">
<{heading_level}>{t(L('Thames City, Nine Elms', '伦敦 Nine Elms，Thames City'), lang)}</{heading_level}>
<address class="addr">Knights Properties<br>Thames City, 8 Carnation Way<br>London SW8 5FS</address>
<ul class="walks">
<li><span class="m">{ne} min</span><span>{t(L('walk from Nine Elms station (Northern line)', '由 Nine Elms 站（Northern 线）步行'), lang)}</span></li>
<li><span class="m">{vx} min</span><span>{t(L('walk from Vauxhall (Victoria line and National Rail)', '由 Vauxhall 站（Victoria 线及国铁）步行'), lang)}</span></li>
</ul>
<div class="contact-lines">
<a href="{TEL}" class="num">{PHONE}</a>
<a href="mailto:{EMAIL}">{EMAIL}</a>
<span>{t(L('WeChat', '微信'), lang)} <span class="num">{WECHAT}</span></span>
</div>
</div>
<div class="map-box" data-base="{base}">
<svg class="sketch" viewBox="0 0 600 420" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<rect width="600" height="420" fill="#1b191c"/>
<path d="M0 60 C140 40 260 70 380 30 S560 0 600 10 V0 H0Z" fill="#16232c"/>
<path d="M0 300 L600 250" stroke="#4a4349" stroke-width="10"/><path d="M380 0 L330 420" stroke="#353037" stroke-width="7"/>
<path d="M120 0 L210 420" stroke="#353037" stroke-width="6"/>
<path d="M300 210 L300 300 L305 330" stroke="#d89329" stroke-width="3" stroke-dasharray="4 6" fill="none"/>
<path d="M300 210 L360 150 L420 100" stroke="#d89329" stroke-width="3" stroke-dasharray="4 6" fill="none"/>
<circle cx="300" cy="210" r="18" fill="#141215" stroke="#d89329" stroke-width="2"/>
<text x="326" y="215" fill="#f3ede4" font-family="sans-serif" font-size="15">Knights Properties</text>
<text x="314" y="352" fill="#b9b0b5" font-family="sans-serif" font-size="13">Nine Elms</text>
<text x="428" y="96" fill="#b9b0b5" font-family="sans-serif" font-size="13">Vauxhall</text>
</svg>
</div>
<script type="application/json" id="map-data">{json.dumps(data, ensure_ascii=False)}</script>
</div>"""


def valuation_form(lang, fid="valuation"):
    return f"""<form class="form" id="{fid}-form" data-mailto="{EMAIL}" data-subject="{t(L('Valuation request', '估价预约'), lang)}" novalidate>
<fieldset class="seg"><legend>{t(L('What would you like valued?', '需要哪种估价？'), lang)}</legend>
<label><input type="radio" name="vtype" value="{t(L('Sales valuation', '出售估价'), lang)}" data-q="{t(L('Valuation', '估价'), lang)}" checked>{t(L('Selling', '出售'), lang)}</label>
<label><input type="radio" name="vtype" value="{t(L('Rental valuation', '出租估价'), lang)}" data-q="{t(L('Valuation', '估价'), lang)}">{t(L('Letting', '出租', '放租'), lang)}</label>
</fieldset>
<label for="{fid}-name">{t(L('Your name', '姓名'), lang)}<input id="{fid}-name" name="name" autocomplete="name" required data-q="{t(L('Name', '姓名'), lang)}"><span class="err" id="{fid}-name-err" aria-live="polite"></span></label>
<div class="two">
<label for="{fid}-phone">{t(L('Phone', '电话'), lang)}<input id="{fid}-phone" type="tel" autocomplete="tel" data-q="{t(L('Phone', '电话'), lang)}"><span class="err" id="{fid}-phone-err" aria-live="polite"></span></label>
<label for="{fid}-email">{t(L('Email', '电邮'), lang)}<input id="{fid}-email" type="email" autocomplete="email" data-q="{t(L('Email', '电邮'), lang)}"><span class="err" id="{fid}-email-err" aria-live="polite"></span></label>
</div>
<label for="{fid}-addr">{t(L('Property address or postcode', '物业地址或邮编'), lang)}<input id="{fid}-addr" autocomplete="street-address" required data-q="{t(L('Property', '物业'), lang)}"><span class="err" id="{fid}-addr-err" aria-live="polite"></span></label>
<label for="{fid}-msg">{t(L('Anything else (optional)', '其他补充（选填）'), lang)}<textarea id="{fid}-msg" data-q="{t(L('Message', '留言'), lang)}"></textarea></label>
<div class="form-actions"><button class="btn btn-ink" type="submit">{t(L('Write the email', '生成电邮'), lang)}</button>
<a class="btn btn-line" href="{TEL}">{t(L('Or call', '或致电'), lang)} <span class="num">{PHONE}</span></a></div>
<p class="form-note">{t(L(f'Nothing is stored on this website. The button opens your email app with your answers, addressed to {EMAIL}.',
                         f'本网站不会储存任何资料。按下按钮会打开您的电邮程序，内容已填好，收件人为 {EMAIL}。'), lang)}</p>
</form>"""


def enquiry_form(lang):
    opts = [L("General enquiry", "一般查询"), L("Buying", "买房", "買樓"), L("Selling", "卖房", "賣樓"),
            L("Renting", "租房", "租樓"), L("Letting", "出租", "放租"), L("Conveyancing quote", "律师转名报价", "律師轉名報價"),
            L("Franchise", "加盟")]
    o = "".join(f"<option>{t(x, lang)}</option>" for x in opts)
    return f"""<form class="form" data-mailto="{EMAIL}" data-subject="{t(L('Enquiry', '查询'), lang)}" novalidate>
<label for="enq-type">{t(L('About', '查询类别'), lang)}<select id="enq-type" data-q="{t(L('About', '类别'), lang)}">{o}</select></label>
<label for="enq-name">{t(L('Your name', '姓名'), lang)}<input id="enq-name" autocomplete="name" required data-q="{t(L('Name', '姓名'), lang)}"><span class="err" id="enq-name-err" aria-live="polite"></span></label>
<div class="two">
<label for="enq-phone">{t(L('Phone', '电话'), lang)}<input id="enq-phone" type="tel" autocomplete="tel" data-q="{t(L('Phone', '电话'), lang)}"><span class="err" id="enq-phone-err" aria-live="polite"></span></label>
<label for="enq-email">{t(L('Email', '电邮'), lang)}<input id="enq-email" type="email" autocomplete="email" data-q="{t(L('Email', '电邮'), lang)}"><span class="err" id="enq-email-err" aria-live="polite"></span></label>
</div>
<label for="enq-msg">{t(L('Your message', '留言'), lang)}<textarea id="enq-msg" required data-q="{t(L('Message', '留言'), lang)}"></textarea><span class="err" id="enq-msg-err" aria-live="polite"></span></label>
<div class="form-actions"><button class="btn btn-ink" type="submit">{t(L('Write the email', '生成电邮'), lang)}</button></div>
<p class="form-note">{t(L('Nothing is stored on this website. The button opens your email app with your message ready to send.',
                         '本网站不会储存任何资料。按下按钮会打开您的电邮程序，内容已填好。'), lang)}</p>
</form>"""


def wechat_box(lang):
    return f"""<div class="wechat"><div><p>{t(L('Add us on WeChat', '欢迎微信咨询'), lang)}</p><span class="id">{WECHAT}</span></div>
<button type="button" class="btn btn-gold" data-wechat="{WECHAT}">{ICON["chat"]}{t(L('Copy WeChat ID', '复制微信号'), lang)}</button></div>"""


def page_hero(lang, h1, lede):
    return f"""<section class="dark page-hero"><div class="wrap"><h1>{t(h1, lang)}</h1><p class="lede">{t(lede, lang)}</p></div>{roofline()}</section>"""


# ---------------------------------------------------------------- pages
def home(lang, base, pre):
    facts = [L("Lettings from 12% of the rent, including VAT", "出租服务佣金低至租金的 12%（含 VAT）"),
             L(f"Cantonese and Mandarin spoken · WeChat {WECHAT}", f"可用粤语及普通话沟通 · 微信 {WECHAT}"),
             L("Office at Thames City, Nine Elms, a short walk from Battersea Power Station", "办公室位于 Nine Elms 的 Thames City，步行可达巴特西发电站")]
    fl = "".join(f"<li>{ICON['tick']}<span>{t(f, lang)}</span></li>" for f in facts)
    why = [L("Overseas cash buyers for a quick sale", "海外现金买家，成交更快"),
           L("Advertised on all the major portals and on foreign language social media", "在各大房产网站及外语社交媒体刊登"),
           L("A personal service and a fee structure to suit you", "个人化服务，收费方案按需选择"),
           L("Quick, clear communication between buyers, sellers, tenants and landlords", "买家、卖家、租客与业主之间沟通快捷清楚"),
           L("A reply within 24 hours", "24 小时内回复")]
    wl = "".join(f"<li>{t(w, lang)}</li>" for w in why)
    return f"""<section class="dark hero"><div class="wrap hero-grid">
<div>
<h1>{t(L('Sell your home for a fixed <span class="nw"><span class="num">£1,100</span> + VAT</span>', '卖房，固定收费 <span class="nw"><span class="num">£1,100</span> + VAT</span>', '賣樓，固定收費 <span class="nw"><span class="num">£1,100</span> + VAT</span>'), lang)}</h1>
<p class="lede">{t(L('Or pay 1.5% only if it sells. Either way your home goes on Rightmove, Zoopla, PrimeLocation and 32 other portals, and you deal with the owner of the business from valuation to completion.',
                     '或选择 1.5%，不成交不收费。两种方案都会在 Rightmove、Zoopla、PrimeLocation 及另外 32 个网站刊登，由估价到成交，都由老板亲自跟进。',
                     '或選擇 1.5%，不成交不收費。兩種方案都會在 Rightmove、Zoopla、PrimeLocation 及另外 32 個網站刊登，由估價到成交，都由老闆親自跟進。'), lang)}</p>
<ul class="hero-facts">{fl}</ul>
<div class="hero-call"><a class="btn btn-gold" href="{pre}contact.html#valuation">{t(L('Book a free valuation', '预约免费估价'), lang)}</a><a class="btn btn-line" href="{TEL}">{ICON['phone']}<span class="num">{PHONE}</span></a></div>
</div>
{calc(lang, "sell", pre)}
</div>
<div class="wrap hero-after"><a class="btn btn-gold" href="{pre}contact.html#valuation">{t(L('Book a free valuation', '预约免费估价'), lang)}</a><a class="btn btn-line" href="{TEL}">{ICON['phone']}<span class="num">{PHONE}</span></a></div>
<div class="hero-foot">{roofline()}</div>
</section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{t(L('Two ways to pay, the same marketing', '两种收费方式，同样的推广'), lang)}</h2>
<p class="lede">{t(L('Choose the fee that suits your sale. The work Knights does for you is the same either way.', '按您的情况选择收费方式，Knights 为您做的工作完全一样。'), lang)}</p></div>
{sheet(lang)}
<p style="margin-top:22px"><a class="btn btn-ink" href="{pre}selling.html">{t(L('How Knights sells your home', '了解卖房流程', '了解賣樓流程'), lang)}</a></p>
</div></section>

<section class="dark sec lang-sec"><div class="wrap lang-grid">
<div>
<h2>{t(L('Talk to us in Cantonese or Mandarin', '用粤语或普通话跟我们谈', '用廣東話或普通話同我們傾'), lang)}</h2>
<p class="hello" lang="zh"><span>Welcome</span><span lang="zh-Hans">欢迎</span><span lang="zh-Hant">歡迎</span></p>
<p class="lede">{t(L('Knights is based in London and specialises in helping overseas clients invest in London and UK property, with a broker network in China, Hong Kong, Vietnam and Thailand. Overseas students come to us for a place to rent or buy while they study, and landlords who want to sell can reach overseas cash buyers who close quickly.',
                     'Knights 总部设于伦敦，专门协助海外客户投资伦敦及英国物业，在中国、香港、越南和泰国都有经纪网络。我们也帮助留学生在读书期间租房或买房；想卖房的业主，可以接触到成交快的海外现金买家。',
                     'Knights 總部設於倫敦，專門協助海外客戶投資倫敦及英國物業，在中國、香港、越南和泰國都有經紀網絡。我們亦協助留學生在讀書期間租樓或買樓；想賣樓的業主，可以接觸到成交快的海外現金買家。'), lang)}</p>
<ul class="markets">{''.join(f'<li>{t(m, lang)}</li>' for m in [L('China', '中国'), L('Hong Kong', '香港'), L('Vietnam', '越南'), L('Thailand', '泰国')])}</ul>
{wechat_box(lang)}
</div>
<figure class="lang-photo"><picture><source srcset="{base}assets/img/battersea-red.webp" type="image/webp"><img src="{base}assets/img/battersea-red.jpg" width="960" height="540" loading="lazy" alt="{t(L('Battersea Power Station lit up at night', '夜晚亮灯的巴特西发电站'), lang)}"></picture>
<figcaption>{t(L('Battersea Power Station, a few minutes from the office. Photo from the Knights website', '巴特西发电站，距离办公室数分钟。图片来自 Knights 网站'), lang)}</figcaption></figure>
</div></section>

<section class="sec paper2"><div class="wrap">
<div class="sec-head"><h2>{t(L('Letting your home, from 12% of the rent', '出租物业，佣金低至租金的 12%'), lang)}</h2>
<p class="lede">{t(L('Three levels of service. The percentages below include VAT.', '三种服务可选，以下比例已含 VAT。'), lang)}</p></div>
{let_cards(lang)}
<p style="margin-top:24px;display:flex;flex-wrap:wrap;gap:10px"><a class="btn btn-ink" href="{pre}landlords.html#calc">{t(L('Work out your letting fee', '计算您的出租佣金'), lang)}</a><a class="btn btn-line" href="{pre}landlords.html#fees">{t(L('See every landlord fee', '查看全部业主收费'), lang)}</a></p>
</div></section>

<section class="sec"><div class="wrap split">
<div><p class="owner">{t(L('“Run by an independent business owner. I always pick up the phone!”', '“由独立业主亲自经营，我一定会接电话！”'), lang)}</p>
<p class="owner-src">{t(L('From the Knights website. At Knights you deal with the owner of the business, who handles your sale or let from start to finish.', '摘自 Knights 网站。在 Knights，由老板本人由始至终处理您的买卖或出租。'), lang)}</p></div>
<div><h2 style="font-size:28px;margin-bottom:14px">{t(L('Why people use Knights', '为什么选择 Knights'), lang)}</h2><ul class="ticks" style="columns:1">{wl}</ul></div>
</div></section>

<section class="dark sec" id="find"><div class="wrap">{map_block(lang, base)}</div></section>

<section class="sec" id="valuation"><div class="wrap split">
<div><h2>{t(L('Book a free valuation', '预约免费估价'), lang)}</h2>
<p class="lede" style="margin-top:14px">{t(L('For a sale or a let. Tell Knights where the property is and how to reach you, and they will call you back.', '出售或出租都可以。留下物业位置和联系方式，Knights 会尽快回电。'), lang)}</p></div>
{valuation_form(lang)}
</div></section>
"""


def selling(lang, base, pre):
    steps = [
        (L("Internet advertising", "网上推广"), L("Your home is marketed on over 32 property websites, including Rightmove, Zoopla and PrimeLocation.", "您的物业会在超过 32 个房产网站刊登，包括 Rightmove、Zoopla 和 PrimeLocation。")),
        (L("Newspaper advertising", "报章广告"), L("Knights advertises weekly in the local newspaper, depending on the area.", "Knights 每周在当地报章刊登广告（视地区而定）。")),
        (L("Presentation", "展示"), L("A full colour brochure with floorplans, professional photography and a full description of your property.", "全彩宣传册，附平面图、专业摄影及详细物业介绍。")),
        (L("Straight to buyers", "直接联系买家"), L("Once your details are live, Knights emails and texts every prospective buyer and phones those ready to proceed, to set up viewings straight away.", "资料一上线，Knights 便会电邮及短信通知所有潜在买家，并致电已准备好的买家，立即安排看房。")),
        (L("QR codes", "二维码"), L("Every property Knights markets has its own QR codes, so buyers can see your home in detail.", "每个物业都有专属二维码，买家可以详细查看您的房子。")),
        (L("Accompanied viewings", "陪同看房"), L("All viewings are accompanied by experienced staff as standard, so you get accurate feedback after each one.", "所有看房都由有经验的职员陪同，每次看房后都能给您准确反馈。")),
        (L("Offers in writing", "书面出价"), L("Every offer comes to you in writing, and Knights checks the buyer's financial position.", "所有出价都以书面通知您，Knights 也会核实买家的财务状况。")),
        (L("After the sale is agreed", "成交跟进"), L("Knights progresses the sale through to completion, with regular updates to you and the buyer.", "接受出价后，Knights 会跟进至成交，定期向您和买家更新进度。")),
        (L("EPCs", "EPC 证书"), L("An Energy Performance Certificate is a legal requirement for selling. Knights can arrange it, and it is included in Option 1.", "出售房屋依法需要 EPC 能源性能证书。Knights 可代为安排，方案一已包括在内。")),
    ]
    cols = "".join(f"<div><h3>{t(a, lang)}</h3><p>{t(b, lang)}</p></div>" for a, b in steps)
    return page_hero(lang, L("Selling with Knights", "在 Knights 卖房", "在 Knights 賣樓"),
                     L("Everything a traditional high street agent does, for a fixed £1,100 + VAT or 1.5% on a no sale, no fee basis.",
                       "传统地产中介做的一切，Knights 都做，收费为固定 £1,100 + VAT，或 1.5% 不成交不收费。")) + f"""
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{t(L('Your two options', '两个收费方案'), lang)}</h2></div>
{sheet(lang)}
</div></section>
<section class="sec paper2"><div class="wrap">
<div class="sec-head"><h2>{t(L('How Knights markets your home', 'Knights 如何推广您的房子'), lang)}</h2></div>
<div class="cols">{cols}</div>
</div></section>
<section class="sec"><div class="wrap split">
<div><h2>{t(L('A conveyancing quote, free', '免费律师转名报价'), lang)}</h2>
<p class="lede" style="margin-top:14px">{t(L('Knights works with a panel of solicitors who keep you informed through the conveyancing and are seldom beaten on price. Ask for a free, no obligation quote for your sale, your purchase or both.',
                                             'Knights 与一组律师合作，他们会在转名过程中随时向您汇报进度，收费也很有竞争力。出售、购买或两者都可以索取免费报价，没有任何义务。'), lang)}</p>
<p style="margin-top:20px"><a class="btn btn-ink" href="{pre}contact.html#enquiry">{t(L('Ask for a quote', '索取报价'), lang)}</a></p></div>
<div><h2>{t(L('Homes Knights is selling', 'Knights 正在出售的房源'), lang)}</h2>
<p class="lede" style="margin-top:14px">{t(L('Current listings are on Zoopla.', '最新房源刊登在 Zoopla。'), lang)}</p>
<p style="margin-top:20px"><a class="btn btn-line" href="{ZOOPLA_SALE}" rel="noopener">{t(L('Homes for sale on Zoopla ↗', '在 Zoopla 查看出售房源 ↗'), lang)}</a></p></div>
</div></section>
<section class="sec paper2" id="valuation"><div class="wrap split">
<div><h2>{t(L('Book a free valuation', '预约免费估价'), lang)}</h2><p class="lede" style="margin-top:14px">{t(L('Or call Knights for a free marketing quote.', '或致电 Knights 索取免费推广方案。'), lang)}</p></div>
{valuation_form(lang)}
</div></section>
"""


FEES = [
    (L("Tenancy agreement fee", "租约费"), L("Drawing up the tenancy agreement and issuing the paperwork", "草拟租约及发出相关文件"), "£240 + VAT | £288"),
    (L("Reference fee", "背景审查费"), L("Processing the application and referencing, per tenant", "处理申请及背景审查，每位租客"), "£50 + VAT | £60"),
    (L("Permitted occupant check", "居住权核查"), L("Checking every occupant over 18 has the right to rent in the UK, per occupant", "核查每位 18 岁以上住客的英国租房权，每人"), "£25 + VAT | £30"),
    (L("Guarantor fee", "担保人费"), L("Processing and referencing, per guarantor if required", "处理申请及背景审查，每位担保人（如需要）"), "£40 + VAT | £48"),
    (L("Deposit registration", "押金登记"), L("Registering and protecting the deposit with the Deposit Protection Service", "在 Deposit Protection Service 登记及保障押金"), "£50 + VAT | £60"),
    (L("Inventory arrangement", "物品清单安排"), L("Plus the inventory company's charge, which depends on the size and contents of the property", "另加清单公司收费，视物业大小及物品而定"), "£50 + VAT | £60"),
    (L("Check out arrangement", "退租检查安排"), L("Organising the check out, preparing any schedule of dilapidations and liaising between you and the tenant. The inventory company's charge is extra", "安排退租检查，如有需要准备损耗清单，并在您与租客之间协调。清单公司收费另计"), "£60 + VAT | £72"),
    (L("Sale of the property to the tenant", "物业售予租客"), L("Of the sale price", "按售价计"), "2% + VAT | 2.4%"),
    (L("Letting service renewal", "只找租客服务续约"), L("Reviewing the rent, negotiating and agreeing the renewal", "检讨租金、协商及落实续约"), "£100 + VAT | £120"),
    (L("Fully managed renewal", "全权管理续约"), L("Reviewing the rent, negotiating the renewal and continuing full management", "检讨租金、协商续约及继续全权管理"), "£150 + VAT | £180"),
    (L("Additional property visits", "额外上门"), L("For specific requests such as monitoring the tenancy or maintenance, per visit", "如监察租约或维修等特别要求，每次"), "£100 + VAT | £120"),
    (L("Non-resident landlord returns to HMRC", "非居民业主 HMRC 申报"), L("Quarterly returns, queries and NRL6 where relevant, per year", "每季申报、处理查询，如适用提供 NRL6，每年"), "£450 + VAT | £540"),
    (L("Refurbishment arrangement (managed)", "翻新工程安排（全权管理）"), L("Of the net cost of works beyond day to day management, minimum £180 including VAT", "日常管理以外工程的净成本，最低 £180（含 VAT）"), "10% + VAT | 12%"),
    (L("Vacant property service", "空置物业服务"), L("A visit once a month or as agreed, keeping utility accounts as instructed, per visit", "每月或按约定上门一次，按指示管理水电煤账户，每次"), "£175 + VAT | £210"),
    (L("Court attendance", "出庭"), L("Per hour", "每小时"), "£250 + VAT | £300"),
    (L("Obtaining consents", "取得同意书"), L("Per document", "每份文件"), "£70 + VAT | £84"),
    (L("Arranging the EPC", "安排 EPC 证书"), L("Includes the cost of the EPC", "已包括 EPC 费用"), "£125 + VAT | £150"),
    (L("Deposit transfer", "押金转移"), L("Transferring a deposit to another party during the tenancy", "租约期间把押金转给另一方"), "£100 + VAT | £120"),
]
CONTRACTOR = [
    (L("Gas safety record and service, up to three appliances", "燃气安全证书及保养，最多三件电器"), "£100 + VAT | £120"),
    (L("Portable appliance test, up to 10 appliances", "便携电器测试，最多 10 件"), "£50 + VAT | £60"),
    (L("Gas safety record and appliance test together", "燃气安全证书及电器测试一并安排"), "£125 + VAT | £150"),
    (L("Installing smoke and CO alarms", "安装烟雾及一氧化碳警报器"), "£50 + VAT | £60"),
]


def fee_cell(f, lang):
    ex, inc = f.split(" | ")
    return f'{inc} <small>{t(L("including VAT", "含 VAT"), lang)} · {ex}</small>'


def landlords(lang, base, pre):
    rows = "".join(f'<tr><th scope="row">{t(a, lang)}<small>{t(b, lang)}</small></th><td class="f">{fee_cell(f, lang)}</td></tr>' for a, b, f in FEES)
    crow = "".join(f'<tr><th scope="row">{t(a, lang)}</th><td class="f">{fee_cell(f, lang)}</td></tr>' for a, f in CONTRACTOR)
    return page_hero(lang, L("Letting and managing your property", "物业出租及管理", "物業放租及管理"),
                     L("Three levels of service, each a percentage of the rent, and every other charge listed below so nothing comes as a surprise later.",
                       "三种服务等级，按租金比例收费；其他所有费用都列在下面，一目了然。")) + f"""
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{t(L('Choose a service', '选择服务'), lang)}</h2></div>
{let_cards(lang)}
<p class="note" style="margin-top:24px">{t(L('<strong>Renewals.</strong> Knights’ current website says the commission is due again on every tenancy renewal and also lists flat renewal fees (£120 and £180 including VAT). The two need to be reconciled by Knights before this page goes live.',
                                              '<strong>续约。</strong>Knights 现有网站一方面说每次续约都要再付佣金，另一方面又列出固定续约费（含 VAT 分别为 £120 及 £180），两者需由 Knights 统一后才能正式上线。'), lang)}</p>
</div></section>
<section class="dark sec" id="calc-sec"><div class="wrap split">
<div><h2>{t(L('Work out your letting fee', '计算出租佣金'), lang)}</h2>
<p class="lede" style="margin-top:14px">{t(L('Enter the monthly rent and the length of the let. The minimum commission is applied automatically.', '输入月租和租期，系统会自动套用最低佣金。'), lang)}</p></div>
{calc(lang, "let", pre)}
</div></section>
<section class="sec" id="fees"><div class="wrap">
<table class="fees"><caption>{t(L('Other fees, at every service level', '其他收费（所有服务等级适用）'), lang)}</caption>
<thead><tr><th scope="col">{t(L('Service', '项目'), lang)}</th><th scope="col">{t(L('Fee', '收费'), lang)}</th></tr></thead><tbody>{rows}</tbody></table>
<table class="fees" style="margin-top:44px"><caption>{t(L('Arranging contractors (letting service only)', '安排承办商（只限只找租客服务）'), lang)}</caption>
<thead><tr><th scope="col">{t(L('Service', '项目'), lang)}</th><th scope="col">{t(L('Arrangement fee, plus the contractor’s invoice', '安排费（另加承办商收费）'), lang)}</th></tr></thead><tbody>{crow}</tbody></table>
<p class="form-note" style="margin-top:14px">{t(L('Not payable under the fully managed service, though landlords still pay the contractor’s invoice.', '全权管理服务不收取以上安排费，但业主仍需支付承办商收费。'), lang)}</p>
</div></section>
<section class="sec paper2" id="valuation"><div class="wrap split">
<div><h2>{t(L('Free rental valuation', '免费租金估价'), lang)}</h2><p class="lede" style="margin-top:14px">{t(L('Find out what your property could let for.', '了解您的物业大概可以租多少。'), lang)}</p></div>
{valuation_form(lang)}
</div></section>
"""


def tenants(lang, base, pre):
    steps = [
        (L("View", "看房", "睇樓"), L("Seen a property you like? Call Knights and they will arrange a viewing.", "看中心仪的物业？致电 Knights 安排看房。")),
        (L("Agree terms", "商定条款"), L("If you like it, Knights agrees terms with you on the landlord’s behalf, subject to contract and references.", "如果满意，Knights 会代表业主与您商定条款，以合约及背景审查为准。")),
        (L("References and agreement", "审查及签约"), L("Once your references are approved, Knights sends you the tenancy agreement to sign.", "背景审查通过后，Knights 会把租约寄给您签署。")),
        (L("Keys", "交钥匙"), L("Sign and return it, send the rent and deposit, and Knights gives you the keys to your new home.", "签好交回，缴付租金和押金后，Knights 就会把新家的钥匙交给您。")),
    ]
    st = "".join(f"<li><h3>{t(a, lang)}</h3><p>{t(b, lang)}</p></li>" for a, b in steps)
    fees = [
        (L("Holding deposit", "订金"), L("One week’s rent. Reserves the property for 14 days while referencing and Right to Rent checks are done. Kept if you withdraw, fail referencing (including giving false or misleading information) or do not sign; refunded if you have a legitimate reason not to go ahead, such as a visa refusal, or by agreement with the landlord.",
                                                    "一周租金。在背景审查及租房权核查期间，为您保留物业 14 天。如您撤回申请、审查不通过（包括提供虚假或误导资料）或不签约，订金不予退还；如有正当理由（例如签证被拒）或与业主协议，订金会退还。")),
        (L("Deposit, rent under £50,000 a year", "押金（年租少于 £50,000）"), L("Five weeks’ rent, protected in a government-approved deposit scheme and returned according to your tenancy agreement.", "五周租金，存放于政府认可的押金保障计划，按租约条款退还。")),
        (L("Deposit, rent of £50,000 a year or more", "押金（年租 £50,000 或以上）"), L("Six weeks’ rent, protected and returned in the same way.", "六周租金，同样受保障及按条款退还。")),
        (L("Changing the agreement at your request", "应租客要求修改租约"), L("£50 including VAT per agreed change.", "每项同意的修改 £50（含 VAT）。")),
        (L("Change of sharer at your request", "更换合租人"), L("£50 including VAT per replacement tenant, or reasonable costs if higher.", "每位替换租客 £50（含 VAT），或合理实际费用（以较高者为准）。")),
        (L("Rent unpaid for 14 days or more", "欠租 14 天或以上"), L("Interest at 3% above the Bank of England base rate for each day it is outstanding.", "按英伦银行基本利率加 3% 计算，逐日计息。")),
        (L("Lost keys or security devices", "遗失钥匙或保安装置"), L("The actual cost of replacements, including a locksmith if locks need changing, plus £15 an hour including VAT for the time taken.", "按实际更换费用收取（如需换锁包括锁匠费用），另加每小时 £15（含 VAT）处理时间。")),
    ]
    fr = "".join(f'<tr><th scope="row">{t(a, lang)}</th><td>{t(b, lang)}</td></tr>' for a, b in fees)
    return page_hero(lang, L("Renting a home through Knights", "通过 Knights 租房", "透過 Knights 租樓"),
                     L("From the first viewing to the keys in four steps, with every fee you could be asked to pay written down here.",
                       "由看房到拿钥匙，只需四步；所有可能收取的费用都写在这里。", "由睇樓到拎鎖匙，只需四步；所有可能收取的費用都寫在這裡。")) + f"""
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{t(L('Four steps to your keys', '四步拿到钥匙', '四步拎到鎖匙'), lang)}</h2></div>
<ol class="steps">{st}</ol>
</div></section>
<section class="sec paper2" id="fees"><div class="wrap">
<p class="note" style="margin-bottom:28px">{t(L('<strong>New rules from 1 May 2026.</strong> Under the Renters’ Rights Act most private tenancies in England are now assured periodic tenancies, with no fixed end date. Knights’ current website still describes Assured Shorthold Tenancies and early termination of a fixed term; Knights will need to confirm the wording below.',
                                              '<strong>2026 年 5 月 1 日起新规。</strong>根据《租客权利法》（Renters’ Rights Act），英格兰大部分私人租约已改为没有固定结束日期的 assured periodic tenancy。Knights 现有网站仍以 Assured Shorthold Tenancy 及提前终止固定租期来描述，以下内容需由 Knights 确认。'), lang)}</p>
<table class="fees"><caption>{t(L('Fees and charges for tenants', '租客收费'), lang)}</caption>
<thead><tr><th scope="col">{t(L('Item', '项目'), lang)}</th><th scope="col">{t(L('What you pay', '收费'), lang)}</th></tr></thead><tbody>{fr}</tbody></table>
<p class="form-note" style="margin-top:14px">{t(L('Knights is a member of the Property Redress Scheme (PRS038529) and Client Money Protect (CMP011744).', 'Knights 是 Property Redress Scheme（PRS038529）及 Client Money Protect（CMP011744）会员。'), lang)}</p>
</div></section>
<section class="sec"><div class="wrap split">
<div><h2>{t(L('Looking for a place?', '正在找房子？', '正在搵樓？'), lang)}</h2>
<p class="lede" style="margin-top:14px">{t(L('See the homes Knights has to let on Zoopla, or tell them what you need and they will send you new properties as they come in.', '在 Zoopla 查看 Knights 的出租房源，或告诉我们您的要求，有新房源时会通知您。'), lang)}</p>
<p style="margin-top:20px;display:flex;flex-wrap:wrap;gap:10px"><a class="btn btn-ink" href="{ZOOPLA_LET}" rel="noopener">{t(L('Homes to rent on Zoopla ↗', '在 Zoopla 查看出租房源 ↗'), lang)}</a></p>
{wechat_box(lang)}</div>
{register_form(lang)}
</div></section>
"""


def register_form(lang):
    return f"""<form class="form" data-mailto="{EMAIL}" data-subject="{t(L('Register my interest', '登记租房需要'), lang)}" novalidate>
<label for="reg-name">{t(L('Your name', '姓名'), lang)}<input id="reg-name" autocomplete="name" required data-q="{t(L('Name', '姓名'), lang)}"><span class="err" id="reg-name-err" aria-live="polite"></span></label>
<div class="two">
<label for="reg-phone">{t(L('Phone', '电话'), lang)}<input id="reg-phone" type="tel" autocomplete="tel" data-q="{t(L('Phone', '电话'), lang)}"><span class="err" id="reg-phone-err" aria-live="polite"></span></label>
<label for="reg-email">{t(L('Email', '电邮'), lang)}<input id="reg-email" type="email" autocomplete="email" data-q="{t(L('Email', '电邮'), lang)}"><span class="err" id="reg-email-err" aria-live="polite"></span></label>
</div>
<div class="two">
<label for="reg-area">{t(L('Area', '地区'), lang)}<input id="reg-area" placeholder="Nine Elms, Vauxhall…" data-q="{t(L('Area', '地区'), lang)}"></label>
<label for="reg-budget">{t(L('Budget per month', '每月预算'), lang)}<input id="reg-budget" inputmode="numeric" placeholder="£" data-q="{t(L('Budget', '预算'), lang)}"></label>
</div>
<div class="two">
<label for="reg-beds">{t(L('Bedrooms', '睡房数目'), lang)}<select id="reg-beds" data-q="{t(L('Bedrooms', '睡房'), lang)}"><option value="">—</option><option>Studio</option><option>1</option><option>2</option><option>3</option><option>4+</option></select></label>
<label for="reg-when">{t(L('Moving date', '入住日期'), lang)}<input id="reg-when" type="date" data-q="{t(L('Moving date', '入住日期'), lang)}"></label>
</div>
<div class="form-actions"><button class="btn btn-ink" type="submit">{t(L('Write the email', '生成电邮'), lang)}</button></div>
<p class="form-note">{t(L('Nothing is stored on this website. The button opens your email app with your answers.', '本网站不会储存任何资料。按下按钮会打开您的电邮程序，内容已填好。'), lang)}</p>
</form>"""


def about(lang, base, pre):
    franchise = [L("Cash flow from month one", "第一个月起就有现金流"), L("Low overheads", "营运成本低"),
                 L("A comprehensive training programme", "完整培训计划"), L("A business that works around your lifestyle", "配合您生活方式的生意"),
                 L("A territory of roughly 70,000 households", "约 70,000 户的专属地区"), L("Home or serviced office based", "可在家或服务式办公室经营"),
                 L("Back up and support", "后台支援"), L("Excellent earnings potential", "可观的收入潜力")]
    fl = "".join(f"<li>{t(f, lang)}</li>" for f in franchise)
    return page_hero(lang, L("An independent agent, run by its owner", "由老板亲自经营的独立地产代理", "由老闆親自經營的獨立地產代理"),
                     L("Knights Lettings & Property Sales is based in London, at Thames City in Nine Elms, and works with buyers, sellers, landlords and tenants in the UK and abroad.",
                       "Knights Lettings & Property Sales 位于伦敦 Nine Elms 的 Thames City，服务英国及海外的买家、卖家、业主和租客。")) + f"""
<section class="sec"><div class="wrap split">
<div><h2>{t(L('What Knights does', 'Knights 做什么'), lang)}</h2>
<div class="lede" style="margin-top:14px"><p>{t(L('Knights specialises in supporting overseas clients who want to invest in London and the UK, with a broker network in China, Hong Kong, Vietnam and Thailand. It also helps many overseas students find somewhere to live, or to buy, while they study in the UK.',
                                                   'Knights 专门支援希望投资伦敦及英国物业的海外客户，在中国、香港、越南和泰国设有经纪网络；也帮助很多留学生在英国读书期间找地方住或买房。'), lang)}</p>
<p>{t(L('Knights does everything a traditional high street agent does, and you deal with the owner of the business, who is your point of contact from start to finish. Every tenant or buyer goes through stringent credit and financial checks.',
        'Knights 提供传统地产中介的所有服务，而且由老板本人由始至终作您的联络人。每位租客或买家都要经过严格的信贷及财务审查。'), lang)}</p></div></div>
<div><h2>{t(L('Memberships', '会员资格'), lang)}</h2>
<table class="fees" style="margin-top:14px"><tbody>
<tr><th scope="row">Property Redress Scheme<small>{t(L('Independent redress for consumers', '为消费者提供独立申诉渠道'), lang)}</small></th><td class="f">PRS038529</td></tr>
<tr><th scope="row">Client Money Protect<small>{t(L('Protects rent and deposits Knights holds for clients', '保障 Knights 代客户持有的租金及押金'), lang)}</small></th><td class="f">CMP011744</td></tr>
</tbody></table></div>
</div></section>
<section class="dark sec"><div class="wrap split">
<div><h2>{t(L('Talk to us in Cantonese or Mandarin', '用粤语或普通话跟我们谈', '用廣東話或普通話同我們傾'), lang)}</h2>
<p class="lede" style="margin-top:14px">{t(L('Please get in touch for a friendly introductory chat, by phone or on WeChat.', '欢迎致电或微信联系，先轻松聊一聊。', '歡迎致電或微信聯絡，先輕鬆傾一傾。'), lang)}</p>
{wechat_box(lang)}</div>
<figure class="lang-photo"><picture><source srcset="{base}assets/img/battersea-amber.webp" type="image/webp"><img src="{base}assets/img/battersea-amber.jpg" width="960" height="540" loading="lazy" alt="{t(L('Battersea Power Station at night', '夜色中的巴特西发电站'), lang)}"></picture>
<figcaption>{t(L('Photo from the Knights website', '图片来自 Knights 网站'), lang)}</figcaption></figure>
</div></section>
<section class="sec paper2" id="franchise"><div class="wrap split">
<div><h2>{t(L('Run your own Knights agency', '经营您自己的 Knights 代理', '經營您自己的 Knights 代理'), lang)}</h2>
<div class="lede" style="margin-top:14px"><p>{t(L('“The perfect business to work around your lifestyle.” Knights is looking for entrepreneurs to run their own agency on the Knights model: different levels of service that save vendors and landlords money while giving them the same marketing exposure as any high street agent.',
                                                   '“配合您生活方式的理想生意。”Knights 正在寻找创业者，以 Knights 模式经营自己的代理：提供不同等级的服务，为卖家和业主节省费用，同时享有与传统地产中介一样的推广。'), lang)}</p>
<p>{t(L('Franchisees get an exclusive territory, an operating manual, training and support from a franchise manager at the central office. Territories are allocated first come, first served.',
        '加盟者可获专属地区、营运手册、培训，以及总部加盟经理的支援。地区按先到先得分配。'), lang)}</p></div>
<p style="margin-top:20px"><a class="btn btn-ink" href="{pre}contact.html#enquiry">{t(L('Ask about a territory', '查询加盟地区'), lang)}</a></p></div>
<div><ul class="ticks" style="columns:1">{fl}</ul></div>
</div></section>
"""


def contact(lang, base, pre):
    return page_hero(lang, L("Contact Knights", "联系 Knights", "聯絡 Knights"),
                     L("Phone, email or WeChat, in English, Cantonese or Mandarin. Knights aims to reply within 24 hours.",
                       "电话、电邮或微信都可以，英语、粤语、普通话皆可。Knights 会在 24 小时内回复。")) + f"""
<section class="dark sec" style="padding-top:20px"><div class="wrap">{map_block(lang, base)}</div></section>
<section class="sec" id="valuation"><div class="wrap split">
<div><h2>{t(L('Book a free valuation', '预约免费估价'), lang)}</h2><p class="lede" style="margin-top:14px">{t(L('For a sale or a let.', '出售或出租都可以。'), lang)}</p></div>
{valuation_form(lang)}
</div></section>
<section class="sec paper2" id="enquiry"><div class="wrap split">
<div><h2>{t(L('Send a message', '留言'), lang)}</h2><p class="lede" style="margin-top:14px">{t(L('Buying, renting, a conveyancing quote, a franchise, or anything else.', '买房、租房、律师转名报价、加盟或任何查询。', '買樓、租樓、律師轉名報價、加盟或任何查詢。'), lang)}</p>
{wechat_box(lang)}</div>
{enquiry_form(lang)}
</div></section>
"""


PAGES = {
    "index": (home, L("Knights Properties | Sell for £1,100 + VAT | Estate and letting agent, Nine Elms, London",
                      "Knights Properties｜卖房固定收费 £1,100 + VAT｜伦敦 Nine Elms 地产及出租代理"),
              L("Sell your home for a fixed £1,100 + VAT or 1.5% no sale no fee. Lettings from 12% of the rent. Cantonese and Mandarin spoken. Thames City, Nine Elms, SW8.",
                "卖房固定收费 £1,100 + VAT，或 1.5% 不成交不收费；出租佣金低至 12%。可用粤语及普通话沟通。")),
    "selling": (selling, L("Selling your home | Knights Properties", "卖房｜Knights Properties", "賣樓｜Knights Properties"),
                L("Two ways to pay, the same marketing: Rightmove, Zoopla, PrimeLocation and 32 other portals.", "两种收费方式，同样的推广。")),
    "landlords": (landlords, L("Landlords: letting and management fees | Knights Properties", "业主：出租及管理收费｜Knights Properties"),
                  L("Letting service 12%, fully managed 14.4%, short let 24% of the rent including VAT, and every other fee.", "出租服务 12%、全权管理 14.4%、短租 24%（含 VAT）及全部收费。")),
    "tenants": (tenants, L("Tenants: renting and fees | Knights Properties", "租客：租房流程及收费｜Knights Properties", "租客：租樓流程及收費｜Knights Properties"),
                L("Four steps from viewing to keys, and every fee for tenants.", "由看房到拿钥匙四步，以及全部租客收费。", "由睇樓到拎鎖匙四步，以及全部租客收費。")),
    "about": (about, L("About Knights Properties", "关于 Knights Properties"),
              L("An independent London agent run by its owner, with a broker network in China, Hong Kong, Vietnam and Thailand.", "由老板亲自经营的伦敦独立地产代理。")),
    "contact": (contact, L("Contact Knights Properties | Thames City, Nine Elms, SW8", "联系 Knights Properties｜伦敦 SW8", "聯絡 Knights Properties｜倫敦 SW8"),
                L("Thames City, 8 Carnation Way, London SW8 5FS. 03333 444 994. WeChat Jimmy_KP.", "Thames City, 8 Carnation Way, London SW8 5FS。微信 Jimmy_KP。")),
}


def not_found():
    lang, base, pre = "en", "/knightsproperties/", "/knightsproperties/"
    body = f"""<section class="dark nf"><div class="wrap">{mark()}
<h1>This page has moved out</h1>
<p>It may have been let. Try the home page, or call Knights on <a href="{TEL}" class="num">{PHONE}</a>.</p>
<p lang="zh-Hans">此页面已不存在，请返回首页。</p>
<a class="btn btn-gold" href="{pre}">Back to the home page</a></div></section>"""
    return (head(lang, "index", "Page not found | Knights Properties", "Page not found", base)
            + header(lang, "index", base, pre) + body + footer(lang, "404", base, pre))


def build():
    count = 0
    for lang, prefix, _, _ in LANGS:
        base = "../" if prefix else ""
        for page, (fn, title, desc) in PAGES.items():
            _mask_n[0] = 0
            html = (head(lang, page, t(title, lang), t(desc, lang), base) + header(lang, page, base, "")
                    + fn(lang, base, "") + footer(lang, page, base, ""))
            html = html.replace('href="./"', 'href="./"')
            out = os.path.join(ROOT, prefix, f"{page}.html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                f.write(html)
            count += 1
    _mask_n[0] = 0
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(not_found())
    print(f"built {count} pages + 404")


if __name__ == "__main__":
    build()
