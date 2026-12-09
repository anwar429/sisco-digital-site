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
