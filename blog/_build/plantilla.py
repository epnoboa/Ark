"""Arma el blog de Arq. Mario Noboa: posts/*.html (textos) + posts.json (datos) + laminas/*.svg (dibujos).
Uso: python plantilla.py"""
import json, pathlib, html, re, unicodedata

BASE = pathlib.Path(__file__).resolve().parent
OUT = BASE.parent
DOM = "https://www.arknoboa.com"  # arknoboa.com redirige aquí
WA = "https://wa.me/593963970803"
LOGO = ('<svg viewBox="0 0 512 512" aria-hidden="true"><rect width="512" height="512" rx="40" fill="#0f2540"/>'
        '<path fill="#f3f1ec" d="M91 365V73l165 175L421 73v292h-58V220L256 332 149 220v145z"/>'
        '<rect x="120" y="403" width="272" height="27" fill="#e58426"/></svg>')

HEAD = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{ogtype}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="es_EC">
<meta property="og:site_name" content="Arq. Mario Noboa">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f2540">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="fuentes/schibsted-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="articulo.css">{css}
{schema}
<script src="/medicion.js" defer></script>
</head>
<body>
<a class="salta" href="#contenido">Saltar al contenido</a>
<header class="top"><div class="wrap"><a class="marca" href="/">{logo}<span>Arq. Mario Noboa</span></a>
<nav aria-label="Principal"><a class="lk" href="index.html">Blog</a><a class="btn s wa" data-m="{wam}" href="{wa}">Escribir por WhatsApp</a></nav></div>
<div class="avance" aria-hidden="true"></div></header>
"""

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def migas(p, url):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{DOM}/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{DOM}/blog"},
        {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]}

def citas(t):
    return re.sub(r'\[\[(\d+)\]\]', r'<sup class="r"><a href="#f\1" aria-label="Fuente \1">\1</a></sup>', t)

def etiquetas(t):
    """Copia los encabezados de cada tabla en las celdas, para que en el celular se lean como fichas."""
    def tabla(m):
        hs = [re.sub('<[^>]+>', '', h) for h in re.findall(r'<th>(.*?)</th>', m[0], re.S)]
        def fila(r):
            n = iter(hs)
            return re.sub(r'<td>', lambda _: f'<td data-l="{html.escape(next(n, ""))}">', r[0])
        return re.sub(r'<tr>.*?</tr>', fila, m[0], flags=re.S)
    return re.sub(r'<table>.*?</table>', tabla, t, flags=re.S)

FL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
CH = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M5 9l7 7 7-7"/></svg>'

HERRAMIENTA = """<form class="tool dk" hidden onsubmit="return false">
<h3>¿Qué trámite le toca a tu obra?</h3>
<fieldset><legend>¿Qué vas a hacer?</legend><div class="ops">
<label><input type="radio" name="obra" value="nueva" checked>Casa nueva</label>
<label><input type="radio" name="obra" value="ampliar">Ampliar</label>
<label><input type="radio" name="obra" value="dentro">Remodelar por dentro</label>
<label><input type="radio" name="obra" value="hecha">Ya la construí</label></div></fieldset>
<div class="m2"><label class="et" for="m2n">¿Cuántos metros vas a construir en total?</label>
<div class="fila"><input type="range" min="10" max="1200" step="10" value="120" aria-label="Metros cuadrados">
<span class="num"><input id="m2n" type="number" inputmode="numeric" min="1" max="99999" value="120">m²</span></div></div>
<div class="res"><div aria-live="polite"><p class="r1"></p><ul></ul></div>
<a class="btn" href="https://wa.me/593963970803">Consultar este caso """ + FL + """</a></div>
</form>"""

def rel(t):
    """Enlaces relativos: funcionan igual en el sitio y abriendo la carpeta en el computador."""
    return t.replace('href="/blog/"', 'href="index.html"').replace('href="/blog/', 'href="')

def dibujo(p, mini=False):
    s = (BASE / p["lamina"]).read_text(encoding="utf-8")
    if mini:
        s = re.sub(r"<title>.*?</title>|<text.*?</text>", "", s).replace('role="img"', 'aria-hidden="true"')
    return s

def slug(t):
    t = unicodedata.normalize("NFD", re.sub("<[^>]+>", "", t).lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def indice(body, toc):
    """Pone id a cada subtema y arma el índice con todos, usando el nombre corto si existe."""
    corto = dict(re.findall(r'<a href="#([^"]+)">(.*?)</a>', toc))
    items = []
    def h2(m):
        i = m[1] or slug(m[2])
        items.append((i, corto.get(i, re.sub("<[^>]+>", "", m[2]))))
        return f'<h2 id="{i}">{m[2]}</h2>'
    body = re.sub(r'<h2(?: id="([^"]+)")?>(.*?)</h2>', h2, body)
    return body, "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items), len(items)

def pie(p_wam):
    return f"""<footer class="pie"><div class="wrap"><span>Arq. Mario Noboa. Trámites municipales y permisos de construcción en Guayaquil, Samborondón y Durán.</span><span>WhatsApp 0963970803</span></div></footer>
