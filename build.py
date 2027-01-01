# Generates the demos of six trades in three plan levels (Básica, Negocio, Pro) into demos/<trade>/.
# Run: python3 scripts/build-demos.py   (in local-business-website-templates: python3 build.py)
# Words and prices: demos_data.py + demos_extra.py. Look: demos/sector.css. Behaviour: demos/sector.js.
# The two repositories carry the same copy of this file; SITE tells them apart.
import json, pathlib, re, urllib.parse
from html import escape as esc
from demos_data import DEMOS
from demos_extra import EXTRA, PHOTO, PHOTO_X, PLANS, PREMIUM
from demos_icons import ICONS

HERE = pathlib.Path(__file__).resolve().parent
SITE = (HERE.parent / 'public').is_dir() and HERE.name == 'scripts'
OUT = HERE.parent / 'public' / 'demos' if SITE else HERE / 'demos'
CHECK = f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS["check"]}</svg>'
SHARE_NAME = {'barberia': 'barbería', 'restaurante': 'restaurante', 'salon-belleza': 'salón de belleza', 'clinica-dental': 'clínica dental', 'gimnasio': 'gimnasio', 'inmobiliaria': 'inmobiliaria', 'photography': 'fotografía'}
SLUGS = {'restaurante': ('carta', 'menus', 'Grupos'), 'inmobiliaria': ('propiedades', 'hipoteca', 'Hipoteca'), 'gimnasio': ('servicios', 'precios', 'Cuotas')}


def ic(name):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

def src(i, w):
    return f'https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w={w}&q=72'

def pic(i, alt='', sizes='(max-width:700px) 92vw, 33vw', eager=False, cls=''):
    """Responsive photo: phones download a small file, computers a sharp one."""
    srcset = ', '.join(f'{src(i, w)} {w}w' for w in (480, 800, 1200, 1800))
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{src(i, 800)}" srcset="{esc(srcset)}" sizes="{sizes}" alt="{esc(alt)}" {load}{f" class={cls}" if cls else ""}>'.replace('?auto=format&fit', '?auto=format&amp;fit').replace('crop&w', 'crop&amp;w').replace('&q=72', '&amp;q=72')

def wa(text):
    return 'https://wa.me/34604904824?text=' + urllib.parse.quote(text)


