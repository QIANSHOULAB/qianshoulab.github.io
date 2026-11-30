# -*- coding: utf-8 -*-
"""三张并排的总览图：out/三选一.png（每张手机屏 2 倍）。"""
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
COLS = [("A", "贩卖机", "一屏，点哪个掉哪个"), ("B", "小票", "整页一张收银小票"), ("C", "白昼", "白搁板，小物件晒太阳")]
cells = "".join(f'''<figure><figcaption><b>{k}</b><span class="n">{n}</span><span class="s">{s}</span></figcaption>
<img src="{k}.png" alt=""></figure>''' for k, n, s in COLS)
html = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>
html,body{{margin:0;background:#17181A}}
body{{width:1290px;padding:36px 30px 40px;box-sizing:border-box;font-family:'Noto Sans CJK SC',sans-serif;color:#fff;-webkit-font-smoothing:antialiased}}
h1{{margin:0 0 26px;font:500 22px/30px 'Noto Sans CJK SC';letter-spacing:.06em;color:#9da1a8}} h1 b{{color:#fff;font-weight:700}}
.row{{display:flex;gap:30px}} figure{{margin:0;width:390px}}
figcaption{{display:flex;align-items:baseline;gap:12px;margin:0 0 14px;white-space:nowrap}}
figcaption b{{font:900 40px/44px 'Inter';}} .n{{font:700 26px/44px 'Noto Sans CJK SC'}} .s{{font:400 15px/44px 'Noto Sans CJK SC';color:#9da1a8}}
img{{display:block;width:390px;height:844px;border-radius:26px}}
</style></head><body>
<h1><b>赛博杂货铺</b> · 三个反方向 · 手机屏</h1>
<div class="row">{cells}</div>
</body></html>'''
open(os.path.join(HERE, "out", "overview.html"), "w", encoding="utf-8").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1290, "height": 1000}, device_scale_factor=2).new_page()
    pg.goto("file://" + os.path.join(HERE, "out", "overview.html")); pg.wait_for_timeout(500)
    pg.screenshot(path=os.path.join(HERE, "out", "三选一.png"), full_page=True)
    b.close()
print("ok")
