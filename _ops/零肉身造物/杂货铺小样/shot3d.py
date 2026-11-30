# -*- coding: utf-8 -*-
"""C 白昼货架的 3D 图：起一个本地小服务，开 c-scene.html，截成 out/shelf.png（390×540，3 倍），顺手把标签锚点写进 out/anchors.json。"""
import http.server, json, os, socketserver, sys, threading
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE); os.makedirs("out", exist_ok=True)
W, H = 390, 540

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(("127.0.0.1", 0), Quiet)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--no-sandbox", "--enable-unsafe-swiftshader", "--use-angle=swiftshader", "--ignore-gpu-blocklist"])
    pg = b.new_context(viewport={"width": W, "height": H}, device_scale_factor=int(sys.argv[1]) if len(sys.argv) > 1 else 3).new_page()
    msgs = []
    pg.on("console", lambda m: msgs.append(m.text)); pg.on("pageerror", lambda e: msgs.append("ERR " + str(e)))
    pg.goto(f"http://127.0.0.1:{port}/c-scene.html?w={W}&h={H}" + (("&" + sys.argv[2]) if len(sys.argv) > 2 else ""))
    try:
        pg.wait_for_function("window.__done === true", timeout=120000)
    except Exception as e:
        print("没画完：", str(e)[:200]); print("\n".join(msgs[:10])); sys.exit(1)
    pg.wait_for_timeout(300)
    pg.screenshot(path="out/shelf.png")
    json.dump(pg.evaluate("window.__anchors"), open("out/anchors.json", "w"))
    print("ok", pg.evaluate("window.__anchors"), [m for m in msgs if "ERR" in m or "rror" in m][:3])
    b.close()
srv.shutdown()