class Demo:
    """One trade at one plan level."""

    def __init__(self, key, level):
        self.k, self.level, self.x = key, level, EXTRA[key]
        self.d = DEMOS[key] | {n: self.x[n] for n in ('hours',) if n in self.x}
        self.svc, self.extra, self.extra_name = SLUGS.get(key, ('servicios', 'precios', 'Precios'))
        self.services = [dict(cat=s[0], name=s[1], desc=s[2], num=s[3], label=s[4], pic=self.x['pics'][i], mins=self.x['mins'][i],
                              home=self.x['homes'][i] if 'homes' in self.x else None) for i, s in enumerate(self.d['services'])]
        self.plates = self.services + [dict(cat=c, name=n, desc=t, num=p, label=f'{p} €', pic=None, mins=0, home=None) for c, n, t, p in self.x.get('more', [])]
        self.pro = level == 'pro'
        self.ask_title = 'Preguntas frecuentes' if key == 'inmobiliaria' else 'Antes de venir'
        self.cta = self.x['cta'] if self.pro else 'Escríbenos' if level == 'pyme' else 'Escribir por WhatsApp'

    # ---- links and pages
    def pages(self):
        if self.level == 'express':
            return [('#servicios', self.d['svc_page']), ('#nosotros', 'Nosotros'), ('#contacto', 'Contacto')]
        p = [('', 'Inicio'), (self.svc, self.d['svc_page'])]
        if self.pro:
            p.append((self.extra, self.extra_name))
        return p + [('galeria', 'Galería'), ('nosotros', 'Nosotros'), ('contacto', 'Contacto')]

    def url(self, slug=''):
        base = f'/demos/{self.k}/' + ('' if self.pro else self.level + '/')
        if slug.startswith('#'):
            return slug
        return base + (slug + '/' if slug else '')

    def ask(self, text=''):
        """Where the shop's own main button leads at this level."""
        if self.pro:
            return self.url('reservar') + (f'?s={urllib.parse.quote(text)}' if text else ''), ''
        if self.level == 'pyme' and not text:
            return self.url('contacto'), ''
        return wa(f"Hola, me interesa: {text} ({self.d['brand']})." if text else f"Hola, quiero información de {self.d['brand']}."), ' target="_blank" rel="noopener"'

    def button(self, label='', text='', cls='btn'):
        href, out = self.ask(text)
        return f'<a class="{cls}" href="{href}"{out}>{label or self.cta}</a>'

    # ---- pieces
    def plan_bar(self):
        """Lets the shop owner compare the same business in each plan."""
        tabs = ''
        for lv in ('express', 'pyme', 'pro', 'premium'):
            if lv == 'premium' and (not SITE or self.k not in PREMIUM):
                continue
            href = f'/demos/premium/{self.k}/' if lv == 'premium' else f'/demos/{self.k}/' + ('' if lv == 'pro' else lv + '/')
            tabs += f'<a href="{href}"{" aria-current=true" if lv == self.level else ""}>{PLANS[lv]["name"]} <b>{PLANS[lv]["price"]}</b></a>'
        return f'<div class="planbar"><a class="back" href="/demos/" aria-label="Todas las demos">← <span>Demos</span></a><nav aria-label="Esta web en cada plan"><span class="lbl">Esta web en cada plan:</span>{tabs}</nav></div>'

    def brand(self, href):
        return f'<a class="logo" href="{href}"><span class="mark">{ic(self.x["icon"])}</span><span>{esc(self.d["brand"])}</span></a>'

    def header(self, slug):
        items = ''.join(f'<li><a href="{self.url(s)}"{" aria-current=page" if s == slug else ""}>{n}</a></li>' for s, n in self.pages())
        home = '#contenido' if self.level == 'express' else self.url()
        return f'<header class="hd"><div class="wrap">{self.brand(home)}<ul class="menu" id="menu">{items}</ul>{self.button(cls="btn sm hd-cta")}<button class="burger" type="button" aria-label="Menú" aria-expanded="false" aria-controls="menu">{ic("menu")}</button></div></header>'

    def head(self, title, sub='', link=''):
        return f'<div class="head" data-up><div><h2>{esc(title)}</h2>{f"<p>{esc(sub)}</p>" if sub else ""}</div>{link}</div>'

    def more(self, slug, label):
        return f'<a class="more" href="{self.url(slug)}">{label} {ic("arrow-right")}</a>'

    def quick(self):
        """Booking strip under the Pro hero. The estate agency gets a home search instead."""
        if self.k == 'inmobiliaria':
            beds = ''.join(f'<option value="{n}">{n} o más</option>' for n in (1, 2, 3, 4))
            tops = '<option value="">Sin límite</option>' + ''.join(f'<option value="{v}">{l}</option>' for v, l in ((1500, '1.500 €/mes'), (2500, '2.500 €/mes'), (800000, '800.000 €'), (1000000, '1.000.000 €'), (1200000, '1.200.000 €')))
            return f'<form class="quick" data-search action="{self.url(self.svc)}"><label>Operación<select name="op"><option>Venta</option><option>Alquiler</option></select></label><label>Habitaciones<select name="hab">{beds}</select></label><label>Precio máximo<select name="max">{tops}</select></label><button class="btn">{ic("search")} Ver viviendas</button></form>'
        names = [f'{n} personas' for n in (2, 3, 4, 5, 6)] + ['7 o más'] if self.k == 'restaurante' else [s['name'] for s in self.services]
        label = 'Comensales' if self.k == 'restaurante' else 'Qué necesitas'
        opts = ''.join(f'<option>{esc(n)}</option>' for n in names)
        return f'<form class="quick" data-quick action="{self.url("reservar")}"><label>{label}<select name="s">{opts}</select></label><label>Día<select name="d"></select></label><label>Hora<select name="h"></select></label><button class="btn">{self.x["cta"]}</button></form>'

    def hero(self):
        d, x = self.d, self.x
        second = f'<a class="btn ghost" href="{self.url("#servicios" if self.level == "express" else self.svc)}">Ver {d["svc_page"].lower()}</a>'
        copy = f'<div class="hero-copy"><p class="status" data-status><i></i><span>{d["sector"]}</span></p><h1>{esc(d["title"])}</h1><p class="lead">{esc(d["lead"])}</p><div class="row">{self.button()}{second}</div></div>'
        big = '100vw' if x['hero'] in ('full', 'center', 'frame') else '(max-width:900px) 100vw, 52vw'
        media = f'<div class="hero-media">{pic(x["hero_pic"], "", big, True)}</div>'
        if x['hero'] == 'arch':
            media = f'<div class="hero-media">{pic(x["hero_pic"], "", "(max-width:900px) 80vw, 40vw", True)}<div class="inset">{pic(x["hero_pic2"], "", "220px", True)}</div></div>'
        if x['hero'] == 'soft':
            visit = ''.join(f'<li>{ic("check")}{v}</li>' for v in x['visit'])
            media = f'<div class="hero-media">{pic(x["hero_pic"], "", big, True)}<div class="note"><b>Tu primera visita</b><ul>{visit}</ul></div></div>'
        quick = f'<div class="wrap quick-wrap">{self.quick()}</div>' if self.pro else ''
        return f'<section class="hero h-{x["hero"]}{" has-quick" if self.pro else ""}"><div class="wrap">{copy}{media}</div></section>{quick}'

    def facts(self):
        items = ''.join(f'<li>{ic(i)}{esc(t)}</li>' for i, t in self.x['facts'])
        return f'<div class="facts"><ul class="wrap">{items}</ul></div>'

    def item(self, s):
        """One service, drawn the way its trade shows things."""
        kind, name, act = self.x['svc'], esc(s['name']), 'Reservar' if self.pro else 'Consultar'
        data = f'data-cat="{s["cat"]}"'
        if kind == 'homes':
            b, t, m, z = s['home']
            facts = f'<ul class="meta"><li>{ic("bed-double")}{b} hab.</li><li>{ic("bath")}{t}</li><li>{ic("maximize-2")}{m} m²</li></ul>'
            btn = self.button('Pedir visita' if self.pro else 'Consultar', 'Visita: ' + s['name'] if self.pro else s['name'], 'more')
            return f'<article class="home" {data} data-beds="{b}" data-price="{s["num"]}" data-up><button class="ph-btn" type="button" data-zoom="{s["pic"]}" data-title="{name}" data-text="{esc(s["desc"])} {s["label"]}">{pic(s["pic"], s["name"])}<span class="tag">{s["cat"]}</span></button><div class="spread"><b class="price">{s["label"]}</b><span class="muted">{z}</span></div><h3>{name}</h3>{facts}{btn}</article>'
        if kind == 'tiles':
            return f'<article class="tile" {data} data-up>{pic(s["pic"], s["name"])}<div><h3>{name}</h3><p>{esc(s["desc"])}</p><div class="spread"><b class="price">{s["label"]}</b>{self.button(act, s["name"], "more")}</div></div></article>'
        if kind == 'tall':
            return f'<article class="tall" {data} data-up><div class="frame">{pic(s["pic"], s["name"])}</div><div class="spread"><h3>{name}</h3><b class="price">{s["label"]}</b></div><p>{esc(s["desc"])}</p>{self.button(act, s["name"], "more")}</article>'
        if kind == 'rows':
            return f'<article class="rowitem" {data} data-up>{pic(s["pic"], s["name"], "120px")}<div><h3>{name}</h3><p>{esc(s["desc"])}</p></div><b class="price">{s["label"]}</b>{self.button(act, s["name"], "more")}</article>'
        mins = f'<small>{s["mins"]} min</small>' if s['mins'] else ''
        return f'<li {data}><div class="line"><h3>{name}</h3><i></i><b class="price">{s["label"]}</b></div><p>{esc(s["desc"])} {mins}</p></li>'

    def offer(self, full=False):
        """Services block: short on the home page, complete on its own page."""
        kind = self.x['svc']
        if kind == 'board':
            lis = ''.join(self.item(s) for s in self.services)
            return f'<div class="board-wrap"><div class="board-pic" data-up>{pic(self.x["gallery"][3], "", "(max-width:900px) 92vw, 42vw")}</div><ul class="board" data-list>{lis}</ul></div>'
        if kind == 'carta':
            plates = self.plates if full or self.level != 'express' else self.services
            cats = list(dict.fromkeys(s['cat'] for s in plates))
            cols = ''.join(f'<section data-cat="{c}"><h3 class="cat">{c}</h3><ul class="board">{"".join(self.item(s).replace("<h3>", "<h4>").replace("</h3>", "</h4>") for s in plates if s["cat"] == c)}</ul></section>' for c in cats)
            return f'<div class="paper" data-list data-up>{cols}<p class="fine">Carta y precios de ejemplo. Pregunta por los alérgenos.</p></div>'
        few = self.services if full or self.level == 'express' or kind == 'rows' else self.services[:3]
        return f'<div class="items i-{kind}" data-list>{"".join(self.item(s) for s in few)}</div>'

    def about(self, link=''):
        a, b = self.x['about_pics']
        return f'<div class="about"><div class="duo" data-up>{pic(a, "Foto de ejemplo", "(max-width:900px) 70vw, 32vw")}{pic(b, "Foto de ejemplo", "(max-width:900px) 45vw, 20vw")}</div><div data-up><h2>{esc(self.x["about_title"])}</h2><p>{self.d["about"][0]}</p><p>{self.d["about"][1]}</p>{link}</div></div>'

    def why(self):
        return '<ul class="why">' + ''.join(f'<li data-up>{ic(i)}<h3>{esc(t)}</h3><p>{esc(p)}</p></li>' for i, t, p in self.x['why']) + '</ul>'

    def mosaic(self, n):
        g, alt = self.x['gallery'][:n], self.x['gallery_alt']
        return f'<div class="mosaic m{n}">' + ''.join(f'<button type="button" data-zoom="{i}" data-title="{alt[j]}">{pic(i, alt[j], "(max-width:700px) 50vw, 33vw")}<span>{alt[j]}</span></button>' for j, i in enumerate(g)) + '</div>'

    def faq(self):
        return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in self.d['faq']) + '</div>'

    def visit(self):
        d = self.d
        hours = ''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in d['hours'])
        q = urllib.parse.quote('Puerta del Sol, Madrid')
        return f'''<div class="visit"><div><p class="status" data-status><i></i><span>Horario de ejemplo</span></p><ul class="hours">{hours}</ul><p class="where">{ic("map-pin")}<span>{d["address"]}</span></p><p class="where">{ic("phone")}<a href="tel:+34604904824">+34 604 904 824</a></p></div><div class="map" data-map="https://maps.google.com/maps?q={q}&amp;hl=es&amp;output=embed"><button class="btn ghost" type="button">{ic("map-pin")} Ver el mapa</button><small>Se carga desde Google Maps al pulsar.</small></div></div>'''

    def timetable(self):
        rows = ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td data-day="{n}">{c}</td>' for n, c in enumerate(r[1:], 1)) + '</tr>' for r in self.d['timetable'])
        heads = ''.join(f'<th scope="col" data-day="{n}">{t}</th>' for n, t in enumerate(('Lun', 'Mar', 'Mié', 'Jue', 'Vie'), 1))
        return f'<div class="table" data-up tabindex="0" role="region" aria-label="Horario de clases"><table data-timetable><thead><tr><th scope="col">Hora</th>{heads}</tr></thead><tbody>{rows}</tbody></table></div>'

    def plans(self):
        return '<div class="plans">' + ''.join(f'<article class="plan{" hot" if hot else ""}" data-up><h3>{n}</h3><p class="big">{p} €<small>/mes</small></p><ul>{"".join(f"<li>{CHECK}{i}</li>" for i in items)}</ul>{self.button("Empezar", cls="btn" if hot else "btn ghost")}</article>' for n, p, items, hot in self.d['plans']) + '</div>'

    def calc(self):
        x, aside = self.x, '<aside class="total" aria-live="polite"><span>Total estimado</span><output>0 €</output><p data-note></p><button class="btn" type="button">Enviar por WhatsApp</button><small>Orientativo. El precio final se confirma contigo.</small></aside>'
        if self.k == 'inmobiliaria':
            def rng(n, label, a, b, step, v):
                return f'<label><span>{label}<b data-v="{n}"></b></span><input type="range" name="{n}" min="{a}" max="{b}" step="{step}" value="{v}"></label>'
            fields = rng('price', 'Precio de la vivienda', 100000, 2000000, 10000, 450000) + rng('down', 'Entrada', 10, 60, 5, 20) + rng('years', 'Plazo', 5, 30, 1, 25) + rng('rate', 'Interés anual', 1, 7, 0.1, 3)
            side = aside.replace('Total estimado', 'Cuota estimada').replace('Enviar por WhatsApp', 'Pedir asesoramiento').replace('Orientativo. El precio final se confirma contigo.', 'Simulación sin gastos ni impuestos. No es una oferta de préstamo.')
            return f'<div class="calc" data-mortgage><div class="ranges">{fields}</div>{side}</div>'
        if self.k == 'restaurante':
            opts = ''.join(f'<label class="opt"><input type="radio" name="menu" value="{p}" data-name="{n}"{" checked" if i == 0 else ""}><span>{n}<small>{t}</small></span><b>{p} €</b></label>' for i, (n, p, t) in enumerate(self.d['menus']))
            return f'<div class="calc" data-calc><div class="ranges"><div class="opts">{opts}</div><label><span>Personas<b data-n>8</b></span><input type="range" min="6" max="60" value="8" data-people></label></div>{aside}</div>'
        opts = ''.join(f'<label class="opt"><input type="checkbox" value="{s["num"]}" data-min="{s["mins"]}" data-name="{esc(s["name"])}"{" checked" if i == 0 else ""}><span>{esc(s["name"])}<small>{s["mins"]} min</small></span><b>{s["label"]}</b></label>' for i, s in enumerate(x for x in self.services if x['num']))
        return f'<div class="calc" data-calc data-months="{self.d.get("months", 0)}"><div class="opts">{opts}</div>{aside}</div>'

    def closing(self):
        t, p = self.x['end']
        return f'<section class="end"><div class="end-pic">{pic(self.x["wide"], "", "100vw")}</div><div class="wrap"><h2>{esc(t)}</h2><p>{esc(p if self.pro else "Escríbenos por WhatsApp y te respondemos en horario de apertura.")}</p>{self.button()}</div></section>'

    def sahel(self):
        """After the demo ends, Sahel Project speaks: what this plan includes and what the next one adds."""
        p = PLANS[self.level]
        nxt, why = p['next']
        give = ''.join(f'<li>{ic("check")}{g}</li>' for g in p['gives'] + [f'{p["rounds"]} y {p["support"]}'])
        ask = wa(f'Hola Sahel, he visto la demo {p["name"]} de {SHARE_NAME[self.k]} y quiero una web así para mi negocio.')
        if nxt == 'premium' and (not SITE or self.k not in PREMIUM):
            up = f'<div class="next"><p>{why} Aún no hay una de tu sector, pero puedes ver cómo funciona en otros.</p><a href="https://sahelproject.es/demos/premium/">Ver demos Premium, desde {PLANS["premium"]["price"]} {ic("arrow-right")}</a></div>'
        else:
            href = f'/demos/premium/{self.k}/' if nxt == 'premium' else f'/demos/{self.k}/' + ('' if nxt == 'pro' else nxt + '/')
            up = f'<div class="next"><p>{why}</p><a href="{href}">Ver la demo {PLANS[nxt]["name"]}, desde {PLANS[nxt]["price"]} {ic("arrow-right")}</a></div>'
        return f'<section class="sahel" aria-label="Sobre este plan de Sahel Project"><div class="wrap"><div><p class="by">Hasta aquí, la demo. Te habla Sahel Project</p><h2>Una web así para tu negocio, desde {p["price"]}</h2><p>Plan {p["name"]}, {p["size"]}. Precio sin IVA (21 %). Entrega en {p["time"]} desde que tengo tus textos y fotos.</p><div class="row"><a class="btn" href="{ask}" target="_blank" rel="noopener">Quiero una así</a><a class="btn ghost" href="https://sahelproject.es/#tu-nombre">Verla con el nombre de mi negocio</a></div><p class="safe">{ic("shield-check")}<span>Pagas el 50 % al empezar y el 50 % a la entrega. Si el diseño inicial no te convence y no lo has aprobado, te devuelvo el anticipo.</span></p></div><div><ul class="gives">{give}</ul>{up}</div></div></section>'

    def footer(self):
        d = self.d
        legal = self.url('legal') if self.level != 'express' else f'/demos/{self.k}/legal/'
        links = '' if self.level == 'express' else '<ul>' + ''.join(f'<li><a href="{self.url(s)}">{n}</a></li>' for s, n in self.pages()) + '</ul>'
        hours = ''.join(f'<li>{a}: {b}</li>' for a, b in d['hours'])
        return f'<footer class="ft"><div class="wrap"><div class="cols"><div>{self.brand("#contenido" if self.level == "express" else self.url())}<p>{esc(d["lead"])}</p></div>{links}<ul><li>{d["address"]}</li>{hours}</ul></div><div class="legal"><span>© 2027 {esc(d["brand"])} (negocio de ejemplo)</span><a href="{legal}">Aviso legal y privacidad</a><a href="https://sahelproject.es">Diseño web: Sahel Project</a></div></div></footer>'

    def layout(self, slug, title, body, sales=True):
        d, t = self.d, self.d['theme']
        css = ':root{' + ''.join(f'--{n}:{v};' for n, v in t.items()) + f"--fh:{d['fh']};--fb:{d['fb']}}}"
        name = f"{title} · {d['brand']}" if slug else f"{d['brand']} · {d['sector']}"
        names = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
        clock = lambda h: f'{int(h):02d}:{int(h % 1 * 60):02d}'
        ld = {'@context': 'https://schema.org', '@type': 'LocalBusiness', 'name': d['brand'], 'description': d['lead'], 'address': d['address'],
              'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': names[day], 'opens': clock(a), 'closes': clock(b)} for day, spans in sorted(self.x['open'].items()) for a, b in spans]}
        # Visitors send the demo home page to other people, so it needs its own link preview.
        share = '' if slug or not self.pro or not SITE else f'<meta property="og:type" content="website"><meta property="og:site_name" content="Sahel Project"><meta property="og:title" content="Así podría verse tu web · Demo de {SHARE_NAME[self.k]}"><meta property="og:description" content="Demo con datos de ejemplo, no es un cliente real. Ponle el nombre de tu negocio en sahelproject.es."><meta property="og:image" content="https://sahelproject.es/images/og/{self.k}-es.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
        light = self.k in ('salon-belleza', 'clinica-dental', 'inmobiliaria', 'photography')
        return f'''<!doctype html>
<html lang="es" data-demo="{self.k}" data-level="{self.level}" data-slot="{self.x['slot']}" data-open='{json.dumps(self.x['open'])}' class="{'light' if light else 'dark'}{' upper' if d['upper'] else ''}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(name)}</title>
<meta name="description" content="{esc(d['lead'])}">
<meta name="robots" content="noindex">{share}<meta name="theme-color" content="{t['bg']}">
<link rel="preconnect" href="https://images.unsplash.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={d['font'].replace('&', '&amp;')}&amp;display=swap">
<style>{css}</style>
<link rel="stylesheet" href="/demos/sector.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
{self.plan_bar()}
{self.header(slug)}
<main id="contenido">
{body}
</main>
{self.footer()}
{self.sahel() if sales else ''}
<script src="/demos/sector.js" defer></script>
<script src="/demos/demo-kit.js" defer></script>
</body></html>
'''

    def sec(self, inner, cls='', id=''):
        return f'<section class="s {cls}"{f" id={id}" if id else ""}><div class="wrap">{inner}</div></section>'

    # ---- pages
    def home(self):
        d, x = self.d, self.x
        top = self.hero() + self.facts()
        all_link = self.more(self.svc, 'Ver ' + ('la carta' if self.k == 'restaurante' else 'todo')) if self.level != 'express' else ''
        svc = self.sec(self.head(d['svc_title'], '', all_link) + self.offer(), '', 'servicios')
        why = self.sec(self.head(x['why_title']) + self.why(), 'alt')
        if self.level == 'express':
            return (top + svc + self.sec(self.about(), 'alt', 'nosotros') + self.sec(self.mosaic(5)) + self.sec(self.head('Dónde y cuándo') + self.visit(), '', 'contacto') + self.closing())
        gal = self.sec(self.head(x['gallery_title'], '', self.more('galeria', 'Ver la galería')) + self.mosaic(5))
        about = self.sec(self.about(self.more('nosotros', 'Conócenos')), 'alt')
        ask = self.sec(f'<div class="two"><div>{self.head(self.ask_title)}{self.faq()}</div><div>{self.head("Dónde y cuándo")}{self.visit()}</div></div>')
        if self.level == 'pyme':
            return top + svc + about + gal + why + ask + self.closing()
        tool = self.sec(self.head(x['calc_title'], x['calc_sub'], self.more(self.extra, 'Abrir ' + self.extra_name.lower()) if self.k in ('gimnasio', 'inmobiliaria') else '') + self.calc(), 'alt')
        if self.k == 'gimnasio':
            tool = self.sec(self.head('Las clases de esta semana', 'La columna marcada es hoy.') + self.timetable(), 'alt') + self.sec(self.head('Elige tu cuota', 'Sin permanencia. Precios de ejemplo.') + self.plans())
            return top + svc + tool + self.sec(self.about(self.more('nosotros', 'Conócenos')), 'alt') + gal + ask + self.closing()
        return top + svc + tool + self.sec(self.head(x['why_title']) + self.why()) + gal.replace('class="s "', 'class="s alt"') + ask + self.closing()

    def page_head(self, title, sub, photo):
        return f'<section class="ph"><div class="wrap"><div><p class="crumb"><a href="{self.url()}">Inicio</a> / {title}</p><h1>{esc(title)}</h1><p class="lead">{esc(sub)}</p></div><div class="ph-pic">{pic(photo, "", "(max-width:900px) 92vw, 44vw", True)}</div></div></section>'

    def chips(self, cats):
        return '<div class="chips" data-filters role="group" aria-label="Filtrar"><button type="button" data-f="*" aria-pressed="true">Todo</button>' + ''.join(f'<button type="button" data-f="{c}" aria-pressed="false">{c}</button>' for c in cats) + '</div>'

    def services_page(self):
        cats = list(dict.fromkeys(s['cat'] for s in self.plates))
        found = '<p class="muted" data-found role="status"></p>' if self.k == 'inmobiliaria' else ''
        body = self.page_head(self.d['svc_title'], self.d['lead'], self.x['gallery'][1]) + self.sec(self.chips(cats) + found + self.offer(True))
        if self.k == 'gimnasio':
            body += self.sec(self.head('Las clases de esta semana', 'La columna marcada es hoy.') + self.timetable(), 'alt')
        return body + self.closing()

    def extra_page(self):
        x = self.x
        body = self.page_head(x['calc_title'] if self.k != 'gimnasio' else 'Cuotas', x['calc_sub'] if self.k != 'gimnasio' else 'Tres opciones y sin permanencia. Precios de ejemplo.', x['gallery'][2])
        if self.k == 'gimnasio':
            return body + self.sec(self.plans()) + self.sec(self.head(x['calc_title'], x['calc_sub']) + self.calc(), 'alt') + self.closing()
        return body + self.sec(self.calc()) + self.sec(self.head(self.ask_title) + self.faq(), 'alt narrow') + self.closing()

    def gallery_page(self):
        return self.page_head('Galería', 'Fotos de ejemplo. En tu web van las de tu negocio.', self.x['gallery'][4]) + self.sec(self.mosaic(9)) + self.closing()

    def about_page(self):
        review = '<li><span class="stars">' + ic('star') * 5 + '</span><p>Aquí va el texto de una reseña real de tu ficha de Google.</p><small>Nombre del cliente</small></li>'
        return (self.page_head('Nosotros', self.d['sector'], self.x['wide']) + self.sec(self.about()) + self.sec(self.head(self.x['why_title']) + self.why(), 'alt')
                + self.sec(self.head('Tus reseñas de Google, aquí', 'En tu web mostramos solo opiniones verdaderas de tus clientes. Este es el espacio donde irán.') + f'<ul class="reviews">{review * 3}</ul>') + self.closing())

    def contact_page(self):
        form = '<form class="form" data-contact><h2>Escríbenos</h2><label>Nombre<input name="Nombre" required autocomplete="name"></label><label>Teléfono<input name="Teléfono" type="tel" required autocomplete="tel"></label><label>Mensaje<textarea name="Mensaje" rows="5" required></textarea></label><button class="btn">Enviar por WhatsApp</button><small>Demo: el mensaje llega a Sahel Project.</small></form>'
        return self.page_head('Contacto', 'Escríbenos, llámanos o ven a vernos.', self.x['gallery'][0]) + self.sec(f'<div class="two">{form}<div>{self.visit()}</div></div>') + self.sec(self.head(self.ask_title) + self.faq(), 'alt narrow')

    def book_page(self):
        k, d = self.k, self.d
        if k == 'restaurante':
            what, q = [(f'{n} personas', '') for n in (2, 3, 4, 5, 6)] + [('7 o más', 'Te proponemos un menú cerrado')], '¿Cuántos seréis?'
        elif k == 'inmobiliaria':
            what, q = [('Visita: ' + s['name'], f'{s["home"][3]} · {s["label"]}') for s in self.services] + [('Valorar mi casa', 'Para vender o alquilar')], '¿Qué quieres ver?'
        else:
            what, q = [(s['name'], f'{s["mins"]} min · {s["label"]}') for s in self.services], '¿Qué necesitas?'
        opts = ''.join(f'<label class="opt"><input type="radio" name="service" value="{esc(n)}"{" checked" if i == 0 else ""}><span>{esc(n)}<small>{esc(t)}</small></span></label>' for i, (n, t) in enumerate(what))
        return f'''<section class="s book"><div class="wrap"><div class="book-head"><p class="crumb"><a href="{self.url()}">Inicio</a> / Reservar</p><h1>{esc(self.x["book_title"])}</h1></div><div class="book-grid"><form data-wizard novalidate>
<ol class="prog" aria-hidden="true"><li>{'Mesa' if k == 'restaurante' else 'Visita' if k == 'inmobiliaria' else 'Servicio'}</li><li>Día</li><li>Hora</li><li>Datos</li></ol>
<fieldset class="wstep"><legend>{q}</legend><div class="opts">{opts}</div></fieldset>
<fieldset class="wstep" hidden><legend>¿Qué día te viene bien?</legend><div class="days" data-days></div></fieldset>
<fieldset class="wstep" hidden><legend>¿A qué hora?</legend><div data-times></div></fieldset>
<fieldset class="wstep" hidden><legend>¿A nombre de quién?</legend><div class="form"><label>Nombre<input name="name" required autocomplete="name"></label><label>Teléfono<input name="phone" type="tel" required autocomplete="tel" pattern="[0-9 +]{{9,}}"></label></div><p class="fine">Demo: no se guarda nada ni se hace una reserva real.</p></fieldset>
<div class="wdone" hidden tabindex="-1"><h2>{ic("check")} Listo</h2><p>En tu web, tu cliente envía este mensaje y tú solo confirmas.</p><div class="row"><button class="btn" type="button" data-ics>{ic("calendar-days")} Añadir al calendario</button><button class="btn ghost" type="button" data-again>Hacer otra prueba</button></div></div>
<div class="wnav"><button class="btn ghost" type="button" data-back>Atrás</button><button class="btn" type="button" data-next>Siguiente</button></div></form>
<aside class="phone" aria-live="polite"><p>Así te llega a ti, el negocio:</p><div class="chat"><b>{ic("message-circle")} Nueva reserva</b><div class="bubble"></div></div></aside></div></div></section>'''

    def legal_page(self):
        return self.sec(f'<h1>Aviso legal</h1><h2>Titular</h2><p>{esc(self.d["brand"])} es un negocio ficticio creado para mostrar un diseño web. En tu web irán aquí tu razón social, NIF y domicilio.</p><h2>Privacidad</h2><p>Los formularios de esta demo no guardan datos: solo abren WhatsApp con el texto que escribas. Tu web real incluirá la política de privacidad adaptada al RGPD.</p><h2>Servicios externos</h2><p>La página carga fotos de Unsplash y tipografías de Google Fonts. El mapa de Google solo se carga si pulsas «Ver el mapa».</p><p>Iconos: Lucide, licencia ISC.</p>', 'narrow legalpage')

    def build(self):
        root = OUT / self.k if self.pro else OUT / self.k / self.level
        if self.level == 'express':
            out = {'': ('Inicio', self.home())}
        else:
            out = {'': ('Inicio', self.home()), self.svc: (self.d['svc_page'], self.services_page()), 'galeria': ('Galería', self.gallery_page()),
                   'nosotros': ('Nosotros', self.about_page()), 'contacto': ('Contacto', self.contact_page()), 'legal': ('Aviso legal', self.legal_page())}
            if self.pro:
                out[self.extra] = (self.extra_name, self.extra_page())
                out['reservar'] = ('Reservar', self.book_page())
        for slug, (title, body) in out.items():
            folder = root / slug
            folder.mkdir(parents=True, exist_ok=True)
            (folder / 'index.html').write_text(self.layout(slug, title, body, slug not in ('legal', 'reservar')), encoding='utf-8')
        return len(out)