<div class="fija"><a class="btn wa" data-m="{html.escape(p_wam)}" href="{WA}">Escríbeme por WhatsApp {FL}</a></div>
<script src="articulo.js" defer></script>
</body>
</html>
"""

def articulo(p, otros):
    e = html.escape
    url = f'{DOM}/blog/{p["slug"]}.html'
    body = (BASE / "posts" / f'{p["slug"]}.html').read_text(encoding="utf-8")
    schema = [{"@context": "https://schema.org", "@type": "Article", "image": f'{DOM}/blog/compartir/{p["slug"]}.jpg', "headline": p["h1"], "description": p["desc"],
               "datePublished": p["date"], "dateModified": p.get("date_mod", p["date"]), "inLanguage": "es-EC", "mainEntityOfPage": url,
               "author": {"@type": "Person", "name": "Arq. Mario Noboa", "jobTitle": "Arquitecto"},
               "publisher": {"@type": "Organization", "name": "Arq. Mario Noboa"}},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                  {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}]
    lead = re.search(r'<p class="lead">.*?</p>', body, re.S)[0]
    toc = re.search(r'<nav class="toc".*?</nav>', body, re.S)[0]
    faq = "".join(f"<details><summary>{e(q)}{CH}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])
    src = "".join(f'<li id="f{n}">{s}</li>' for n, s in enumerate(p["sources"], 1))
    body = etiquetas(citas(body.replace(lead, "").replace(toc, "").replace("<!--HERRAMIENTA-->", HERRAMIENTA)))
    body += f'\n<h2 id="preguntas">Preguntas frecuentes</h2><div class="faq">{faq}</div>\n<h2 id="fuentes">Fuentes</h2><div class="src"><ol>{src}</ol></div>'
    body, lis, n = indice(body, toc)
    claves = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in p["claves"])
    sig = "".join(f'<li><a href="{o["slug"]}.html"><b>{e(o["h1"])}</b><span>{e(o["excerpt"])}</span></a></li>' for o in otros)
    return rel(HEAD.format(title=e(p["title"]), desc=e(p["desc"]), url=url, ogtype="article", img=f'{DOM}/blog/compartir/{p["slug"]}.jpg', css="", schema="\n".join(ld(x) for x in schema + [migas(p, url)]), logo=LOGO, wam=e(p["wam"]), wa=WA) + f"""<main id="contenido"><article>
