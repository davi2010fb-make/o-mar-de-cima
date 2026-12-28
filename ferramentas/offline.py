"""Gera O-Mar-de-Cima.html: um arquivo só, que abre sem internet (three.js e fontes embutidos).
Uso: npm i three@0.160.0 @fontsource/forum @fontsource/alegreya-sans && python3 ferramentas/offline.py"""
import base64, os, re, sys
r = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); nm = sys.argv[1] if len(sys.argv) > 1 else os.path.join(r, 'node_modules')
b = lambda p: base64.b64encode(open(os.path.join(nm, p), 'rb').read()).decode()
h = open(os.path.join(r, 'index.html'), encoding='utf-8').read()
f = '@font-face{font-family:Forum;src:url(data:font/woff2;base64,%s)}' % b('@fontsource/forum/files/forum-latin-400-normal.woff2')
for w in (500, 700, 800): f += '@font-face{font-family:"Alegreya Sans";font-weight:%d;src:url(data:font/woff2;base64,%s)}' % (w, b('@fontsource/alegreya-sans/files/alegreya-sans-latin-%d-normal.woff2' % w))
h = re.sub(r'<link rel="preconnect"[^>]*><link rel="stylesheet"[^>]*>', '', h, count=1).replace('<style>', '<style>' + f, 1)
u = 'await import("https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js")'; assert u in h
h = h.replace(u, 'await import(URL.createObjectURL(new Blob([Uint8Array.from(atob(document.getElementById("tj").textContent.trim()),c=>c.charCodeAt(0))],{type:"text/javascript"})))')
h = h.replace('<script type="application/json" id="mj">', '<script type="text/plain" id="tj">' + b('three/build/three.module.min.js') + '</script>\n<script type="application/json" id="mj">', 1)
open(os.path.join(r, 'O-Mar-de-Cima.html'), 'w', encoding='utf-8').write(h); print('ok', len(h) // 1024, 'KB')
