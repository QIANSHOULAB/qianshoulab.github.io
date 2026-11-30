# -*- coding: utf-8 -*-
"""杂货铺小样的三张手机屏（390×844）：A 贩卖机、B 小票、C 白昼货架。
每张只用行内样式 + 行内 SVG，所以同一段既能本地出图，也能放进设计画布。
字：本地是 Noto Sans / Serif / Mono CJK SC，线上是 Noto Sans SC、Noto Serif SC。"""

SANS = "'Noto Sans SC','Noto Sans CJK SC','PingFang SC',sans-serif"
LAT = "'Inter','Noto Sans SC','Noto Sans CJK SC',sans-serif"
MONO = "'Noto Sans Mono CJK SC','Noto Sans Mono','Noto Sans SC',monospace"

QIANSHOU = "https://qianshoulab.github.io/qianshou/"
HOME = "https://zeroflesh.github.io/"
BASE = "https://qianshoulab.github.io"

ITEMS = [
    dict(code="A1", no="01", glyph="榨", name="工时榨汁机", sub="水分榨干，只剩真工时", href=f"{BASE}/gongshi/"),
    dict(code="A2", no="02", glyph="镜", name="英寸照妖镜", sub="只认毫米弃碑文", href=f"{BASE}/gongshi/inch/"),
    dict(code="B1", no="03", glyph="角", name="角度算距离", sub="换成毫米，当场露馅", href=f"{BASE}/gongshi/tp/"),
    dict(code="B2", no="04", glyph="一", name="one", sub="随手成画", href=f"{BASE}/qianye/"),
    dict(code="C1", no="05", glyph="算", name="二房东算账", sub="电费掰到分，狮子吼都省了", href=f"{BASE}/baozuseng/"),
    dict(code="C2", no="06", glyph="铁", name="铁屑江湖", sub="刀光剑影，铁屑横飞", href=f"{BASE}/tiexie/"),
]

# ------------------------------------------------------------------ A 贩卖机
RED, RED_D, RED_DD = "#D8402A", "#B5301E", "#8C2414"
CREAM, CREAM2, INK = "#F4EDDC", "#E4DAC2", "#1C1A17"
STEEL, STEEL_D = "#C7CCD1", "#7E858B"
AMBER = "#FFC53D"


