# Generates the multi-page demos into demos/<key>/.  Run: python build.py
import json, pathlib, urllib.parse
from html import escape
from demos_data import DEMOS

OUT = pathlib.Path(__file__).resolve().parent / 'demos'
WA = 'https://wa.me/34604904824?text='
PYME = False  # True while writing the 5-page version

def img(i, w=900):
    return f'https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w={w}&q=75'

def wa(text):
    return WA + urllib.parse.quote(text)

def pages(k, d):
    price = {'restaurante': ('menus', 'Grupos'), 'inmobiliaria': ('hipoteca', 'Hipoteca'), 'gimnasio': ('precios', 'Cuotas')}.get(k, ('precios', 'Precios'))
    svc = {'restaurante': 'carta', 'inmobiliaria': 'propiedades'}.get(k, 'servicios')
    if PYME:
        return [('', 'Inicio'), (svc, d['svc_page']), ('galeria', 'Galería'), ('nosotros', 'Nosotros'), ('contacto', 'Contacto')]
    return [('', 'Inicio'), (svc, d['svc_page']), price, ('galeria', 'Galería'), ('nosotros', 'Nosotros'), ('contacto', 'Contacto')]

def url(k, slug):
    base = f'/demos/{k}/'
    if PYME:
        base += 'pyme/'
        slug = 'contacto' if slug == 'reservar' else slug
    return base + (slug + '/' if slug else '')

def layout(k, d, slug, title, body):
    t = d['theme']
    css = ':root{' + ''.join(f'--{n}:{v};' for n, v in t.items()) + f"--fh:{d['fh']};--fb:{d['fb']}}}"
    menu = ''.join(f'<li><a href="{url(k, s)}"' + (' aria-current="page"' if s == slug else '') + f'>{n}</a></li>' for s, n in pages(k, d))
    cta = 'Reservar mesa' if k == 'restaurante' else 'Pedir visita' if k == 'inmobiliaria' else 'Reservar cita'
    if PYME:
        cta = 'Contactar'
    bar = ('<span><b>Corporativa · 5 páginas · desde 950 € + IVA</b></span><a href="/demos/%s/">Ver versión completa (1.490 €)</a>' % k) if PYME else f'<span>Prototipo interactivo · datos de ejemplo</span><a href="{url(k, "express")}">Ver versión de 1 página (450 €)</a>'
    ask = wa(f"Hola Sahel, he visto la demo de {d['brand']} y quiero una web así para mi negocio.")
    logo = f'<a class="logo" href="{url(k, "")}"><span class="mark">{d["icon"]}</span>{escape(d["brand"])}</a>'
    hours = ''.join(f'<li>{a}: {b}</li>' for a, b in d['hours'])
    links = ''.join(f'<li><a href="{url(k, s)}">{n}</a></li>' for s, n in pages(k, d))
    top = ''.join(f'<li><a href="{url(k, pages(k, d)[1][0])}">{escape(s[1])}</a></li>' for s in d['services'][:4])
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'LocalBusiness', 'name': d['brand'], 'address': d['address']}, ensure_ascii=False)
    name = f"{title} · {d['brand']}" if slug else f"{d['brand']} · {d['sector']}"
    return f'''<!doctype html>
<html lang="es" data-demo="{k}"{' class="upper"' if d['upper'] else ''}>
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(name)}</title>
<meta name="description" content="{escape(d['lead'])}">
<meta name="robots" content="noindex"><meta name="theme-color" content="{t['accent']}">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={d['font']}&display=swap">
<style>{css}</style>
<link rel="stylesheet" href="/demos/demo-x.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<div class="demobar"><a href="/demos/">← Todas las demos</a>{bar}<a class="get" href="{ask}" target="_blank" rel="noopener">Pedir mi web →</a></div>
<header class="hd"><div class="wrap">{logo}<ul class="menu">{menu}</ul><a class="btn sm hd-cta" href="{url(k, 'reservar')}">{cta}</a><button class="burger" type="button" aria-label="Menú" aria-expanded="false">☰</button></div></header>
<main id="contenido">
{body}
<section class="s"><div class="wrap"><div class="band" data-rv><h2>¿Hablamos?</h2><p>Reserva en menos de un minuto o escríbenos por WhatsApp.</p><div class="row" style="justify-content:center"><a class="btn" href="{url(k, 'reservar')}">{cta}</a><a class="btn ghost" href="{wa('Hola, tengo una consulta sobre ' + d['brand'])}" target="_blank" rel="noopener">WhatsApp</a></div></div></div></section>
</main>
<footer class="ft"><div class="wrap">
<div class="cols">
<div>{logo}<p>{escape(d['lead'])}</p><a class="btn sm" href="{url(k, 'reservar')}">{cta}</a></div>
<div><h3>Páginas</h3><ul>{links}{'' if PYME else f'<li><a href="{url(k, "reservar")}">{cta}</a></li>'}</ul></div>
<div><h3>{d['svc_page']}</h3><ul>{top}</ul></div>
<div><h3>Visítanos</h3><ul><li>{d['address']}</li><li><a href="tel:+34604904824">+34 604 904 824</a></li>{hours}</ul></div>
</div>
<div class="legal"><span>© 2026 {escape(d['brand'])} (negocio de ejemplo)</span><span><a href="{url(k, 'legal')}">Aviso legal y privacidad</a></span><a href="https://sahelproject.es" target="_blank" rel="noopener">Diseño web por SahelProject.es</a></div>
</div></footer>
<script src="/demos/demo-x.js" defer></script>
<script src="/demos/demo-kit.js" defer></script>
</body></html>
'''

