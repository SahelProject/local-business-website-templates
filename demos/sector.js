// Behaviour of the six trade demos. No libraries. Forms only open WhatsApp (demo).
// Preview with the visitor's business name: /demos/<trade>/?negocio=Name
(function () {
  var wanted = (new URLSearchParams(location.search).get('negocio') || '').replace(/[^\p{L}\p{N} .,&'’·+-]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 40);
  var key = location.pathname.split('/')[2];
  var sample = { barberia: 'Barbería Ejemplo', 'salon-belleza': 'Bella Salón', 'clinica-dental': 'Dentia Premium', restaurante: 'Brasa & Olivo', gimnasio: 'Gimnasio Premium', inmobiliaria: 'Moderna Inmobiliaria' }[key];
  if (!wanted || !sample || location.pathname.indexOf('/legal/') > -1) return;
  var swap = function (s) { return s.split(sample).join(wanted); };
  document.title = swap(document.title);
  var walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), node;
  while ((node = walk.nextNode())) if (node.nodeValue.indexOf(sample) > -1 && !/^(SCRIPT|STYLE)$/.test(node.parentNode.nodeName)) node.nodeValue = swap(node.nodeValue);
  document.querySelectorAll('a[href]').forEach(function (a) {
    var u = new URL(a.href);
    if (u.host === 'wa.me' && u.searchParams.get('text')) a.href = u.origin + u.pathname + '?text=' + encodeURIComponent(swap(u.searchParams.get('text')));
    else if (u.origin === location.origin && u.pathname !== location.pathname && u.pathname.indexOf('/demos/' + key + '/') === 0) { u.searchParams.set('negocio', wanted); a.href = u.href; }
  });
  document.querySelectorAll('form[action]').forEach(function (f) { var i = document.createElement('input'); i.type = 'hidden'; i.name = 'negocio'; i.value = wanted; f.append(i); });
  // demo-kit.js shows this label in the bottom bar, where it stays visible
  document.documentElement.dataset.preview = wanted;
})();
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var root = document.documentElement, open = JSON.parse(root.dataset.open || '{}'), step = +root.dataset.slot || 30;
  var params = new URLSearchParams(location.search);
  function send(msg) { window.open('https://wa.me/34604904824?text=' + encodeURIComponent('Prueba de la demo "' + document.title + '":\n' + msg), '_blank', 'noopener'); }
  function eur(n) { return n.toLocaleString('es-ES', { maximumFractionDigits: 0, useGrouping: true }) + ' €'; }
  function clock(h) { return String(Math.floor(h)).padStart(2, '0') + ':' + String(Math.round(h % 1 * 60)).padStart(2, '0'); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }

  // Menu
  var burger = $('.burger'), menu = $('.menu');
  function toggle(on) { menu.classList.toggle('open', on); burger.setAttribute('aria-expanded', menu.classList.contains('open')); }
  burger.addEventListener('click', function () { toggle(); });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) toggle(false); });
  addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) { toggle(false); burger.focus(); } });

  // Opening hours, in Madrid time
  var week = ['el domingo', 'el lunes', 'el martes', 'el miércoles', 'el jueves', 'el viernes', 'el sábado'];
  var parts = {}; new Intl.DateTimeFormat('en-US', { timeZone: 'Europe/Madrid', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }).formatToParts(new Date()).forEach(function (p) { parts[p.type] = p.value; });
  var today = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(parts.weekday), now = +parts.hour + parts.minute / 60;
  (function () {
    var spans = open[today] || [], live = spans.filter(function (s) { return now >= s[0] && now < s[1]; })[0], text;
    if (live) text = 'Abierto ahora, hasta las ' + clock(live[1]);
    else {
      var later = spans.filter(function (s) { return s[0] > now; })[0];
      if (later) text = 'Cerrado ahora, abre hoy a las ' + clock(later[0]);
      else for (var i = 1; i < 8; i++) { var s = open[(today + i) % 7]; if (s) { text = 'Cerrado ahora, abre ' + (i === 1 ? 'mañana' : week[(today + i) % 7]) + ' a las ' + clock(s[0][0]); break; } }
    }
    $$('[data-status]').forEach(function (p) { p.classList.add(live ? 'on' : 'off'); $('span', p).textContent = text; });
  })();

  // Free slots for the next days, from the same opening hours
  function slots(offset) {
    var out = [], day = (today + offset) % 7;
    (open[day] || []).forEach(function (s) { for (var h = s[0]; h < s[1] - 0.49; h += step / 60) if (offset || h > now + 1) out.push(h); });
    return out;
  }
  function dateOf(offset) { var d = new Date(); d.setDate(d.getDate() + offset); return d; }
  function longDay(offset) { return dateOf(offset).toLocaleDateString('es-ES', { weekday: 'long', day: 'numeric', month: 'long' }); }

  // Booking strip on the home page
  var quick = $('[data-quick]');
  if (quick) {
    var qd = $('[name=d]', quick), qh = $('[name=h]', quick);
    for (var i = 0; i < 14; i++) if (slots(i).length) qd.add(new Option(i === 0 ? 'Hoy' : i === 1 ? 'Mañana' : longDay(i), i));
    var fill = function () { qh.textContent = ''; slots(+qd.value).forEach(function (h) { qh.add(new Option(clock(h), clock(h))); }); };
    qd.addEventListener('change', fill); fill();
  }

  // Estate agency: search on the home page, filters on the list
  var find = $('[data-search]');
  if (find) {
    var max = $('[name=max]', find), all = $$('option', max), sync = function () {
      var rent = $('[name=op]', find).value === 'Alquiler'; max.textContent = '';
      all.forEach(function (o) { if (!o.value || (+o.value < 10000) === rent) max.add(o); }); max.value = '';
    };
    $('[name=op]', find).addEventListener('change', sync); sync();
  }
  $$('[data-filters]').forEach(function (bar) {
    var items = $$('[data-cat]', bar.parentNode), hab = +params.get('hab') || 0, top = +params.get('max') || 0, found = $('[data-found]');
    function apply(f) {
      var n = 0;
      $$('button', bar).forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.f === f); });
      items.forEach(function (it) { var ok = (f === '*' || it.dataset.cat === f) && (!hab || +it.dataset.beds >= hab) && (!top || +it.dataset.price <= top); it.hidden = !ok; n += ok; });
      if (found) found.textContent = n ? n + (n === 1 ? ' vivienda' : ' viviendas') + (hab || top ? ' con tu búsqueda' : '') : 'Ninguna vivienda de ejemplo cumple todo. Prueba con otra operación o pulsa «Todo».';
    }
    bar.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; if (b.dataset.f === '*') hab = top = 0; apply(b.dataset.f); });
    var op = params.get('op'); apply($$('button', bar).some(function (b) { return b.dataset.f === op; }) ? op : '*');
  });

  // Photo viewer
  var shots = $$('[data-zoom]');
  if (shots.length && window.HTMLDialogElement) {
    var dlg, at = 0;
    var show = function (n) {
      at = (n + shots.length) % shots.length; var b = shots[at], img = $('img', dlg);
      img.src = 'https://images.unsplash.com/photo-' + b.dataset.zoom + '?auto=format&fit=crop&w=1600&q=78'; img.alt = b.dataset.title;
      $('h3', dlg).textContent = b.dataset.title; $('p', dlg).textContent = b.dataset.text || 'Foto de ejemplo';
    };
    shots.forEach(function (b, n) {
      b.addEventListener('click', function () {
        if (!dlg) {
          dlg = el('dialog', 'zoom');
          dlg.innerHTML = '<button class="x" aria-label="Cerrar">✕</button><img alt=""><div class="cap"><div><h3></h3><p></p></div><button data-go="-1" aria-label="Foto anterior">←</button><button data-go="1" aria-label="Foto siguiente">→</button></div>';
          document.body.appendChild(dlg);
          dlg.addEventListener('click', function (e) { var t = e.target; if (t === dlg || t.className === 'x') dlg.close(); else if (t.dataset.go) show(at + +t.dataset.go); });
          dlg.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') show(at + 1); if (e.key === 'ArrowLeft') show(at - 1); });
        }
        show(n); dlg.showModal();
      });
    });
  }

  // The map (and Google's cookies) load only on request
  $$('[data-map]').forEach(function (m) {
    $('button', m).addEventListener('click', function () { var f = el('iframe'); f.src = m.dataset.map; f.title = 'Mapa'; m.textContent = ''; m.classList.add('on'); m.appendChild(f); });
  });

  // Today's column in the gym timetable
  $$('[data-timetable] [data-day="' + today + '"]').forEach(function (c) { c.classList.add('today'); });

  // Price calculator
  $$('[data-calc]').forEach(function (calc) {
    var out = $('output', calc), note = $('[data-note]', calc), people = $('[data-people]', calc), months = +calc.dataset.months || 0;
    var picked = function () { return $$('.opt input', calc).filter(function (i) { return i.checked; }); };
    var update = function () {
      var on = picked(), t = on.reduce(function (a, i) { return a + +i.value; }, 0), min = on.reduce(function (a, i) { return a + (+i.dataset.min || 0); }, 0);
      if (people) { $('[data-n]', calc).textContent = people.value; note.textContent = eur(t) + ' por persona'; t *= +people.value; }
      else note.textContent = !t ? 'Marca al menos una opción' : months ? 'o ' + eur(Math.ceil(t / months)) + '/mes en ' + months + ' meses (ejemplo)' : min + ' minutos en total';
      out.textContent = eur(t); $('button', calc).disabled = !t;
    };
    calc.addEventListener('input', update); update();
    $('button', calc).addEventListener('click', function () {
      send(picked().map(function (i) { return '• ' + i.dataset.name; }).join('\n') + (people ? '\nPersonas: ' + people.value : '') + '\nTotal estimado: ' + out.textContent);
    });
  });

  // Mortgage calculator
  var mort = $('[data-mortgage]');
  if (mort) {
    var f = function (n) { return +$('[name=' + n + ']', mort).value; };
    var run = function () {
      var price = f('price'), down = price * f('down') / 100, loan = price - down, r = f('rate') / 1200, n = f('years') * 12;
      $('output', mort).textContent = eur(loan * r / (1 - Math.pow(1 + r, -n))) + '/mes';
      $('[data-v=price]', mort).textContent = eur(price); $('[data-v=down]', mort).textContent = f('down') + ' % · ' + eur(down);
      $('[data-v=years]', mort).textContent = f('years') + ' años'; $('[data-v=rate]', mort).textContent = f('rate').toLocaleString('es-ES', { minimumFractionDigits: 1 }) + ' %';
      $('[data-note]', mort).textContent = 'Préstamo de ' + eur(loan);
    };
    mort.addEventListener('input', run); run();
    $('button', mort).addEventListener('click', function () { send('Hipoteca estimada: ' + $('output', mort).textContent + ' · ' + $('[data-note]', mort).textContent); });
  }

  // Four-step booking
  var wiz = $('[data-wizard]');
  if (wiz) {
    var steps = $$('.wstep', wiz), dots = $$('.prog li', wiz), back = $('[data-back]', wiz), next = $('[data-next]', wiz), done = $('.wdone', wiz), pos = 0;
    var box = $('[data-days]', wiz), times = $('[data-times]', wiz), preview = $('.bubble');
    var val = function (n) { var c = $('[name=' + n + ']:checked', wiz) || $('[name=' + n + ']:not([type=radio])', wiz); return c ? c.value.trim() : ''; };
    var radio = function (name, value, checked) { var i = el('input'); i.type = 'radio'; i.name = name; i.value = value; i.checked = checked; return i; };
    var first = true;
    for (var n = 0; n < 14; n++) {
      var free = slots(n).length, d = dateOf(n), pill = el('label', 'pill' + (free ? '' : ' shut'));
      pill.append(el('small', '', d.toLocaleDateString('es-ES', { weekday: 'short' })), el('b', '', String(d.getDate())), el('small', '', free ? d.toLocaleDateString('es-ES', { month: 'short' }) : n ? 'cerrado' : 'sin hueco'));
      if (free) { pill.append(radio('day', n, first)); first = false; }
      box.append(pill);
    }
    var hours = function () {
      times.textContent = ''; var list = slots(+val('day')), sel = list[0];
      [['Mañana', 0, 14], ['Tarde', 14, 24]].forEach(function (g) {
        var some = list.filter(function (h) { return h >= g[1] && h < g[2]; }); if (!some.length) return;
        var wrap = el('div', 'slots'); some.forEach(function (h) { var p = el('label', 'pill', clock(h)); p.append(radio('time', clock(h), h === sel)); wrap.append(p); });
        times.append(el('b', '', g[0]), wrap);
      });
    };
    var when = function () { return longDay(+val('day')); };
    var message = function () { return 'Hola, quiero reservar:\n' + val('service') + '\n' + when() + ', a las ' + val('time') + (val('name') ? '\nNombre: ' + val('name') : '') + (val('phone') ? '\nTeléfono: ' + val('phone') : ''); };
    var paint = function () { preview.textContent = message(); };
    var go = function (k, focus) {
      pos = k; var end = k === steps.length;
      steps.forEach(function (s, j) { s.hidden = j !== k; }); dots.forEach(function (s, j) { s.classList.toggle('on', j <= k); });
      done.hidden = !end; next.parentNode.hidden = end; back.hidden = k === 0;
      next.textContent = k === steps.length - 1 ? 'Enviar por WhatsApp' : 'Siguiente'; paint();
      if (focus) { var t = end ? done : $('input:checked,input', steps[k]); if (t) t.focus({ preventScroll: true }); wiz.scrollIntoView({ block: 'start' }); }
    };
    wiz.addEventListener('input', function (e) { if (e.target.name === 'day') hours(); paint(); });
    next.addEventListener('click', function () {
      var bad = pos === steps.length - 1 && $$('input', steps[pos]).filter(function (i) { return !i.checkValidity(); })[0];
      if (bad) { bad.reportValidity(); return; }
      if (pos === steps.length - 1) send(message());
      go(pos + 1, true);
    });
    back.addEventListener('click', function () { go(pos - 1, true); });
    wiz.addEventListener('submit', function (e) { e.preventDefault(); next.click(); });
    $('[data-again]', wiz).addEventListener('click', function () { go(0, true); });
    $('[data-ics]', wiz).addEventListener('click', function () {
      var d = dateOf(+val('day')), day = '' + d.getFullYear() + String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0'), t = val('time').replace(':', '');
      var ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Sahel Project//Demo//ES', 'BEGIN:VEVENT', 'UID:demo-' + Date.now() + '@sahelproject.es', 'DTSTAMP:' + new Date().toISOString().replace(/[-:]|\.\d+/g, ''), 'DTSTART;TZID=Europe/Madrid:' + day + 'T' + t + '00', 'DURATION:PT1H', 'SUMMARY:' + (val('service') + ' (prueba de una demo)').replace(/[,;\\]/g, '\\$&'), 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
      var a = el('a'); a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar' })); a.download = 'reserva.ics'; a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
    });
    // What the visitor already chose on the home page or on a service
    var want = params.get('s'), pre = want && $$('[name=service]', wiz).filter(function (i) { return i.value === want; })[0];
    if (pre) pre.checked = true;
    var wd = params.get('d') && $('[name=day][value="' + CSS.escape(params.get('d')) + '"]', wiz); if (wd) wd.checked = true;
    hours();
    var wh = params.get('h') && $('[name=time][value="' + CSS.escape(params.get('h')) + '"]', wiz); if (wh) wh.checked = true;
    go(pre && wd && wh ? 3 : pre ? 1 : 0);
  }

  // Contact form
  $$('form[data-contact]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      send($$('input,textarea', form).filter(function (i) { return i.value && i.type !== 'hidden'; }).map(function (i) { return i.name + ': ' + i.value; }).join('\n'));
    });
  });
})();