def _t(x, y, s, size, weight=900, fill=INK, anchor="middle", family=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>')


def pack(glyph, w=96, h=104):
    """六样货的包装：奶白底、墨线、一点红。viewBox 0 0 96 104，底边在 y=102。"""
    o = f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"'
    if glyph == "榨":      # 屋顶盒（果汁盒）
        body = (f'<path d="M22 34 L48 14 L74 34 L74 102 L22 102 Z" fill="{CREAM}" {o}/>'
                f'<path d="M22 34 L74 34" {o} fill="none"/>'
                f'<path d="M40 20.5 L40 8 L56 8 L56 20.5" fill="{CREAM}" {o}/>'
                f'<rect x="22" y="80" width="52" height="12" fill="{RED}"/>'
                f'<path d="M22 34 L74 34 L74 102 L22 102 Z" fill="none" {o}/>'
                + _t(48, 70, "榨", 30)
                + _t(48, 89.5, "100% 真工时", 7.2, 700, CREAM, extra='letter-spacing=".5"'))
    elif glyph == "镜":    # 圆铁盒
        body = (f'<circle cx="48" cy="60" r="41" fill="{CREAM}" {o}/>'
                f'<circle cx="48" cy="60" r="34" fill="none" stroke="{INK}" stroke-width="1"/>'
                f'<path d="M22 44 A30 30 0 0 1 44 31" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>'
                + _t(48, 70, "镜", 30)
                + _t(48, 86, "25.4", 7.5, 700, RED, family=LAT, extra='letter-spacing=".6"'))
    elif glyph == "角":    # 三角盒
        body = (f'<path d="M48 12 L90 102 L6 102 Z" fill="{CREAM}" {o}/>'
                f'<path d="M39.5 30 A20 20 0 0 0 56.5 30" fill="none" stroke="{RED}" stroke-width="2.4" stroke-linecap="round"/>'
                + _t(48, 46, "0.4°", 8, 800, RED, family=LAT)
                + _t(48, 88, "角", 30))
    elif glyph == "一":    # 画框
        body = (f'<rect x="12" y="26" width="72" height="76" rx="2" fill="{INK}"/>'
                f'<rect x="19" y="33" width="58" height="62" fill="{CREAM}"/>'
                f'<rect x="33" y="58" width="30" height="6.5" rx="1" fill="{RED}"/>'
                + _t(48, 86, "one", 9, 700, INK, family=LAT, extra='letter-spacing="1.2"'))
    elif glyph == "算":    # 易拉罐
        body = (f'<path d="M24 22 L24 96 A24 6.5 0 0 0 72 96 L72 22 Z" fill="{CREAM}" {o}/>'
                f'<path d="M24 78 A24 6.5 0 0 0 72 78 L72 90 A24 6.5 0 0 1 24 90 Z" fill="{RED}"/>'
                f'<path d="M24 22 L24 96 A24 6.5 0 0 0 72 96 L72 22" fill="none" {o}/>'
                f'<ellipse cx="48" cy="22" rx="24" ry="6.5" fill="{STEEL}" {o}/>'
                f'<ellipse cx="52" cy="22" rx="6" ry="2" fill="none" stroke="{INK}" stroke-width="1.4"/>'
                + _t(48, 68, "算", 28))
    else:                  # 铁：线装小册
        body = (f'<rect x="20" y="16" width="60" height="86" fill="{CREAM2}" {o}/>'
                f'<rect x="16" y="20" width="60" height="82" fill="{CREAM}" {o}/>'
                f'<rect x="16" y="20" width="9" height="82" fill="{INK}"/>'
                + "".join(f'<path d="M16 {y} L25 {y}" stroke="{CREAM}" stroke-width="1.4"/>' for y in (36, 52, 68, 84))
                + f'<rect x="32" y="28" width="22" height="50" fill="none" stroke="{INK}" stroke-width="1.4"/>'
                + _t(43, 50, "铁", 15) + _t(43, 69, "屑", 15)
                + f'<rect x="59" y="80" width="12" height="12" fill="{RED}"/>'
                + _t(65, 89.4, "秘", 8.4, 700, CREAM))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 104" width="{w}" height="{h}" '
            f'aria-hidden="true" style="display: block">{body}</svg>')


def coil(front):
    """弹簧出货道：一圈压一圈，后半圈浅、前半圈深，货夹在中间。"""
    xs = list(range(12, 130, 13))
    half = "0 0 0" if front else "0 0 1"
    col, sw = (STEEL_D, 2.4) if front else ("#B9C1C6", 2)
    arcs = "".join(f'<path d="M{x - 7} 19 A7 15 {half} {x + 7} 19" />' for x in xs)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 138 38" width="138" height="38" aria-hidden="true" '
            f'style="display: block"><g fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round">{arcs}</g></svg>')


def cell(it, hot=False):
    tag_bg, tag_fg = (INK, CREAM) if not hot else (RED, CREAM)
    return f'''<a href="{it['href']}" aria-label="{it['name']}：{it['sub']}" style="position: relative; display: block; width: 169px; height: 146px; text-decoration: none; color: {INK}">
<div style="position: absolute; left: 15px; top: 80px">{coil(False)}</div>
<div style="position: absolute; left: 36px; top: 7px">{pack(it['glyph'])}</div>
<div style="position: absolute; left: 15px; top: 80px">{coil(True)}</div>
<div style="position: absolute; left: 0; top: 112px; width: 169px; height: 4px; background: #9AA2A7"></div>
<div style="position: absolute; left: 0; top: 116px; width: 169px; height: 30px; box-sizing: border-box; padding: 0 9px; background: {CREAM}; display: flex; align-items: center; gap: 6px">
<span style="font: 700 10px/16px {LAT}; letter-spacing: .04em; color: {tag_fg}; background: {tag_bg}; border-radius: 3px; padding: 0 5px">{it['code']}</span>
<span style="font: 700 12.5px/16px {SANS}; white-space: nowrap">{it['name']}</span>
<span style="margin-left: auto; font: 700 11.5px/16px {LAT}; color: {RED}; font-variant-numeric: tabular-nums">¥0.00</span>
</div>
</a>'''