def head(kicker, title, sub='', center=False):
    return f'<div class="head{" center" if center else ""}" data-rv><p class="kicker">{kicker}</p><h2>{title}</h2>' + (f'<p class="muted">{sub}</p>' if sub else '') + '</div>'

def page_header(k, d, title, sub):
    cube = ''.join(f'<i>{d["icon"]}</i>' for _ in range(6))
    return f'<section class="ph"><div class="hero-bg" style="background-image:url({img(d["hero"][0], 1600)})"></div><div class="wrap"><div class="crumb"><a href="{url(k, "")}">Inicio</a> / {title}</div><h1>{title}</h1><p>{sub}</p></div><div class="cube-wrap" aria-hidden="true"><div class="cube">{cube}</div></div></section>'

def card(k, d, s):
    cat, name, desc, num, label, pic = s
    if k == 'inmobiliaria':
        action = f'<button class="btn sm" type="button" data-zoom="{img(pic, 1400)}" data-title="{escape(name)}" data-text="{escape(desc)} {label}">Ver ficha</button>'
    else:
        action = f'<a class="btn sm ghost" href="{url(k, "reservar")}?s={urllib.parse.quote(name)}">Reservar</a>'
    return f'<article class="card" data-tilt data-rv data-cat="{cat}"><span class="tag">{cat}</span><div class="pic"><img src="{img(pic)}" alt="{escape(name)}" loading="lazy"></div><div class="body"><h3>{escape(name)}</h3><p class="muted">{desc}</p><div class="spread"><span class="price">{label}</span>{action}</div></div></article>'

def ring(d):
    ids = list(dict.fromkeys([s[5] for s in d['services']] + d['hero']))[:8]
    figs = ''.join(f'<figure><img src="{img(i, 600)}" alt="Foto de ejemplo" loading="lazy"></figure>' for i in ids)
    return f'<div class="ring-wrap"><div class="ring">{figs}</div></div><p class="muted" style="text-align:center">Arrastra para girar</p>'

def flips(d):
    return '<div class="grid four">' + ''.join(f'<div class="flip" tabindex="0" data-rv><div class="flip-in"><div class="face"><div class="ico">{i}</div><h3>{t}</h3><span class="muted">Toca para ver más</span></div><div class="face back"><h3>{t}</h3><p>{x}</p></div></div></div>' for i, t, x in d['perks']) + '</div>'

def faq(d):
    return ''.join(f'<details data-rv><summary>{q}</summary><p>{a}</p></details>' for q, a in d['faq'])

