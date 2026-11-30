
/* Experience layer, Dec 2026. Small, dependency-free, and off for touch devices and reduced motion where it would not help. */
(function () {
  var d = document, fine = matchMedia('(hover:hover) and (pointer:fine)').matches, calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  var raf = function (fn) { var t = 0; return function (e) { if (t) return; t = requestAnimationFrame(function () { t = 0; fn(e); }); }; };
  var push = function (name, p) { window.dataLayer = window.dataLayer || []; window.dataLayer.push(Object.assign({ event: name }, p || {})); if (window.gtag) window.gtag('event', name, p || {}); };

  // Pointer light on cards and in the hero; tilt on the hero simulator
  if (fine && !calm) {
    d.addEventListener('pointermove', raf(function (e) {
      var c = e.target.closest && e.target.closest('.bcard');
      if (c) { var r = c.getBoundingClientRect(); c.style.setProperty('--x', (e.clientX - r.left) + 'px'); c.style.setProperty('--y', (e.clientY - r.top) + 'px'); }
    }), { passive: true });
    var hero = d.querySelector('.hero'), stage = d.querySelector('.stage');
    if (hero) hero.addEventListener('pointermove', raf(function (e) {
      var r = hero.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      hero.style.setProperty('--mx', (x * 100) + '%'); hero.style.setProperty('--my', (y * 100) + '%');
      if (stage) { stage.style.setProperty('--ry', ((x - .5) * 7) + 'deg'); stage.style.setProperty('--rx', ((.5 - y) * 5) + 'deg'); }
    }), { passive: true });
    if (hero && stage) hero.addEventListener('pointerleave', function () { stage.style.setProperty('--ry', '0deg'); stage.style.setProperty('--rx', '0deg'); });

    // Magnetic pull on the main buttons
    d.querySelectorAll('.btn-tur,.btn-pri').forEach(function (b) {
      b.classList.add('mag');
      b.addEventListener('pointermove', raf(function (e) { var r = b.getBoundingClientRect(); b.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * .18) + 'px,' + ((e.clientY - r.top - r.height / 2) * .28) + 'px)'; }));
      b.addEventListener('pointerleave', function () { b.style.transform = ''; });
    });

    // Navigation pill follows the pointer or keyboard focus
    var nav = d.querySelector('.nav');
    if (nav) {
      var pill = d.createElement('li'); pill.className = 'nav-pill'; pill.setAttribute('aria-hidden', 'true'); nav.appendChild(pill);
      var move = function (el) { var a = el.closest('li'); if (!a || a === pill) return; var t = a.querySelector('a,button'); if (!t) return; pill.style.setProperty('--px', t.offsetLeft + a.offsetLeft - 14 + 'px'); pill.style.setProperty('--pw', t.offsetWidth + 28 + 'px'); };
      nav.addEventListener('pointerover', function (e) { move(e.target); });
      nav.addEventListener('focusin', function (e) { move(e.target); });
    }
  }

  // Before and after: one range input drives the reveal, so keyboard and touch both work
  d.querySelectorAll('.ba').forEach(function (ba) {
    var inp = ba.querySelector('input'); if (!inp) return;
    var set = function () { ba.style.setProperty('--p', inp.value + '%'); inp.setAttribute('aria-valuetext', inp.value + ' percent of the old design showing'); };
    inp.addEventListener('input', set); set();
  });

  // Design gallery filter
  var chips = d.querySelector('.dchips');
  if (chips) chips.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return; var k = b.getAttribute('data-k');
    chips.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
    d.querySelectorAll('.demo').forEach(function (c) { c.hidden = k !== 'all' && c.getAttribute('data-k') !== k; });
  });

  // Website estimate wizard. Prices come from the published price list (data-rules), never from this script.
  var wiz = d.querySelector('[data-wiz]');
  if (wiz) {
    var R = JSON.parse(wiz.getAttribute('data-rules')), steps = [].slice.call(wiz.querySelectorAll('.wstep')), dots = wiz.querySelectorAll('.wiz-steps i'), cur = 0;
    var fmt = function (n) { return '₹' + n.toLocaleString('en-IN'); };
    var val = function (n) { var el = wiz.querySelector('input[name="' + n + '"]:checked'); return el ? el.value : ''; };
    var picks = function (n) { return [].map.call(wiz.querySelectorAll('input[name="' + n + '"]:checked'), function (el) { return el.value; }); };
    var out = { once: wiz.querySelector('#w-once'), month: wiz.querySelector('#w-month'), list: wiz.querySelector('#w-list'), quote: wiz.querySelector('#w-quote'), qbox: wiz.querySelector('#w-qbox') };
    var state = {};
    var calc = function () {
      var type = val('type') || 'new', size = val('size') || 's';
      var plan = type === 'store' ? R.plans.store : type === 'custom' ? R.plans.custom : size === 's' ? R.plans.launch : size === 'm' ? R.plans.business : R.plans.custom;
      var once = plan.price, month = 0, from = !!plan.from, lines = [[plan.name, (plan.from ? 'from ' : '') + fmt(plan.price)]], quote = [];
      picks('extra').forEach(function (k) { var x = R.extras[k]; if (x.price) { once += x.price; if (x.month) month += x.month; lines.push([x.name, fmt(x.price) + (x.month ? ' + ' + fmt(x.month) + '/mo' : '')]); } else quote.push(x.name); });
      picks('grow').forEach(function (k) { var x = R.monthly[k]; month += x.price; lines.push([x.name, fmt(x.price) + '/mo']); });
      if (type === 'redesign') quote.push('Moving content from your current website');
      out.once.textContent = (from ? 'from ' : '') + fmt(once);
      out.month.textContent = month ? fmt(month) : 'Nothing';
      out.list.replaceChildren.apply(out.list, lines.map(function (l) { var li = d.createElement('li'), a = d.createElement('span'), b = d.createElement('span'); a.textContent = l[0]; b.textContent = l[1]; li.append(a, b); return li; }));
      out.qbox.hidden = !quote.length; out.quote.textContent = quote.join(', ');
      state = { plan: plan.name, once: out.once.textContent, month: month ? fmt(month) + ' a month' : 'none', lines: lines, quote: quote };
    };
    var show = function (i) {
      cur = Math.max(0, Math.min(steps.length - 1, i));
      steps.forEach(function (s, k) { s.hidden = k !== cur; });
      dots.forEach(function (x, k) { x.classList.toggle('on', k <= cur); });
      var f = steps[cur].querySelector('legend'); if (f && i !== 0) { f.setAttribute('tabindex', '-1'); f.focus({ preventScroll: true }); wiz.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'start' }); }
    };
    wiz.addEventListener('change', calc);
    wiz.addEventListener('click', function (e) {
      var b = e.target.closest('[data-go]'); if (!b) return; e.preventDefault();
      if (b.getAttribute('data-go') === 'next') { push('estimate_step', { step: cur + 1 }); show(cur + 1); } else show(cur - 1);
    });
    wiz.addEventListener('submit', function (e) {
      e.preventDefault(); calc();
      var g = function (n) { var el = wiz.querySelector('[name="' + n + '"]'); return el && el.value ? el.value : ''; };
      var msg = ['Hello Sisco Digital, here is my website estimate from your site.', 'Business: ' + g('biz'), 'Name: ' + g('who')];
      if (g('site')) msg.push('Current website: ' + g('site'));
      msg.push('Need: ' + state.plan, 'Timeline: ' + g('when'), 'Budget in mind: ' + g('budget'), 'Main goal: ' + g('goal'), '', 'Estimate shown: ' + state.once + ' once, ' + state.month + ' monthly');
      state.lines.forEach(function (l) { msg.push('- ' + l[0] + ': ' + l[1]); });
      if (state.quote.length) msg.push('To be quoted: ' + state.quote.join(', '));
      var a = d.querySelector('a[href*="wa.me/"]'), num = a ? (a.href.match(/wa\.me\/(\d+)/) || [])[1] : '';
      push('estimate_complete', { plan: state.plan }); push('enquiry_submit', { page: location.pathname });
      location.href = 'https://wa.me/' + num + '?text=' + encodeURIComponent(msg.join('\n'));
    });
    calc(); show(0);
  }
})();