def A():
    rows = ""
    for r in range(3):
        a, b = ITEMS[r * 2], ITEMS[r * 2 + 1]
        rows += (f'<div style="display: flex; position: relative">{cell(a, hot=(r == 0))}'
                 f'<div style="width: 0; height: 146px; border-left: 1px solid rgba(28,26,23,.14)"></div>{cell(b)}</div>')
    return f'''<div style="position: relative; width: 390px; height: 844px; overflow: hidden; background: {RED}; color: {INK}; font-family: {SANS}">
<div style="position: absolute; left: 0; top: 0; width: 10px; height: 844px; background: linear-gradient(90deg, rgba(0,0,0,.2), rgba(0,0,0,0))"></div>
<div style="position: absolute; right: 0; top: 0; width: 10px; height: 844px; background: linear-gradient(270deg, rgba(0,0,0,.2), rgba(0,0,0,0))"></div>

<nav style="position: absolute; left: 22px; right: 22px; top: 13px; display: flex; justify-content: space-between; font: 600 12px/20px {LAT}; letter-spacing: .04em">
<a href="{HOME}" style="color: {CREAM}; text-decoration: none">← 零肉身造物</a>
<span style="color: rgba(244,237,220,.72)"><a href="#" style="color: rgba(244,237,220,.72); text-decoration: none">EN</a> · <span style="color: {CREAM}">中文</span></span>
</nav>

<header style="position: absolute; left: 20px; top: 44px; width: 350px; height: 86px; box-sizing: border-box; padding: 0 14px 0 18px; background: {CREAM}; border-radius: 10px; box-shadow: inset 0 0 0 2px {INK}, 0 3px 0 {RED_DD}; display: flex; align-items: center; justify-content: space-between">
<div>
<h1 style="margin: 0; font: 900 32px/36px {SANS}; letter-spacing: .05em">赛博杂货铺</h1>
<p style="margin: 6px 0 0; font: 700 9.5px/12px {LAT}; letter-spacing: .34em; color: {RED}">CYBER BODEGA · 24/7</p>
</div>
<div style="width: 58px; height: 58px; border-radius: 50%; background: {RED}; color: {CREAM}; display: flex; flex-direction: column; align-items: center; justify-content: center; transform: rotate(-8deg); box-shadow: 0 0 0 2px {INK}">
<span style="font: 700 10px/12px {SANS}; letter-spacing: .12em">全场</span>
<span style="font: 900 21px/22px {LAT}">¥0</span>
</div>
</header>

<section aria-label="货架" style="position: absolute; left: 20px; top: 142px; width: 350px; height: 450px; box-sizing: border-box; padding: 6px; background: #201C19; border-radius: 14px; box-shadow: 0 3px 0 {RED_DD}">
<div style="position: relative; width: 338px; height: 438px; overflow: hidden; border-radius: 9px; background: linear-gradient(180deg, #FBFCFB 0px, #E9EDEB 46px, #DDE3E1 438px)">
{rows}
<div style="position: absolute; left: 196px; top: -30px; width: 58px; height: 520px; background: rgba(255,255,255,.2); transform: skewX(-13deg); pointer-events: none"></div>
<div style="position: absolute; left: 268px; top: -30px; width: 16px; height: 520px; background: rgba(255,255,255,.2); transform: skewX(-13deg); pointer-events: none"></div>
</div>
</section>

<div role="status" style="position: absolute; left: 20px; top: 606px; width: 216px; height: 66px; box-sizing: border-box; padding: 10px 13px; background: #17211A; border-radius: 8px; box-shadow: inset 0 0 0 2px #0C120E, 0 2px 0 {RED_DD}; color: {AMBER}">
<div style="display: flex; justify-content: space-between; font: 700 15px/22px {MONO}"><span>A1 工时榨汁机</span><span>¥0.00</span></div>
<div style="font: 400 12px/20px {MONO}; opacity: .86">出货中 ▮▮▮▯ 不找零</div>
</div>
<p style="position: absolute; left: 20px; top: 682px; width: 216px; height: 34px; margin: 0; box-sizing: border-box; background: {CREAM}; border-radius: 6px; box-shadow: inset 0 0 0 1.5px {INK}; font: 700 12px/34px {SANS}; text-align: center">点哪个，掉哪个，不用投币</p>

<div aria-hidden="true" style="position: absolute; left: 248px; top: 606px; width: 122px; height: 110px; border-radius: 8px; background: linear-gradient(180deg, #DADEE1, #B7BDC2); box-shadow: inset 0 0 0 2px #7C8389, 0 2px 0 {RED_DD}">
<div style="position: absolute; left: 18px; top: 14px; width: 30px; height: 44px; border-radius: 6px; background: #8E959B; box-shadow: inset 0 0 0 1.5px #6B7278"></div>
<div style="position: absolute; left: 30px; top: 20px; width: 6px; height: 32px; border-radius: 3px; background: #1B1A19"></div>
<div style="position: absolute; left: 34px; top: 22px; width: 76px; height: 24px; background: {CREAM}; box-shadow: inset 0 0 0 2px {RED}; transform: rotate(-9deg); font: 900 13px/24px {SANS}; letter-spacing: .12em; color: {RED}; text-align: center">已焊死</div>
<div style="position: absolute; left: 18px; top: 72px; width: 86px; height: 10px; border-radius: 5px; background: #1B1A19; box-shadow: 0 1px 0 rgba(255,255,255,.6)"></div>
<div style="position: absolute; left: 0; top: 87px; width: 122px; font: 700 10px/14px {SANS}; letter-spacing: .08em; color: #4A4F54; text-align: center">纸币也不收</div>
</div>

<div style="position: absolute; left: 20px; top: 728px; width: 350px; height: 88px; overflow: hidden; border-radius: 10px; background: #1F1B18; box-shadow: inset 0 8px 16px rgba(0,0,0,.65), 0 3px 0 {RED_DD}">
<div style="position: absolute; left: 196px; top: 2px; transform: rotate(74deg); transform-origin: 48px 52px">{pack('榨', 88, 95)}</div>
<div style="position: absolute; left: 0; top: 0; width: 350px; height: 24px; background: linear-gradient(180deg, #4A4541, #2B2623); font: 700 10.5px/24px {LAT}; letter-spacing: .3em; color: {CREAM}; text-align: center">取货口 · PUSH</div>
</div>

<a href="{QIANSHOU}" style="position: absolute; left: 0; top: 824px; width: 390px; height: 20px; background: {RED_DD}; font: 600 11px/20px {SANS}; letter-spacing: .06em; color: {CREAM}; text-align: center; text-decoration: none">找办公室那群和尚？上山，千手院 →</a>
</div>'''