def split(d, pic, link):
    return f'''<div class="split"><div data-rv><p class="kicker">Quiénes somos</p><h2>Hecho con cuidado, pensado para ti</h2><p class="muted">{d['about'][0]}</p><p class="muted">{d['about'][1]}</p><ul class="checks">{''.join(f'<li>{p[1]}</li>' for p in d['perks'])}</ul>{link}</div><div class="photo3d" data-rv><figure><img src="{img(pic, 1100)}" alt="{escape(d['brand'])}" loading="lazy"></figure></div></div>'''

def steps(k):
    s = [('Elige', 'Mira opciones y precios sin llamar.'), ('Reserva', 'Escoge día y hora en cuatro pasos.'), ('Confirma', 'Te respondemos por WhatsApp.'), ('Disfruta', 'Llega a tu hora y listo.')]
    if k == 'inmobiliaria':
        s = [('Cuéntanos', 'Qué buscas y tu presupuesto.'), ('Selección', 'Te enseñamos solo lo que encaja.'), ('Visita', 'Quedamos el día que te venga bien.'), ('Llaves', 'Te acompañamos hasta la firma.')]
    return '<div class="steps">' + ''.join(f'<div class="card step" data-tilt data-rv><h3>{a}</h3><p class="muted">{b}</p></div>' for a, b in s) + '</div>'

def home(k, d):
    h = d['hero']; svc = pages(k, d)[1][0]
    stats = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in d['stats'])
    chips = ''.join(f'<div class="chip c{n}"><b>{a}</b>{b}</div>' for n, (a, b) in enumerate(d['chips'], 1))
    return f'''<section class="hero"><div class="hero-bg" style="background-image:url({img(h[0], 1800)})"></div><div class="wrap">
<div><p class="kicker">{d['sector']}</p><h1>{d['title']}</h1><p class="lead">{d['lead']}</p><div class="row"><a class="btn" href="{url(k, 'reservar')}">Reservar ahora</a><a class="btn ghost" href="{url(k, svc)}">Ver {d['svc_page'].lower()}</a></div></div>
<div class="scene" aria-hidden="true"><div class="stage"><div class="layer l1"><img src="{img(h[0])}" alt=""></div><div class="layer l2"><img src="{img(h[1], 500)}" alt=""></div><div class="layer l3"><img src="{img(h[2], 500)}" alt=""></div>{chips}</div></div>
</div></section>
<div class="stats"><div class="wrap"><ul data-rv>{stats}</ul></div></div>
<section class="s"><div class="wrap">{head('Destacado', d['svc_title'], '', True)}<div class="grid">{''.join(card(k, d, s) for s in d['services'][:3])}</div><p style="text-align:center;margin-top:36px"><a class="btn ghost" href="{url(k, svc)}">Ver todo</a></p></div></section>
<section class="s alt"><div class="wrap">{split(d, h[1], f'<a class="btn" href="{url(k, "nosotros")}">Conócenos</a>')}</div></section>
<section class="s"><div class="wrap">{head('Ventajas', 'Por qué elegirnos', '', True)}{flips(d)}</div></section>
<section class="s alt"><div class="wrap">{head('Galería', 'Un vistazo por dentro', '', True)}{ring(d)}<p style="text-align:center"><a class="btn ghost" href="{url(k, 'galeria')}">Abrir galería</a></p></div></section>
<section class="s"><div class="wrap">{head('Cómo funciona', 'Cuatro pasos', '', True)}{steps(k)}</div></section>'''

