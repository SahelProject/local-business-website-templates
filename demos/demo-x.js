// Behaviour for the multi-page demos. No libraries. Forms only open WhatsApp (demo).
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
    else if (u.origin === location.origin && u.pathname.indexOf('/demos/' + key + '/') === 0) { u.searchParams.set('negocio', wanted); a.href = u.href; }
  });
  var bar = document.createElement('p');
  bar.textContent = 'Vista previa con el nombre «' + wanted + '». No es su web oficial.';
  bar.style.cssText = 'margin:0;padding:8px 12px;background:#0b1220;color:#fff;text-align:center;font:600 13px/1.4 system-ui,sans-serif';
  document.body.prepend(bar);
})();
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = matchMedia('(pointer: fine)').matches;
  var WA = 'https://wa.me/34604904824?text=';
  function send(msg) { window.open(WA + encodeURIComponent('Prueba de la demo "' + document.title + '":\n' + msg), '_blank', 'noopener'); }
  function eur(n) { return n.toLocaleString('es-ES', { maximumFractionDigits: 0 }) + ' €'; }

  // Header and menu
  var hd = $('.hd'), burger = $('.burger'), menu = $('.menu');
  var bg = $('.hero-bg');
  addEventListener('scroll', function () {
    hd.classList.toggle('small', scrollY > 40);
    if (bg && !still) bg.style.transform = 'translateY(' + Math.min(scrollY * 0.18, 40) + 'px)';
  }, { passive: true });
  burger.addEventListener('click', function () { burger.setAttribute('aria-expanded', menu.classList.toggle('open')); });

  // Reveal on scroll
  if ('IntersectionObserver' in window && !still) {
    var io = new IntersectionObserver(function (list) {
      list.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('in'); io.unobserve(e.target);
        // hand the transform back to the tilt effect once revealed
        setTimeout(function () { e.target.classList.remove('rv', 'in'); }, 800);
      });
    }, { threshold: 0.08 });
    $$('[data-rv]').forEach(function (el) { el.classList.add('rv'); io.observe(el); });
  }

  // 3D tilt
  if (fine && !still) {
    $$('[data-tilt]').forEach(function (el) {
      var g = document.createElement('i'); g.className = 'glare'; el.appendChild(g);
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        el.style.transform = 'perspective(900px) rotateX(' + (0.5 - y) * 10 + 'deg) rotateY(' + (x - 0.5) * 12 + 'deg) translateY(-6px)';
        el.style.setProperty('--mx', x * 100 + '%'); el.style.setProperty('--my', y * 100 + '%');
      });
      el.addEventListener('pointerleave', function () { el.style.transform = ''; });
    });
    var hero = $('.hero'), stage = $('.stage');
    if (hero && stage) {
      hero.addEventListener('pointermove', function (e) {
        stage.style.setProperty('--ry', (e.clientX / innerWidth - 0.5) * 28 - 6 + 'deg');
        stage.style.setProperty('--rx', (0.5 - e.clientY / innerHeight) * 14 + 'deg');
      });
      hero.addEventListener('pointerleave', function () { stage.style.removeProperty('--ry'); stage.style.removeProperty('--rx'); });
    }
  }
  $$('.flip').forEach(function (f) { f.addEventListener('click', function () { f.classList.toggle('on'); }); });

  // 3D ring gallery
  $$('.ring-wrap').forEach(function (wrap) {
    var ring = $('.ring', wrap), items = $$('figure', ring), n = items.length, angle = 0, drag = null, visible = true;
    function place() {
      var radius = Math.round(ring.offsetWidth / 2 / Math.tan(Math.PI / n)) + 24;
      items.forEach(function (f, i) { f.style.transform = 'rotateY(' + i * 360 / n + 'deg) translateZ(' + radius + 'px)'; });
      ring.dataset.r = radius; paint();
    }
    function paint() { ring.style.transform = 'translateZ(-' + ring.dataset.r + 'px) rotateY(' + angle + 'deg)'; }
    wrap.addEventListener('pointerdown', function (e) { drag = e.clientX; wrap.setPointerCapture(e.pointerId); });
    wrap.addEventListener('pointermove', function (e) { if (drag !== null) { angle += (e.clientX - drag) * 0.35; drag = e.clientX; paint(); } });
    ['pointerup', 'pointercancel'].forEach(function (t) { wrap.addEventListener(t, function () { drag = null; }); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (l) { visible = l[0].isIntersecting; }).observe(wrap);
    addEventListener('resize', place); place();
    if (!still) (function loop() { if (drag === null && visible) { angle -= 0.12; paint(); } requestAnimationFrame(loop); })();
  });

  // Dialog for gallery photos and property sheets
  var dlg;
  $$('[data-zoom]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!dlg) {
        dlg = document.createElement('dialog');
        dlg.innerHTML = '<button class="x" aria-label="Cerrar">✕</button><img alt=""><div class="body"><h3></h3><p class="muted"></p><a class="btn" target="_blank" rel="noopener">Preguntar por WhatsApp</a></div>';
        document.body.appendChild(dlg);
        dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.className === 'x') dlg.close(); });
      }
      var img = $('img', dlg); img.src = b.dataset.zoom; img.alt = b.dataset.title;
      $('h3', dlg).textContent = b.dataset.title; $('p', dlg).textContent = b.dataset.text || 'Foto de ejemplo.';
      $('a', dlg).href = WA + encodeURIComponent('Hola, me interesa: ' + b.dataset.title + ' (' + document.title + ')');
      dlg.showModal();
    });
  });

  // Filters
  $$('[data-filters]').forEach(function (bar) {
    var items = $$('[data-cat]', bar.parentNode);
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      $$('button', bar).forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      items.forEach(function (it) { it.hidden = b.dataset.f !== '*' && it.dataset.cat !== b.dataset.f; });
    });
  });

  // Price estimator
  var calc = $('[data-calc]');
  if (calc) {
    var out = $('output', calc), months = +calc.dataset.months || 0, monthly = $('[data-monthly]', calc), people = $('[data-people]', calc);
    var picked = function () { return $$('input[type=checkbox],input[type=radio]', calc).filter(function (i) { return i.checked; }); };
    var update = function () {
      var t = picked().reduce(function (a, i) { return a + +i.value; }, 0);
      if (people) { t *= +people.value; $('[data-n]', calc).textContent = people.value; }
      out.textContent = eur(t);
      if (monthly) monthly.textContent = t ? 'o ' + eur(Math.ceil(t / months)) + '/mes en ' + months + ' meses (ejemplo)' : '';
      $('button', calc).disabled = !t;
    };
    calc.addEventListener('input', update); update();
    $('button', calc).addEventListener('click', function () {
      send(picked().map(function (i) { return '• ' + i.dataset.name; }).join('\n') + (people ? '\nPersonas: ' + people.value : '') + '\nTotal estimado: ' + out.textContent);
    });
  }

  // Four-step booking
  var wiz = $('[data-wizard]');
  if (wiz) {
    var steps = $$('.wstep', wiz), dots = $$('.prog i', wiz), back = $('[data-back]', wiz), next = $('[data-next]', wiz), at = 0;
    var day = $('[name=day]', wiz);
    for (var i = 1; i <= 14; i++) { var d = new Date(); d.setDate(d.getDate() + i); if (d.getDay() === 0) continue; day.add(new Option(d.toLocaleDateString('es-ES', { weekday: 'long', day: 'numeric', month: 'long' }))); }
    var val = function (n) { var c = $('[name=' + n + ']:checked', wiz) || $('[name=' + n + ']:not([type=radio])', wiz); return c ? c.value.trim() : ''; };
    var show = function () {
      steps.forEach(function (s, k) { s.hidden = k !== at; });
      dots.forEach(function (s, k) { s.classList.toggle('on', k <= at); });
      back.hidden = at === 0;
      next.textContent = at === steps.length - 1 ? 'Enviar por WhatsApp' : 'Siguiente';
      if (at === steps.length - 1) $('[data-summary]', wiz).textContent = val('service') + ' · ' + val('day') + ' · ' + val('time');
    };
    var valid = function () {
      var bad = $$('input,select', steps[at]).filter(function (f) { return !f.checkValidity(); })[0];
      if (bad) bad.reportValidity();
      return !bad;
    };
    next.addEventListener('click', function () {
      if (!valid()) return;
      if (at < steps.length - 1) { at++; show(); return; }
      send('Reserva: ' + $('[data-summary]', wiz).textContent + '\nNombre: ' + val('name') + '\nTeléfono: ' + val('phone'));
    });
    back.addEventListener('click', function () { at--; show(); });
    wiz.addEventListener('submit', function (e) { e.preventDefault(); next.click(); });
    show();
  }

  // Mortgage estimator
  var mort = $('[data-mortgage]');
  if (mort) {
    var f = function (n) { return +$('[name=' + n + ']', mort).value; };
    var run = function () {
      var price = f('price'), down = price * f('down') / 100, loan = price - down, r = f('rate') / 1200, n = f('years') * 12;
      var pay = r ? loan * r / (1 - Math.pow(1 + r, -n)) : loan / n;
      $('output', mort).textContent = eur(pay) + '/mes';
      $('[data-v=price]', mort).textContent = eur(price); $('[data-v=down]', mort).textContent = f('down') + ' % · ' + eur(down);
      $('[data-v=years]', mort).textContent = f('years') + ' años'; $('[data-v=rate]', mort).textContent = f('rate').toFixed(1) + ' %';
      $('[data-loan]', mort).textContent = 'Préstamo: ' + eur(loan);
    };
    mort.addEventListener('input', run); run();
    $('button', mort).addEventListener('click', function () { send('Hipoteca estimada: ' + $('output', mort).textContent + ' · ' + $('[data-loan]', mort).textContent); });
  }

  // Contact forms
  $$('form[data-contact]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      send($$('input,select,textarea', form).filter(function (i) { return i.value; }).map(function (i) { return i.name + ': ' + i.value; }).join('\n'));
    });
  });
})();