/* Phase 2: live website check. Calls /api/audit (Google PageSpeed Insights behind our own endpoint). If it fails, the visitor is pointed to the human review. */
(function () {
  var d = document, box = d.querySelector('[data-audit]'); if (!box) return;
  var form = box.querySelector('form'), out = box.querySelector('.lc-out'), msg = box.querySelector('.lc-msg'), sc = box.querySelector('.lc-scores'), facts = box.querySelector('.lc-facts'), read = box.querySelector('.lc-read'), wa = box.querySelector('.lc-wa');
  var el = function (t, c, x) { var e = d.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
  var num = (d.querySelector('a[href*="wa.me/"]') || { href: '' }).href.match(/wa\.me\/(\d+)/), NUM = num ? num[1] : '';
  var say = function (t) { out.hidden = false; msg.textContent = t; };
  form.addEventListener('submit', function (e) {
    e.preventDefault(); var url = form.url.value.trim(); if (!url) return;
    box.classList.add('busy'); sc.replaceChildren(); facts.replaceChildren(); read.textContent = ''; wa.hidden = true; say('Testing ' + url + ' on a phone connection. This can take up to a minute.');
    (window.dataLayer = window.dataLayer || []).push({ event: 'audit_check' });
    fetch('/api/audit?url=' + encodeURIComponent(url)).then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); }).then(function (r) {
      box.classList.remove('busy');
      if (!r.ok || !r.j.scores) { say(r.j.error || 'The live check is not available right now. Use the form below and we will review it by hand.'); wa.hidden = false; wa.textContent = 'Ask for a human review'; wa.href = '#audit'; return; }
      var j = r.j, S = j.scores, names = [['speed', 'Speed on a phone'], ['seo', 'What Google sees'], ['access', 'Easy for everyone to use'], ['practice', 'Built safely']];
      say('Results for ' + j.url);
      names.forEach(function (n) { var v = S[n[0]]; if (v == null) return; var c = el('div', 'lc-s' + (v < 50 ? ' low' : v < 90 ? ' mid' : '')); c.style.setProperty('--v', v); c.append(el('i', '', String(v)), el('span', '', n[1])); sc.append(c); });
      [['Main content appears in', j.lcp], ['Layout shift', j.cls], ['Page size', j.weight && j.weight.replace(/^Total size was /, '')]].forEach(function (f) { if (!f[1]) return; var w = el('div'); w.append(el('dt', '', f[0]), el('dd', '', f[1])); facts.append(w); });
      var low = names.filter(function (n) { return S[n[0]] != null && S[n[0]] < 90; }).map(function (n) { return n[1].toLowerCase(); });
      read.textContent = (low.length ? 'Below 90 out of 100: ' + low.join(', ') + '. ' : 'All four scores are 90 or above. ') + 'These are automated scores from one test. They do not cover your Google Maps listing, your wording or how easy it is to contact you; a person checks those in the free review.';
      wa.hidden = false; wa.textContent = 'Send these results for a human review';
      wa.href = 'https://wa.me/' + NUM + '?text=' + encodeURIComponent('Hello Sisco Digital, I ran your live check on ' + j.url + '.\nSpeed ' + S.speed + ', Search ' + S.seo + ', Accessibility ' + S.access + ', Best practices ' + S.practice + '.\nPlease send me the free review.');
    }).catch(function () { box.classList.remove('busy'); say('The live check is not available right now. Use the form below and we will review it by hand.'); wa.hidden = false; wa.textContent = 'Ask for a human review'; wa.href = '#audit'; });
  });
})();