def services_page(k, d):
    cats = list(dict.fromkeys(s[0] for s in d['services']))
    chips = '<div class="chips" data-filters><button type="button" data-f="*" aria-pressed="true">Todo</button>' + ''.join(f'<button type="button" data-f="{c}" aria-pressed="false">{c}</button>' for c in cats) + '</div>'
    if k == 'restaurante':
        items = ''.join(f'<article class="card dish" data-tilt data-cat="{c}"><img src="{img(p, 300)}" alt="{escape(n)}" loading="lazy"><div><div class="spread"><h3>{n}</h3><span class="price">{l}</span></div><p class="muted">{x}</p></div></article>' for c, n, x, _, l, p in d['services'])
        body = f'<div>{chips}<div class="grid two">{items}</div><p class="muted">Consulta los alérgenos al reservar. Carta y precios de ejemplo.</p></div>'
    else:
        body = f'<div>{chips}<div class="grid">{"".join(card(k, d, s) for s in d["services"])}</div><p class="muted">Precios y fichas de ejemplo.</p></div>'
    out = page_header(k, d, d['svc_title'], d['lead']) + f'<section class="s"><div class="wrap">{body}</div></section>'
    if k == 'gimnasio':
        rows = ''.join('<tr>' + ''.join(f'<td>{"<b>" if n == 0 else ""}{c}{"</b>" if n == 0 else ""}</td>' for n, c in enumerate(r)) + '</tr>' for r in d['timetable'])
        out += f'<section class="s alt"><div class="wrap">{head("Semana tipo", "Horario de clases")}<div class="table-wrap" data-rv><table><thead><tr><th>Hora</th><th>Lun</th><th>Mar</th><th>Mié</th><th>Jue</th><th>Vie</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>'
    return out

def price_page(k, d):
    total = '<aside class="panel total"><p class="kicker">Estimación</p><output>0 €</output><p class="muted" data-monthly></p><button class="btn" type="button">Enviar por WhatsApp</button><p class="muted"><small>Orientativo. El precio final se confirma en persona.</small></p></aside>'
    if k == 'restaurante':
        opts = ''.join(f'<label class="opt"><input type="radio" name="menu" value="{p}" data-name="{n}"{" checked" if i == 0 else ""}><span><b>{n}</b><br><small class="muted">{x}</small></span><b class="price">{p} €</b></label>' for i, (n, p, x) in enumerate(d['menus']))
        return page_header(k, d, 'Menús para grupos', 'Elige menú y número de personas.') + f'<section class="s"><div class="wrap calc" data-calc><div class="panel"><h3>Menú por persona</h3><div class="opts">{opts}</div><label style="margin-top:22px"><span>Personas: <b data-n>8</b></span><input type="range" min="6" max="60" value="8" data-people></label></div>{total}</div></section>'
    if k == 'inmobiliaria':
        def rng(n, label, a, b, step, v):
            return f'<label><span>{label}: <b data-v="{n}"></b></span><input type="range" name="{n}" min="{a}" max="{b}" step="{step}" value="{v}"></label>'
        fields = rng('price', 'Precio de la vivienda', 100000, 2000000, 10000, 450000) + rng('down', 'Entrada', 10, 60, 5, 20) + rng('years', 'Plazo', 5, 30, 1, 25) + rng('rate', 'Interés anual', 1, 7, 0.1, 3)
        return page_header(k, d, 'Simulador de hipoteca', 'Calcula una cuota orientativa.') + f'<section class="s"><div class="wrap calc" data-mortgage><div class="panel" style="display:grid;gap:24px">{fields}</div><aside class="panel total"><p class="kicker">Cuota estimada</p><output></output><p class="muted" data-loan></p><button class="btn" type="button">Pedir asesoramiento</button><p class="muted"><small>Simulación orientativa, sin gastos ni impuestos. No es una oferta de préstamo.</small></p></aside></div></section>'
    out = ''
    if k == 'gimnasio':
        plans = ''.join(f'<article class="card plan{" hot" if hot else ""}" data-tilt data-rv><h3>{n}</h3><p class="price" style="font-size:2.6rem">{p} €<small class="muted">/mes</small></p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul><a class="btn{"" if hot else " ghost"}" href="{url(k, "reservar")}">Empezar</a></article>' for n, p, items, hot in d['plans'])
        out = f'<section class="s"><div class="wrap">{head("Cuotas", "Elige tu plan", "Sin permanencia (ejemplo).", True)}<div class="grid">{plans}</div></div></section>'
    opts = ''.join(f'<label class="opt"><input type="checkbox" value="{num}" data-name="{escape(n)}"><span>{n}</span><b class="price">{l}</b></label>' for _, n, _, num, l, _ in d['services'] if num)
    out += f'<section class="s{" alt" if k == "gimnasio" else ""}"><div class="wrap calc" data-calc data-months="{d.get("months", 0)}"><div class="panel"><h3>Marca lo que necesitas</h3><div class="opts">{opts}</div></div>{total}</div></section>'
    return page_header(k, d, pages(k, d)[2][1], 'Precios claros. Calcula tu estimación al momento.') + out