# ------------------------------------------------------------------ B 小票
PAPER, PINK = "#FEFEFB", "#D8402A"


def rule():
    return '<div style="margin: 8px 0; border-top: 1.5px dashed #2A2A2A"></div>'


def line(left, right, bold=False, size=13):
    w = 700 if bold else 400
    return (f'<div style="display: flex; justify-content: space-between; font: {w} {size}px/20px {MONO}">'
            f'<span>{left}</span><span>{right}</span></div>')


def barcode():
    import random
    rnd = random.Random(20261130)
    x, bars = 0, ""
    while x < 214:
        w = rnd.choice([1, 1, 2, 2, 3])
        bars += f'<rect x="{x}" y="0" width="{w}" height="38" fill="#1F1F1F"/>'
        x += w + rnd.choice([1, 1, 2, 3])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 216 38" width="216" height="38" role="img" '
            f'aria-label="条形码" style="display: block; margin: 0 auto">{bars}</svg>')


def stamp():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="96" height="96" aria-hidden="true" style="display: block">
<defs><path id="arcT" d="M16 50 A34 34 0 0 1 84 50"/><path id="arcB" d="M12 50 A38 38 0 0 0 88 50"/></defs>
<g fill="none" stroke="{PINK}"><circle cx="50" cy="50" r="46" stroke-width="3"/><circle cx="50" cy="50" r="41" stroke-width="1"/><circle cx="50" cy="50" r="25" stroke-width="1"/></g>
<text font-family="{LAT}" font-size="8.4" font-weight="800" fill="{PINK}" letter-spacing="2.2"><textPath href="#arcT" startOffset="50%" text-anchor="middle">CYBER BODEGA</textPath></text>
<text font-family="{LAT}" font-size="8.4" font-weight="800" fill="{PINK}" letter-spacing="2.4"><textPath href="#arcB" startOffset="50%" text-anchor="middle">★ ¥0.00 ★</textPath></text>
<text x="50" y="56" font-family="{SANS}" font-size="15" font-weight="900" fill="{PINK}" text-anchor="middle" letter-spacing="1">已付清</text>
</svg>'''


def B():
    rows = ""
    for i, it in enumerate(ITEMS):
        hot = "background: #FFF07A; box-shadow: 0 0 0 3px #FFF07A; " if i == 1 else ""
        rows += f'''<a href="{it['href']}" style="display: block; margin: 0 0 7px; text-decoration: none; color: #1F1F1F; {hot}">
