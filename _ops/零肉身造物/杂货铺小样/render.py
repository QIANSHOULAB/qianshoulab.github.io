# -*- coding: utf-8 -*-
"""出图：python3 render.py A B C  →  out/A.html、out/A.png（390×844，3 倍）。"""
import importlib
import os
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

PAGE = """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=390">
<title>{title}</title>
<style>html,body{{margin:0}}body{{width:390px;height:844px;overflow:hidden;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}}</style>
</head><body>
{frag}
</body></html>
"""


def main(names, scale=3):
    import parts
    importlib.reload(parts)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--no-sandbox", "--enable-unsafe-swiftshader", "--font-render-hinting=none"])
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=scale)
        for n in names:
            frag = getattr(parts, n)()
            path = os.path.join(OUT, f"{n}.html")
            with open(path, "w", encoding="utf-8") as f:
                f.write(PAGE.format(title=n, frag=frag))
            pg = ctx.new_page()
            pg.goto("file://" + path)
            pg.wait_for_timeout(400)
            pg.screenshot(path=os.path.join(OUT, f"{n}.png"))
            pg.close()
            print(n, "ok")
        b.close()


if __name__ == "__main__":
    main(sys.argv[1:] or ["A", "B"])
