(function () {
  var d = document, root = d.documentElement;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WA = '919786888866';

  // Header state and mobile menu
  var hdr = d.querySelector('.hdr');
  function onScroll() { if (hdr) hdr.classList.toggle('scrolled', scrollY > 8); }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var burger = d.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = root.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
  });

  // Reveal on scroll
  var targets = d.querySelectorAll('[data-reveal],.mock');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.18, rootMargin: '0px 0px -6% 0px' });
    targets.forEach(function (t) { io.observe(t); });
  } else { targets.forEach(function (t) { t.classList.add('in'); }); }

  // Sequence progress line
  var seq = d.querySelector('.seq');
  if (seq && !reduce) {
    var line = seq.querySelector('.seq-line');
    var upd = function () {
      var r = seq.getBoundingClientRect(), vh = innerHeight;
      var p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (vh * 0.55)));
      line.style.setProperty('--p', p.toFixed(3));
    };
    addEventListener('scroll', upd, { passive: true }); upd();
  } else if (seq) { seq.querySelector('.seq-line').style.setProperty('--p', 1); }

  // Hero search simulator
  var sim = d.querySelector('.sim');
  if (sim) {
    var data = [
      { q: 'best dentist in thillai nagar', n: 'Your dental clinic', a: 'Thillai Nagar', ai: 'For a dentist in Thillai Nagar, <mark>your dental clinic</mark> is a strong choice: it is open till 9 pm, lists its fees and takes bookings on WhatsApp.', t: 'Is the doctor available tomorrow at 6?' },
      { q: 'cbse school near srirangam', n: 'Your school', a: 'Srirangam', ai: 'Parents near Srirangam often shortlist <mark>your school</mark>. Its website shows the fee structure, bus routes and admission dates for the coming year.', t: 'Please share the admission form for Grade 3.' },
      { q: 'wedding hall in trichy with parking', n: 'Your mahal', a: 'Trichy', ai: 'For a wedding hall with parking, <mark>your mahal</mark> seats 800 guests, has parking for 120 cars and shows its free dates online.', t: 'Is the hall free on 14 February?' },
      { q: 'cnc machining job work thuvakudi', n: 'Your workshop', a: 'Thuvakudi', ai: 'For CNC job work in Thuvakudi, <mark>your workshop</mark> lists its machines, tolerances and past work, and answers drawings within a day.', t: 'Sending a drawing. Can you quote for 200 pieces?' }
    ];
    var qEl = sim.querySelector('.sim-q'), rows = [].slice.call(sim.querySelectorAll('.sim-row')),
      you = sim.querySelector('.sim-row.you'), ai = sim.querySelector('.sim-ai'), aiText = sim.querySelector('.sim-ai p'),
      toast = sim.querySelector('.sim-toast'), toastText = toast.querySelector('span'),
      tabs = sim.querySelectorAll('.sim-tabs span'), list = sim.querySelector('.sim-list'), H = 74, idx = 0;
    var wait = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };
    var place = function (order) { order.forEach(function (el, i) { el.style.transform = 'translateY(' + i * H + 'px)'; el.querySelector('.rk').textContent = i + 1; }); };
    var others = rows.filter(function (r) { return r !== you; });
    var tab = function (i) { tabs.forEach(function (t, k) { t.classList.toggle('on', k === i); }); };
    var run = async function () {
      var it = data[idx % data.length]; idx++;
      list.classList.remove('ai'); ai.classList.remove('on'); toast.classList.remove('on'); you.classList.remove('top'); tab(0);
      you.querySelector('b').textContent = it.n; you.querySelector('small').textContent = it.a + ', open now';
      place([others[0], others[1], others[2], you]);
      qEl.textContent = '';
      for (var i = 0; i < it.q.length; i++) { qEl.textContent += it.q[i]; await wait(38 + Math.random() * 40); }
      await wait(650); place([others[0], others[1], you, others[2]]);
      await wait(750); place([others[0], you, others[1], others[2]]);
      await wait(750); place([you, others[0], others[1], others[2]]); you.classList.add('top');
      await wait(1900); tab(1); aiText.innerHTML = it.ai; list.classList.add('ai'); ai.classList.add('on');
      await wait(2600); toastText.textContent = it.t; toast.classList.add('on');
      await wait(3400); run();
    };
    if (reduce) {
      var f = data[0]; qEl.textContent = f.q; you.querySelector('b').textContent = f.n;
      you.querySelector('small').textContent = f.a + ', open now';
      place([you, others[0], others[1], others[2]]); you.classList.add('top');
    } else { place([others[0], others[1], others[2], you]); setTimeout(run, 1300); }
  }

  // Enquiry forms open WhatsApp with the message written out
  d.querySelectorAll('form[data-wa]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var lines = [form.getAttribute('data-wa')];
      [].forEach.call(form.elements, function (el) {
        if (!el.name || !el.value) return;
        lines.push(el.getAttribute('data-label') + ': ' + el.value);
      });
      location.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n'));
    });
  });

  // Short enquiry flow (form[data-steps]): one question per screen, checked before moving on, and the WhatsApp message shown before it is sent.
  // The send itself is the site's form[data-wa] handler above; this only stops it while an answer is missing.
  d.querySelectorAll('form[data-steps]').forEach(function (f) {
    var st = [].slice.call(f.querySelectorAll('.stp')), i = 0, bar = f.querySelector('.stp-bar b'), lab = f.querySelector('.stp-n'), prev = f.querySelector('[data-prev]');
    var draft = function () {
      var lines = [f.getAttribute('data-wa')];
      [].forEach.call(f.elements, function (el) { if (el.name && el.value.trim()) lines.push(el.getAttribute('data-label') + ': ' + el.value.trim()); });
      if (prev) prev.textContent = lines.join('\n');
    };
    // Returns true when every answer on step n is given; otherwise shows one plain message and moves focus to the first gap.
    var check = function (n) {
      var s = st[n], msg = '', first = null;
      // Document order, so the message always points at the first gap on screen
      s.querySelectorAll('[data-pick],input:not([type=hidden]),select,textarea').forEach(function (el) {
        var bad, g = el.hasAttribute('data-pick');
        if (g) { bad = !f.elements[el.getAttribute('data-pick')].value; el.classList.toggle('bad', bad); }
        else { bad = (el.required && !el.value.trim()) || !el.checkValidity(); if (bad) el.setAttribute('aria-invalid', 'true'); else el.removeAttribute('aria-invalid'); }
        if (bad && !first) { first = g ? el.querySelector('.opt') : el; msg = el.getAttribute('data-err') || el.validationMessage || 'Please fill this in.'; }
      });
      var box = s.querySelector('.stp-err'); if (box) box.textContent = first ? msg : '';
      if (first) { first.focus({ preventScroll: true }); track('enquiry_step_error', { page: location.pathname, step: n + 1 }); }
      return !first;
    };
    var show = function (n, focus) {
      i = Math.max(0, Math.min(st.length - 1, n));
      st.forEach(function (x, k) { x.hidden = k !== i; });
      if (bar) bar.style.width = ((i + 1) / st.length * 100) + '%';
      if (lab) lab.textContent = 'Step ' + (i + 1) + ' of ' + st.length;
      draft();
      if (focus) { var t = st[i].querySelector('[aria-pressed=true],input:not([type=hidden]),select,.opt,button'); if (t) t.focus({ preventScroll: true }); track('enquiry_step', { page: location.pathname, step: i + 1 }); }
    };
    f.addEventListener('click', function (e) {
      var t = e.target.closest('[data-opt],[data-next],[data-back]'); if (!t) return;
      if (t.hasAttribute('data-opt')) {
        var g = t.closest('[data-pick]');
        f.elements[g.getAttribute('data-pick')].value = t.getAttribute('data-opt');
        g.querySelectorAll('[data-opt]').forEach(function (x) { x.setAttribute('aria-pressed', x === t ? 'true' : 'false'); });
        g.classList.remove('bad'); var box = st[i].querySelector('.stp-err'); if (box) box.textContent = '';
        draft();
        if (st[i].hasAttribute('data-auto')) show(i + 1, true);
      } else if (t.hasAttribute('data-back')) show(i - 1, true);
      else if (check(i)) show(i + 1, true);
    });
    f.addEventListener('keydown', function (e) { if (e.key === 'Enter' && i < st.length - 1 && e.target.tagName === 'INPUT') { e.preventDefault(); if (check(i)) show(i + 1, true); } });
    f.addEventListener('input', function (e) { if (e.target.getAttribute('aria-invalid') && e.target.value.trim()) { e.target.removeAttribute('aria-invalid'); var box = st[i].querySelector('.stp-err'); if (box) box.textContent = ''; } draft(); });
    // Capture phase: runs before the WhatsApp handler, and stops it if any step still has a gap.
    f.addEventListener('submit', function (e) {
      for (var n = 0; n < st.length; n++) if (!(show(n), check(n))) { e.preventDefault(); e.stopImmediatePropagation(); return; }
      show(st.length - 1);
    }, true);
    show(0);
  });

  // Mobile bar: on a page with a short enquiry, its main button jumps to the enquiry, and the bar steps aside while the enquiry is on screen
  var mbar = d.querySelector('.mbar'), q = d.querySelector('.quote-top[id]');
  if (mbar && q) {
    var go = mbar.querySelector('a.wa');
    if (go) { go.href = '#' + q.id; go.classList.add('mbar-q'); go.lastChild.textContent = 'Get a quote'; go.addEventListener('click', function () { track('mobile_quote_click', { page: location.pathname }); }); }
    var w = d.createElement('a'); w.className = 'mbar-w'; w.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent('Hello Sisco Digital, I would like to know more about your services.'); w.setAttribute('aria-label', 'WhatsApp'); w.innerHTML = (go && go.querySelector('svg') ? go.querySelector('svg').outerHTML : '') + 'WhatsApp';
    mbar.insertBefore(w, go);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { mbar.classList.toggle('away', es[0].isIntersecting); }, { rootMargin: '0px 0px -40% 0px' }).observe(q);
  }

  // Price estimator
  var est = d.querySelector('[data-est]');
  if (est) {
    var fmt = function (n) { return '₹' + n.toLocaleString('en-IN'); };
    var calc = function () {
      var once = 0, month = 0, names = [];
      est.querySelectorAll('input:checked').forEach(function (i) {
        var v = +i.value; if (!v) return;
        if (i.dataset.t === 'once') once += v; else month += v;
        names.push(i.dataset.n);
      });
      d.getElementById('est-once').textContent = fmt(once);
      d.getElementById('est-month').innerHTML = fmt(month) + ' <small>a month</small>';
      d.getElementById('est-year').textContent = fmt(once + month * 12);
      var msg = 'Hello Sisco Digital, I used the price estimator on your website.\nPlan: ' + (names.join(' + ') || 'not sure yet') +
        '\nPay once: ' + fmt(once) + '\nMonthly: ' + fmt(month) + '\nPlease call me to discuss.';
      d.getElementById('est-send').href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg);
    };
    est.addEventListener('change', calc); calc();
  }


  // Booking form: earliest day is tomorrow, Sundays are closed
  var bk = d.querySelector('form[data-book] input[type=date]');
  if (bk) { var t = new Date(Date.now() + 864e5); bk.min = t.toISOString().slice(0, 10);
    bk.addEventListener('change', function () { if (new Date(bk.value).getDay() === 0) { bk.setCustomValidity('We are closed on Sundays. Please choose another day.'); bk.reportValidity(); } else bk.setCustomValidity(''); }); }

  // Measurement: events are pushed to dataLayer. Google Analytics loads only if an ID is set in build.py AND the visitor agrees.
  window.dataLayer = window.dataLayer || [];
  function track(name, p) { window.dataLayer.push(Object.assign({ event: name }, p || {})); if (window.gtag) window.gtag('event', name, p || {}); }
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a'); if (!a) return; var h = a.getAttribute('href') || '';
    if (h.indexOf('wa.me') > -1) track('whatsapp_click', { page: location.pathname });
    else if (h.indexOf('tel:') === 0) track('call_click', { page: location.pathname });
    else if (/\.pdf$/.test(h)) track('brochure_download', { page: location.pathname });
  });
  d.querySelectorAll('form[data-wa]').forEach(function (f) { f.addEventListener('submit', function () { track('enquiry_submit', { page: location.pathname }); }); });
  var gaMeta = d.querySelector('meta[name=ga]'), GA = gaMeta && gaMeta.content;
  function loadGA() { var s = d.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA; d.head.appendChild(s);
    window.gtag = function () { window.dataLayer.push(arguments); }; window.gtag('js', new Date()); window.gtag('config', GA, { anonymize_ip: true }); }
  if (GA) { var c = null; try { c = localStorage.getItem('sd-consent'); } catch (e) {}
    if (c === 'yes') loadGA();
    else if (c !== 'no') { var b = d.createElement('div'); b.className = 'consent'; b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', 'Analytics consent');
      b.innerHTML = '<span>May we count visits to improve this website? No advertising cookies. <a href="/privacy-policy/" style="color:#fff">Privacy</a></span><button class="y" type="button">Yes</button><button type="button">No</button>';
      d.body.appendChild(b); b.addEventListener('click', function (e) { if (e.target.tagName !== 'BUTTON') return; var yes = e.target.className === 'y'; try { localStorage.setItem('sd-consent', yes ? 'yes' : 'no'); } catch (x) {} b.remove(); if (yes) loadGA(); }); } }

  var y = d.getElementById('yr'); if (y) y.textContent = new Date().getFullYear();
})();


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