<span style="display: flex; align-items: baseline; font: 700 14px/20px {MONO}"><span>{it['no']} {it['name']}</span><span style="flex: 1; margin: 0 6px; border-bottom: 1.5px dotted #8a8a86; transform: translateY(-4px)"></span><span>0.00</span></span>
<span style="display: block; padding-left: 21px; font: 400 12px/17px {MONO}; color: #5c5c58">{it['sub']}</span>
</a>'''
    zig = "".join(f"L{x + 5} 8 L{x + 10} 0 " for x in range(0, 320, 10))
    return f'''<div style="position: relative; width: 390px; height: 844px; overflow: hidden; background: #E7E3DB; color: #1F1F1F; font-family: {MONO}">
<nav style="position: absolute; left: 26px; right: 26px; top: 13px; display: flex; justify-content: space-between; font: 600 12px/20px {LAT}; letter-spacing: .04em">
<a href="{HOME}" style="color: #4a4741; text-decoration: none">← 零肉身造物</a>
<span style="color: #7a766e"><a href="#" style="color: #7a766e; text-decoration: none">EN</a> · <span style="color: #2a2826">中文</span></span>
</nav>

<div style="position: absolute; left: 24px; top: 44px; width: 342px; height: 18px; border-radius: 9px; background: #262321; box-shadow: inset 0 4px 5px rgba(0,0,0,.7), 0 1px 0 rgba(255,255,255,.7)"></div>

<main style="position: absolute; left: 36px; top: 53px; width: 318px; box-sizing: border-box; padding: 26px 18px 12px; background: {PAPER}; box-shadow: 0 22px 30px -20px rgba(70,56,30,.5)">
<h1 style="margin: 0; font: 700 23px/30px {MONO}; letter-spacing: .32em; text-indent: .32em; text-align: center">赛博杂货铺</h1>
<p style="margin: 2px 0 0; font: 400 10.5px/16px {MONO}; letter-spacing: .34em; text-indent: .34em; text-align: center">CYBER BODEGA</p>
<p style="margin: 2px 0 0; font: 400 12px/18px {MONO}; text-align: center; color: #5c5c58">零肉身造物 · 山下分号</p>
{rule()}
{line('2026-11-30 12:31', '单号 000001', size=12)}
{line('收银：没人，全是代码', '02 号柜', size=12)}
{rule()}
{line('品名', '金额', bold=True, size=12)}
<div style="height: 6px"></div>
{rows}
{rule()}
<div style="position: relative">
{line('合计 6 件', '¥0.00', bold=True, size=14)}
{line('实收', '¥0.00')}
{line('找零', '你的下班时间', bold=True)}
<div style="position: absolute; left: 82px; top: -22px; transform: rotate(-13deg); opacity: .86; mix-blend-mode: multiply">{stamp()}</div>
</div>
{rule()}
<p style="margin: 0 0 9px; font: 400 12px/18px {MONO}; text-align: center">不用注册 · 不收门票 · 结账不用排队</p>
{barcode()}
<p style="margin: 5px 0 0; font: 400 10.5px/16px {MONO}; letter-spacing: .3em; text-indent: .3em; text-align: center">0 000000 000000</p>
<p style="margin: 6px 0 0; font: 700 12px/18px {MONO}; text-align: center">谢谢惠顾，欢迎再来白拿</p>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 318 8" width="318" height="8" aria-hidden="true" style="position: absolute; left: 0; bottom: -8px; display: block"><path d="M0 0 {zig}L318 0 Z" fill="{PAPER}"/></svg>
</main>

<div style="position: absolute; left: 24px; top: 58px; width: 342px; height: 5px; border-radius: 0 0 5px 5px; background: #33302D; box-shadow: 0 5px 7px rgba(0,0,0,.28)"></div>