def gallery_page(k, d):
    seen = {}
    for s in d['services']:
        seen.setdefault(s[5], s[1])
    for n, i in enumerate(d['hero']):
        seen.setdefault(i, ['El espacio', 'Detalle', 'Ambiente'][n])
    shots = ''.join(f'<button class="shot" type="button" data-zoom="{img(i, 1400)}" data-title="{escape(t)}"><img src="{img(i, 700)}" alt="{escape(t)}" loading="lazy"><span>{t}</span></button>' for i, t in seen.items())
    return page_header(k, d, 'Galería', 'Fotos de ejemplo. Aquí van las de tu negocio.') + f'<section class="s"><div class="wrap">{ring(d)}</div></section><section class="s alt"><div class="wrap"><div class="masonry">{shots}</div></div></section>'

def about_page(k, d):
    return page_header(k, d, 'Nosotros', d['sector']) + f'<section class="s"><div class="wrap">{split(d, d["hero"][2], "")}</div></section><section class="s alt"><div class="wrap">{head("Nuestra forma de trabajar", "Lo que nos importa", "", True)}{flips(d)}</div></section><section class="s"><div class="wrap">{head("El proceso", "Paso a paso", "", True)}{steps(k)}</div></section><section class="s alt"><div class="wrap">{head("Opiniones", "Tus reseñas de Google, aquí", "En tu web real mostramos las opiniones verdaderas de tus clientes.", True)}</div></section>'

def contact_page(k, d):
    hours = ''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in d['hours'])
    return page_header(k, d, 'Contacto', 'Escríbenos, llámanos o ven a vernos.') + f'''<section class="s"><div class="wrap split" style="align-items:start">
<form class="panel form" data-contact><h3 class="full">Envíanos un mensaje</h3><label>Nombre<input name="Nombre" required autocomplete="name"></label><label>Teléfono<input name="Teléfono" type="tel" required autocomplete="tel"></label><label class="full">Mensaje<textarea name="Mensaje" rows="5" required></textarea></label><button class="btn full">Enviar por WhatsApp</button><small class="muted full">Demo: el mensaje llega a SahelProject.</small></form>
<div><ul class="hours">{hours}</ul><p>📍 {d['address']}<br>📞 <a href="tel:+34604904824">+34 604 904 824</a></p><iframe class="map" title="Mapa" loading="lazy" src="https://maps.google.com/maps?q=Puerta%20del%20Sol%2C%20Madrid&hl=es&output=embed"></iframe></div></div></section>
<section class="s alt"><div class="wrap" style="max-width:820px">{head('Dudas', 'Preguntas frecuentes', '', True)}{faq(d)}</div></section>'''