/* ==== Homepage conversion layer, 30 Nov 2026: tabs, live search preview, quick quote ==== */
(function () {
  var d = document;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WA = '919786888866';
  var each = function (list, fn) { Array.prototype.forEach.call(list, fn); };

  // Tabs: click, arrow keys, Home and End. Fires "tabchange" on the tablist.
  each(d.querySelectorAll('[role=tablist]'), function (tl) {
    var tabs = Array.prototype.slice.call(tl.querySelectorAll('[role=tab]'));
    var select = function (tab, focus, silent) {
      var target = tab.getAttribute('aria-controls');
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        var p = d.getElementById(t.getAttribute('aria-controls'));
        if (p && p.id !== target) p.hidden = true;
      });
      var panel = d.getElementById(target);
      if (panel) { panel.hidden = false; panel.setAttribute('aria-labelledby', tab.id); }
      if (focus) tab.focus();
      if (!silent) tl.dispatchEvent(new CustomEvent('tabchange', { detail: tab }));
    };
    tl.addEventListener('click', function (e) {
      var t = e.target.closest('[role=tab]');
      if (t) select(t);
    });
    tl.addEventListener('keydown', function (e) {
      var i = tabs.indexOf(d.activeElement), n = tabs.length, to = -1;
      if (i < 0) return;
      if (e.key === 'ArrowRight' || e.key === 'ArrowDown') to = (i + 1) % n;
      else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') to = (i - 1 + n) % n;
      else if (e.key === 'Home') to = 0;
      else if (e.key === 'End') to = n - 1;
      if (to > -1) { e.preventDefault(); select(tabs[to], true); }
    });
    select(tl.querySelector('[aria-selected=true]') || tabs[0], false, true);
  });

  // Live search preview: the visitor picks a business and watches it climb the map results.
  var lsp = d.querySelector('[data-lsp]');
  if (lsp) {
    var H = 74, timers = [];
    var you = lsp.querySelector('.sim-row.you');
    var others = Array.prototype.filter.call(lsp.querySelectorAll('.sim-row'), function (r) { return r !== you; });
    var place = function (order) {
      order.forEach(function (el, i) {
        el.style.transform = 'translateY(' + i * H + 'px)';
        el.querySelector('.rk').textContent = i + 1;
      });
    };
    var show = function (tab, animate) {
      timers.forEach(clearTimeout); timers = [];
      var s = tab.dataset;
      lsp.querySelector('.lsp-q').textContent = s.q;
      you.querySelector('b').textContent = s.n;
      you.querySelector('small').textContent = s.a;
      lsp.querySelector('[data-enq]').textContent = s.t;
      each(lsp.querySelectorAll('[data-ai]'), function (p) { p.hidden = p.getAttribute('data-ai') !== s.k; });
      lsp.querySelector('[data-sr]').textContent = 'For the search "' + s.q + '", ' + s.n.charAt(0).toLowerCase() + s.n.slice(1) +
        ' is listed first on Google Maps and named in the AI answer.';
      if (!animate || reduce) { place([you, others[0], others[1]]); you.classList.add('top'); lsp.classList.remove('run'); return; }
      you.classList.remove('top'); lsp.classList.add('run');
      place([others[0], others[1], you]);
      timers.push(setTimeout(function () { place([others[0], you, others[1]]); }, 500));
      timers.push(setTimeout(function () { place([you, others[0], others[1]]); you.classList.add('top'); }, 1150));
      timers.push(setTimeout(function () { lsp.classList.remove('run'); }, 1700));
    };
    var tl = lsp.querySelector('[role=tablist]');
    tl.addEventListener('tabchange', function (e) { show(e.detail, true); });
    if (!reduce) setTimeout(function () { show(tl.querySelector('[aria-selected=true]'), true); }, 1200);
  }

  // Quick quote: one website, one optional monthly plan, optional ads. Sends the selection to WhatsApp.
  var quote = d.querySelector('[data-quote]');
  if (quote) {
    var fmt = function (n) { return '₹' + n.toLocaleString('en-IN'); };
    var onceEl = d.getElementById('q-once'), monthEl = d.getElementById('q-month'), send = d.getElementById('q-send');
    var set = function (el, text) {
      if (el.textContent === text) return;
      el.textContent = text;
      var dd = el.parentNode; dd.classList.remove('bump'); void dd.offsetWidth; dd.classList.add('bump');
    };
    var calc = function () {
      var once = 0, month = 0, from = false, site = [], plans = [];
      each(quote.querySelectorAll('input:checked'), function (i) {
        var v = +i.value; if (!v) return;
        if (i.dataset.t === 'once') {
          once += v; if (i.dataset.from) from = true;
          site.push(i.dataset.n + ' (' + (i.dataset.from ? 'from ' : '') + fmt(v) + ')');
        } else {
          month += v; plans.push(i.dataset.n + ' (' + fmt(v) + ' a month)');
        }
      });
      set(onceEl, (from ? 'from ' : '') + fmt(once));
      set(monthEl, fmt(month));
      var msg = (quote.getAttribute('data-intro') || 'Hello Sisco Digital, here is the quote I built on your website.') +
        '\nWebsite: ' + (site.join(', ') || 'none, I already have one') +
        '\nMonthly marketing: ' + (plans.join(' + ') || 'none for now') +
        '\nPay once: ' + (from ? 'from ' : '') + fmt(once) +
        '\nEach month: ' + fmt(month) +
        '\nPlease confirm this quote.';
      send.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg);
    };
    quote.addEventListener('change', calc); calc();
  }
})();