<a href="{QIANSHOU}" style="position: absolute; left: 36px; top: 806px; width: 318px; height: 60px; box-sizing: border-box; padding: 11px 18px 0; background: {PAPER}; box-shadow: 0 22px 30px -20px rgba(70,56,30,.5); font: 400 12px/18px {MONO}; color: #1F1F1F; text-decoration: none; display: flex; justify-content: space-between">
<span>副联：找和尚请上山</span><span style="font-weight: 700">千手院 →</span>
</a>
</div>'''


# ------------------------------------------------------------------ C 白昼货架
WALL, DAY_INK, DAY_GREY, HOT = "#F8F9FA", "#141414", "#5E636B", "#E8472B"
ANCHORS = __import__('json').load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'out', 'anchors.json')))   # shot3d.py 量出来的搁板前沿
SHELF_TOP = 258


def C(img="shelf.png"):
    cells = ""
    for it, (x, y) in zip(ITEMS, ANCHORS):
        cells += f'''<a href="{it['href']}" aria-label="{it['name']}：{it['sub']}" style="position: absolute; left: {x - 58}px; top: {SHELF_TOP + y - 118}px; width: 116px; height: 196px; text-decoration: none; color: {DAY_INK}; text-align: center">
<span style="position: absolute; left: 0; top: 152px; width: 116px; font: 600 13px/18px {SANS}">{it['name']}</span>
<span style="position: absolute; left: 0; top: 172px; width: 116px; font: 500 10.5px/16px {LAT}; letter-spacing: .08em; color: {DAY_GREY}; font-variant-numeric: tabular-nums">{it['no']} · ¥0.00</span>
</a>'''
    sun = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" style="display: block">'
           f'<g fill="none" stroke="{DAY_INK}" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/>'
           + "".join(f'<path d="M12 {a} L12 {b}" transform="rotate({d} 12 12)"/>' for d in range(0, 360, 45) for a, b in [(2.2, 4.6)])
           + '</g></svg>')
    return f'''<div style="position: relative; width: 390px; height: 844px; overflow: hidden; background: {WALL}; color: {DAY_INK}; font-family: {SANS}">
<nav style="position: absolute; left: 24px; right: 24px; top: 13px; display: flex; justify-content: space-between; font: 500 12px/20px {LAT}; letter-spacing: .04em">
<a href="{HOME}" style="color: {DAY_GREY}; text-decoration: none">← 零肉身造物</a>
<span style="color: #8b9097"><a href="#" style="color: #6b7078; text-decoration: none">EN</a> · <span style="color: {DAY_INK}">中文</span></span>
</nav>

<header style="position: absolute; left: 24px; top: 60px; width: 342px">
<p style="margin: 0; font: 500 10.5px/16px {LAT}; letter-spacing: .2em; color: {DAY_GREY}">02 / 05</p>
<h1 style="margin: 8px 0 0; font: 300 39px/46px {SANS}; letter-spacing: .14em">赛博杂货铺</h1>
<p style="margin: 12px 0 0; width: 300px; font: 400 14px/22px {SANS}; color: {DAY_GREY}">小工具都在货架上。不用注册，不收门票，结账不用排队。</p>
<div style="margin: 14px 0 0; display: flex; align-items: center; justify-content: space-between; font: 500 12px/16px {LAT}; letter-spacing: .06em">
<span style="display: flex; align-items: center; gap: 8px"><span style="width: 7px; height: 7px; border-radius: 50%; background: {HOT}"></span>营业中 24/7</span>
<span style="display: flex; align-items: center; gap: 6px; color: {DAY_GREY}">{sun}<span>影子跟着你手机的钟走 · 12:31</span></span>
</div>
</header>

<img src="{img}" alt="两层白搁板上摆着六样白色小物件：榨汁器、圆镜、两脚规、小画、小房子和硬币、一卷铁屑" style="position: absolute; left: 0; top: {SHELF_TOP}px; width: 390px; height: 540px; display: block">
{cells}

<a href="{QIANSHOU}" style="position: absolute; left: 24px; top: 800px; width: 342px; font: 400 12px/20px {SANS}; color: {DAY_GREY}; text-decoration: none; display: flex; justify-content: space-between; border-top: 1px solid rgba(20,20,20,.12); padding-top: 10px">
<span>找办公室那群和尚？他们住在山上的千手院</span><span style="color: {DAY_INK}">→</span>
</a>
</div>'''