def book_page(k, d):
    what = [m[0] for m in d['menus']] + ['A la carta'] if k == 'restaurante' else ['Visita: ' + s[1] for s in d['services']] + ['Valorar mi casa'] if k == 'inmobiliaria' else [s[1] for s in d['services']]
    opts = ''.join(f'<label class="opt"><input type="radio" name="service" value="{escape(n)}" required{" checked" if i == 0 else ""}><span>{n}</span></label>' for i, n in enumerate(what))
    times = ['13:30', '14:30', '20:30', '21:30'] if k == 'restaurante' else ['10:00', '11:30', '13:00', '16:00', '17:30', '19:00']
    topts = ''.join(f'<label class="opt"><input type="radio" name="time" value="{t}" required{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, t in enumerate(times))
    preset = "<script>var q=new URLSearchParams(location.search).get('s');document.querySelectorAll('[name=service]').forEach(function(i){if(i.value===q)i.checked=true});</script>"
    return page_header(k, d, 'Reservar', 'Cuatro pasos y listo.') + f'''<section class="s"><div class="wrap" style="max-width:820px"><form class="panel" data-wizard novalidate><div class="prog"><i></i><i></i><i></i><i></i></div>
<div class="wstep"><h3>1. ¿Qué necesitas?</h3><div class="opts">{opts}</div></div>
<div class="wstep" hidden><h3>2. ¿Qué día?</h3><label>Día<select name="day" required></select></label></div>
<div class="wstep" hidden><h3>3. ¿A qué hora?</h3><div class="opts">{topts}</div></div>
<div class="wstep" hidden><h3>4. Tus datos</h3><p class="price" data-summary></p><div class="form"><label>Nombre<input name="name" required autocomplete="name"></label><label>Teléfono<input name="phone" type="tel" required autocomplete="tel"></label></div><p class="muted"><small>Demo: el mensaje llega a SahelProject, no se hace ninguna reserva.</small></p></div>
<div class="spread" style="margin-top:26px"><button class="btn ghost sm" type="button" data-back>Atrás</button><button class="btn" type="button" data-next>Siguiente</button></div></form></div></section>{preset}'''

def legal_page(k, d):
    return page_header(k, d, 'Aviso legal', 'Texto de ejemplo.') + f'<section class="s"><div class="wrap" style="max-width:780px"><h3>Titular</h3><p>{d["brand"]} es un negocio ficticio creado para mostrar un diseño web. En tu web irán aquí tu razón social, NIF y domicilio.</p><h3>Privacidad</h3><p>Los formularios de esta demo no guardan datos: solo abren WhatsApp con el texto que escribas. Tu web real incluirá la política de privacidad adaptada al RGPD.</p><h3>Servicios externos</h3><p>La página carga fotos de Unsplash, tipografías de Google Fonts y un mapa de Google.</p></div></section>'

def express_page(k, d):
    t = d['theme']
    css = ':root{' + ''.join(f'--{n}:{v};' for n, v in t.items()) + f"--fh:{d['fh']};--fb:{d['fb']}}}"
    ask = wa(f"Hola Sahel, quiero una web de una página (desde 450 €) como la demo de {d['brand']}.")
    book = wa(f"Hola, quiero información de {d['brand']}.")
    rows = ''.join(f'<li class="card" data-tilt data-rv><img src="{img(s[5], 200)}" alt="" loading="lazy"><span>{s[1]}</span><b class="price">{s[4]}</b></li>' for s in d['services'])
    hours = ''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in d['hours'])
    perks = ''.join(f'<div class="card" data-tilt data-rv><div class="body"><div class="ico">{i}</div><h3>{a}</h3><p class="muted">{b}</p></div></div>' for i, a, b in d['perks'])
    pics = ''.join(f'<div class="layer l{n}"><img src="{img(i, 700)}" alt=""></div>' for n, i in enumerate(d['hero'], 1))
    scene = f'<div class="scene" aria-hidden="true"><div class="stage">{pics}</div></div>'
    btns = f'<div class="row"><a class="btn" href="{book}" target="_blank" rel="noopener">Escribir por WhatsApp</a><a class="btn ghost" href="mailto:hola@sahelproject.es">Email</a></div>'
    return f'''<!doctype html>
<html lang="es" data-demo="{k}"{' class="upper"' if d['upper'] else ''}>
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(d['brand'])} · {d['sector']}</title>
<meta name="description" content="{escape(d['lead'])}"><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={d['font']}&display=swap">
<style>{css}</style>
<link rel="stylesheet" href="/demos/demo-x.css">
</head>
<body>
<div class="demobar"><a href="/demos/">← Todas las demos</a><span><b>Versión Express · 1 página · desde 450 € + IVA</b></span><a href="{url(k, '')}">Ver versión completa (1.490 €)</a><a class="get" href="{ask}" target="_blank" rel="noopener">Pedir esta →</a></div>
<header class="hd"><div class="wrap"><a class="logo" href="#inicio"><span class="mark">{d['icon']}</span>{escape(d['brand'])}</a><ul class="menu"><li><a href="#servicios">{d['svc_page']}</a></li><li><a href="#nosotros">Nosotros</a></li><li><a href="#contacto">Contacto</a></li></ul><button class="burger" type="button" aria-label="Menú" aria-expanded="false">☰</button></div></header>
<main class="x-{k}">
<section class="hero" id="inicio"><div class="hero-bg" style="background-image:url({img(d['hero'][0], 1800)})"></div><div class="wrap"><div><p class="kicker">{d['sector']}</p><h1>{d['title']}</h1><p class="lead">{d['lead']}</p>{btns}</div>{scene}</div></section>
<section class="s" id="servicios"><div class="wrap" style="max-width:760px">{head(d['svc_page'], d['svc_title'], '', True)}<ul class="xlist">{rows}</ul><p class="muted">Precios de ejemplo.</p></div></section>
<section class="s alt" id="nosotros"><div class="wrap">{head('Nosotros', 'Por qué elegirnos', d['about'][0], True)}<div class="grid four">{perks}</div></div></section>
<section class="s" id="contacto"><div class="wrap split" style="align-items:start"><div><h2>Horario y contacto</h2><ul class="hours">{hours}</ul><p>📍 {d['address']}<br>📞 <a href="tel:+34604904824">+34 604 904 824</a></p>{btns}</div><iframe class="map" title="Mapa" loading="lazy" src="https://maps.google.com/maps?q=Puerta%20del%20Sol%2C%20Madrid&hl=es&output=embed"></iframe></div></section>
</main>
<footer class="ft"><div class="wrap"><div class="legal" style="margin:0;border:0"><span>© 2026 {escape(d['brand'])} (negocio de ejemplo)</span><a href="{url(k, 'legal')}">Aviso legal y privacidad</a><a href="https://sahelproject.es" target="_blank" rel="noopener">Diseño web por SahelProject.es</a></div></div></footer>
<script src="/demos/demo-x.js" defer></script>
<script src="/demos/demo-kit.js" defer></script>
</body></html>
'''