<div class="wrap"><div class="abre"><div>
<p class="ruta"><a href="index.html">Blog</a> / {e(p["cat"])}</p>
<h1>{e(p["h1"])}</h1>
{lead}
<p class="firma"><b>Arq. Mario Noboa</b><br>Normas revisadas el {p["date_txt"]}. {p["read"]} minutos de lectura.</p>
</div><figure class="lamina">{dibujo(p)}<figcaption>{e(p["lamina_pie"])}</figcaption></figure></div>
<dl class="claves">{claves}</dl>
<div class="cuerpo"><nav class="indice" aria-label="Contenido de la guía"><details><summary><span class="esc">En esta guía</span><span class="mov"><span class="sub">En esta guía</span><span class="cta-n" aria-hidden="true">{n} temas</span></span>{CH}</summary><ol>{lis}</ol></details><div class="avance" aria-hidden="true"></div></nav>
<div class="txt">{body}</div></div></div>
</article>
<section class="fin dk"><div class="wrap"><div><h2>{p["cta_h"]}</h2><p>{p["cta_p"]}</p></div>
<div><a class="btn wa" data-m="{e(p["wam"])}" href="{WA}">{p["cta_btn"]} {FL}</a><small>La primera consulta es gratis y sin compromiso.</small></div></div></section>
<section class="wrap sigue"><h2>Sigue leyendo</h2><ul>{sig}</ul></section></main>
""" + pie(p["wam"]))

def portada(posts):
    e = html.escape
    url = f"{DOM}/blog"
    grupos = {}
    for p in posts:
        grupos.setdefault(p["grupo"], []).append(p)
    sec = "".join(f'<section class="grupo"><h2>{e(g)}</h2><ul>' + "".join(
        f'<li><a href="{p["slug"]}.html"><img src="miniaturas/{p["slug"]}.svg" width="480" height="420" alt="" loading="lazy"><span><b>{e(p["h1"])}</b><span>{e(p["excerpt"])}</span></span></a></li>' for p in ps) + "</ul></section>" for g, ps in grupos.items())
    return HEAD.format(title="Blog: permisos, regularización y trámites en Guayaquil | Arq. Mario Noboa",
        desc="Guías sobre permisos de construcción, regularización, inspección final y división de solar en Guayaquil, Samborondón y Durán, por el Arq. Mario Noboa.",
        url=url, ogtype="website", img=f"{DOM}/blog/compartir/portada.jpg", css='\n<link rel="stylesheet" href="blog.css">', schema=ld({"@context": "https://schema.org", "@type": "Blog", "name": "Blog de Arq. Mario Noboa", "url": url, "inLanguage": "es-EC"}),
        logo=LOGO, wam="una duda de mi casa", wa=WA) + f"""<main id="contenido"><div class="wrap">
<div class="hub"><h1>Todo lo que necesitas saber antes de construir o regularizar tu casa</h1>
<p class="lead">Guías para propietarios de Guayaquil, Samborondón y Durán. Elige en qué momento estás.</p></div>
{sec}</div>
<section class="fin dk"><div class="wrap"><div><h2>¿No sabes por cuál empezar?</h2><p>Cuéntame qué tienes construido o qué quieres construir, y en qué cantón. Te digo qué trámite va primero.</p></div>
<div><a class="btn wa" data-m="una duda de mi casa" href="{WA}">Contar mi caso {FL}</a><small>La primera consulta es gratis y sin compromiso.</small></div></div></section></main>
""" + pie("una duda de mi casa")

posts = json.loads((BASE / "posts.json").read_text(encoding="utf-8"))
for i, p in enumerate(posts):
    resto = posts[i + 1:] + posts[:i]
    otros = sorted(resto, key=lambda o: o["grupo"] != p["grupo"])[:3]
    (OUT / f'{p["slug"]}.html').write_text(articulo(p, otros), encoding="utf-8")
# La portada se abre como arknoboa.com/blog, sin barra final: sus rutas pasan por ../blog/ para que carguen igual en /blog, en /blog/ y en la carpeta.
inicio = re.sub(r'(href|src)="(?!https?:|/|#|data:|\.\./)', r'\1="../blog/', portada(posts))
(OUT / "index.html").write_text(inicio, encoding="utf-8")
# Mapa de sitio y robots.txt, en la raíz
urls = [(f"{DOM}/", "2026-12-31"), (f"{DOM}/blog", max(p["date_mod"] for p in posts))] + [(f'{DOM}/blog/{p["slug"]}.html', p["date_mod"]) for p in posts]
(OUT.parent / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"<url><loc>{u}</loc>" + (f"<lastmod>{d}</lastmod>" if d else "") + "</url>\n" for u, d in urls) + "</urlset>\n", encoding="utf-8")
(OUT.parent / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n", encoding="utf-8")
print("ok", len(posts))