class Photo(Demo):
    """One-page portfolio. The pictures are the product, so they open the page and fill it."""

    def __init__(self):
        self.k, self.level, self.d, self.x = 'photography', 'express', PHOTO, PHOTO_X
        self.services = [dict(cat=s[0], name=s[1], desc=s[2], label=s[4], mins=m) for s, m in zip(PHOTO['services'], PHOTO_X['mins'])]
        self.pro, self.cta, self.ask_title = False, PHOTO_X['cta'], 'Antes de la sesión'

    def pages(self):
        return [('#trabajos', 'Trabajos'), ('#sesiones', 'Sesiones y precios'), ('#contacto', 'Contacto')]

    def url(self, slug=''):
        return slug if slug.startswith('#') else '/demos/photography/' + (slug + '/' if slug else '')

    def plan_bar(self):
        p = PLANS['express']
        return f'<div class="planbar"><a class="back" href="/demos/" aria-label="Todas las demos">← <span>Demos</span></a><nav><a href="#plan" aria-current="true">{p["name"]}, {p["size"]} <b>{p["price"]}</b></a></nav></div>'

    def sahel(self):
        block = super().sahel().replace('<section class="sahel"', '<section class="sahel" id="plan"')
        return block.replace('/demos/photography/pyme/', '/demos/#pyme').replace('Ver la demo Negocio', 'Ver las demos Negocio').replace('sahelproject.es/#tu-nombre">Verla con el nombre de mi negocio', 'sahelproject.es/#revision-gratis">Pedir una revisión gratis de mi web')

    def home(self):
        d, x = self.d, self.x
        strip = ''.join(f'<li>{pic(i, t, "(max-width:700px) 70vw, 30vw", n < 3)}</li>' for n, (i, t) in enumerate(x['strip']))
        works = ''.join(f'<button type="button" data-cat="{c}" data-zoom="{i}" data-title="{t}"{" class=tallpic" if tall else ""}>{pic(i, t)}<span>{t}</span></button>' for c, i, t, tall in x['works'])
        cats = list(dict.fromkeys(w[0] for w in x['works']))
        steps = ''.join(f'<li data-up><b>{n}</b><h3>{t}</h3><p>{p}</p></li>' for n, (t, p) in enumerate(x['steps'], 1))
        board = ''.join(self.item(s) for s in self.services)
        return (f'<section class="film"><div class="wrap"><h1>{d["title"]}</h1><div><p class="lead">{d["lead"]}</p><div class="row">{self.button()}<a class="btn ghost" href="#trabajos">Ver trabajos</a></div></div></div><ul class="strip" tabindex="0" aria-label="Fotos de ejemplo">{strip}</ul></section>'
                + self.sec(self.head('Trabajos', 'Fotos de ejemplo. En tu web van las tuyas.') + self.chips(cats) + f'<div class="works">{works}</div>', '', 'trabajos')
                + self.sec(f'<div class="two"><div><h2>Sesiones y precios</h2><p class="muted" style="margin:14px 0 26px">Precios de ejemplo. Dime qué necesitas y te paso uno cerrado.</p>{self.button("Pedir presupuesto")}</div><ul class="board">{board}</ul></div>', 'alt', 'sesiones')
                + self.sec(self.head('Cómo va una sesión') + f'<ol class="steps">{steps}</ol>')
                + self.sec(f'<div class="two"><div>{self.head(self.ask_title)}{self.faq()}</div><div>{self.head("Dónde y cuándo")}{self.visit()}</div></div>', 'alt', 'visita').replace('id=visita', 'id="contacto" data-half')
                + self.closing())

    def build(self):
        for slug, title, body in (('', 'Inicio', self.home()), ('legal', 'Aviso legal', self.legal_page())):
            folder = OUT / self.k / slug
            folder.mkdir(parents=True, exist_ok=True)
            html = self.layout(slug, title, body, not slug)
            if slug:  # the menu points to sections of the home page
                html = re.sub(r'href="#(trabajos|sesiones|contacto|plan)"', r'href="/demos/photography/#\1"', html)
            (folder / 'index.html').write_text(html, encoding='utf-8')
        return 2


