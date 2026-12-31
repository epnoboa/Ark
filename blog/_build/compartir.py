"""Imágenes para compartir (1200 x 630) a partir de las miniaturas. Uso: python3 _build/compartir.py (requiere Playwright y Chrome)."""
import json, html, base64
from pathlib import Path
from playwright.sync_api import sync_playwright
B = Path(__file__).resolve().parent.parent
posts = json.loads((B / "_build/posts.json").read_text(encoding="utf-8"))
F = base64.b64encode((B / "fuentes/schibsted-grotesk-latin-wght-normal.woff2").read_bytes()).decode()
CSS = "@font-face{font-family:S;src:url(data:font/woff2;base64," + F + ") format('woff2');font-weight:400 900}*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;display:grid;grid-template-columns:600px 600px;background:#0f2540;color:#f3f1ec;font-family:S}.t{padding:64px 52px;display:flex;flex-direction:column;justify-content:space-between;border-left:10px solid #e58426}h1{font-size:50px;line-height:1.1;letter-spacing:-.025em;font-weight:700;text-wrap:balance}p{font-size:27px;font-weight:600}.i svg{display:block;width:720px;height:630px;margin-left:-60px}.i{overflow:hidden}"
(B / "compartir").mkdir(exist_ok=True)
items = [(p["slug"], p["title"], p["slug"]) for p in posts] + [("portada", "Todo lo que necesitas saber antes de construir o regularizar tu casa", posts[3]["slug"]), ("principal", "Arquitecto en Guayaquil para diseñar, construir y regularizar tu vivienda", posts[4]["slug"])]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome"); g = b.new_page(viewport={"width": 1200, "height": 630})
    for n, t, s in items:
        svg = (B / f"miniaturas/{s}.svg").read_text(encoding="utf-8")
        g.set_content(f'<style>{CSS}</style><div class="t"><h1>{html.escape(t)}</h1><p>Arq. Mario Noboa<br>arknoboa.com</p></div><div class="i">{svg}</div>')
        g.evaluate("document.fonts.ready"); g.wait_for_timeout(100)
        g.screenshot(path=str(B / f"compartir/{n}.jpg"), type="jpeg", quality=84)
    b.close()