def express_catalog():
    cards = ''.join(f'<a class="card" data-tilt data-rv href="/demos/{k}/express/" style="text-decoration:none"><div class="pic"><img src="{img(d['hero'][0])}" alt="" loading="lazy"></div><div class="body"><h3>{escape(d['brand'])}</h3><p class="muted">{d['sector']}</p><span class="price">desde 450 € + IVA</span></div></a>' for k, d in DEMOS.items())
    css = ':root{--bg:#090d16;--surface:#101624;--card:#131a2a;--text:#f8fafc;--muted:#94a3b8;--accent:#00d4ff;--on:#04121a;--line:#222c42;--radius:20px;--btn:99px;--fh:system-ui,sans-serif;--fb:system-ui,sans-serif}'
    ask = wa('Hola Sahel, quiero una web de una página (desde 450 €).')
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Webs de una página desde 450 € · SahelProject</title><meta name="robots" content="noindex"><style>{css}</style><link rel="stylesheet" href="/demos/demo-x.css"></head><body>
<header class="hd"><div class="wrap"><a class="logo" href="/demos/"><span class="mark">S</span>SahelProject</a><ul class="menu"><li><a href="/demos/">Webs completas</a></li></ul><button class="burger" type="button" aria-label="Menú" aria-expanded="false">☰</button></div></header>
<main><section class="s"><div class="wrap"><div class="head center"><p class="kicker">Express</p><h1>Webs de una página</h1><p class="muted">Desde 450 € + IVA · Entrega en 5–7 días · 15 días de soporte · 1 ronda de cambios. Elige tu estilo.</p></div><div class="grid">{cards}</div><p class="muted" style="text-align:center;margin-top:30px">Incluye contacto por WhatsApp y email, SEO básico y aviso RGPD. No incluye reserva por pasos, calculadora, asistente IA, dominio ni hosting. Negocios y precios de las demos son de ejemplo.</p><p style="text-align:center"><a class="btn" href="{ask}" target="_blank" rel="noopener">Quiero la mía</a></p></div></section></main>
<script src="/demos/demo-x.js" defer></script></body></html>'''

def pyme_catalog():
    page = express_catalog().replace('/express/"', '/pyme/"').replace('desde 450 € + IVA', 'desde 950 € + IVA')
    page = page.replace('Webs de una página desde 450 €', 'Webs corporativas desde 950 €').replace('<p class="kicker">Express</p><h1>Webs de una página</h1>', '<p class="kicker">Corporativa</p><h1>Webs de 5 páginas</h1>')
    page = page.replace('Entrega en 5–7 días · 15 días de soporte · 1 ronda de cambios', 'Entrega en 10–14 días · 30 días de soporte · 2 rondas de cambios')
    page = page.replace('Incluye contacto por WhatsApp y email, SEO básico y aviso RGPD. No incluye reserva', 'Incluye SEO técnico y contacto por WhatsApp y email. No incluye reserva')
    return page.replace(urllib.parse.quote('Hola Sahel, quiero una web de una página (desde 450 €).'), urllib.parse.quote('Hola Sahel, quiero una web corporativa (desde 950 €).'))

def catalog():
    cards = ''.join(f'<li><b>{escape(d["brand"])}</b> · {escape(d["sector"])}<br><a href="/demos/{k}/">Completa</a> · <a href="/demos/{k}/pyme/">5 páginas</a> · <a href="/demos/{k}/express/">1 página</a></li>' for k, d in DEMOS.items())
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Demos web para negocios locales</title><meta name="robots" content="noindex">
<style>body{{margin:0;font:17px/1.6 system-ui,sans-serif;background:#0b1220;color:#f4f7fb}}main{{max-width:760px;margin:0 auto;padding:48px 20px}}ul{{list-style:none;padding:0;display:grid;gap:14px}}li{{border:1px solid #2b3850;border-radius:14px;padding:16px 20px}}a{{color:#7cc4ff}}</style></head>
<body><main><h1>Demos web para negocios locales</h1><p>Seis sectores, tres versiones de cada uno. Negocios, precios y textos de ejemplo.</p><ul>{cards}</ul></main></body></html>
'''