def go(level):
    """/demos/express/ and /demos/pyme/ open the one catalogue with that plan selected."""
    to = f'/demos/#{level}'
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Demos del plan {PLANS[level]["name"]}</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={to}"></head><body><h1>Demos del plan {PLANS[level]["name"]}</h1><p><a href="{to}">Ver las demos</a></p></body></html>\n'

def catalog():
    """Plain index for the templates repository. The site has its own: scripts/build-catalog.py."""
    cards = ''.join(f'<li><b>{esc(d["brand"])}</b> · {esc(d["sector"])}<br><a href="/demos/{k}/">Pro</a> · <a href="/demos/{k}/pyme/">Negocio, 5 páginas</a> · <a href="/demos/{k}/express/">Básica, 1 página</a></li>' for k, d in DEMOS.items())
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Demos web para negocios locales</title><meta name="robots" content="noindex">
<style>body{{margin:0;font:17px/1.6 system-ui,sans-serif;background:#0b1220;color:#f4f7fb}}main{{max-width:760px;margin:0 auto;padding:48px 20px}}ul{{list-style:none;padding:0;display:grid;gap:14px}}li{{border:1px solid #2b3850;border-radius:14px;padding:16px 20px}}a{{color:#7cc4ff}}</style></head>
<body><main><h1>Demos web para negocios locales</h1><p>Seis sectores, tres versiones de cada uno. Negocios, precios y textos de ejemplo.</p><ul>{cards}</ul></main></body></html>
'''

if __name__ == '__main__':
    for key in DEMOS:
        print(key, {lv: Demo(key, lv).build() for lv in ('express', 'pyme', 'pro')})
    if SITE:
        print('photography', Photo().build())
        for lv in ('express', 'pyme'):
            (OUT / lv).mkdir(exist_ok=True)
            (OUT / lv / 'index.html').write_text(go(lv), encoding='utf-8')
    else:
        (OUT / 'index.html').write_text(catalog(), encoding='utf-8')