def build_pyme():
    global PYME
    (OUT / 'pyme').mkdir(parents=True, exist_ok=True)
    (OUT / 'pyme' / 'index.html').write_text(pyme_catalog(), encoding='utf-8')
    PYME = True
    for k, d in DEMOS.items():
        ps = pages(k, d)
        out = {'': ('Inicio', home(k, d)), ps[1][0]: (d['svc_page'], services_page(k, d)), 'galeria': ('Galería', gallery_page(k, d)),
               'nosotros': ('Nosotros', about_page(k, d)), 'contacto': ('Contacto', contact_page(k, d)), 'legal': ('Aviso legal', legal_page(k, d))}
        for slug, (title, body) in out.items():
            folder = OUT / k / 'pyme' / slug
            folder.mkdir(parents=True, exist_ok=True)
            html = layout(k, d, slug, title, body).replace('Reservar ahora', 'Contactar').replace('>Reservar</a>', '>Consultar</a>')
            (folder / 'index.html').write_text(html, encoding='utf-8')
    PYME = False

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'index.html').write_text(catalog(), encoding='utf-8')
    (OUT / 'express').mkdir(parents=True, exist_ok=True)
    (OUT / 'express' / 'index.html').write_text(express_catalog(), encoding='utf-8')
    for k, d in DEMOS.items():
        ps = pages(k, d)
        out = {'': ('Inicio', home(k, d)), ps[1][0]: (d['svc_page'], services_page(k, d)), ps[2][0]: (ps[2][1], price_page(k, d)),
               'galeria': ('Galería', gallery_page(k, d)), 'nosotros': ('Nosotros', about_page(k, d)), 'contacto': ('Contacto', contact_page(k, d)),
               'reservar': ('Reservar', book_page(k, d)), 'legal': ('Aviso legal', legal_page(k, d))}
        for slug, (title, body) in out.items():
            folder = OUT / k / slug
            folder.mkdir(parents=True, exist_ok=True)
            (folder / 'index.html').write_text(layout(k, d, slug, title, body), encoding='utf-8')
        (OUT / k / 'express').mkdir(exist_ok=True)
        (OUT / k / 'express' / 'index.html').write_text(express_page(k, d), encoding='utf-8')
        print(k, len(out), 'pages + express')

if __name__ == '__main__':
    build()
    build_pyme()
