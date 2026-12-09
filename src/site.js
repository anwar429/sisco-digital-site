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

  // Short enquiry flow (form[data-steps]): one step on screen at a time, with the WhatsApp message shown before it is sent
  d.querySelectorAll('form[data-steps]').forEach(function (f) {
    var st = [].slice.call(f.querySelectorAll('.stp')), i = 0, bar = f.querySelector('.stp-bar b'), lab = f.querySelector('.stp-n'), prev = f.querySelector('[data-prev]');
    var draft = function () {
      var lines = [f.getAttribute('data-wa')];
      [].forEach.call(f.elements, function (el) { if (el.name && el.value) lines.push(el.getAttribute('data-label') + ': ' + el.value); });
      if (prev) prev.textContent = lines.join('\n');
    };
    var show = function (n, focus) {
      i = Math.max(0, Math.min(st.length - 1, n));
      st.forEach(function (x, k) { x.hidden = k !== i; });
      if (bar) bar.style.width = ((i + 1) / st.length * 100) + '%';
      if (lab) lab.textContent = 'Step ' + (i + 1) + ' of ' + st.length;
      draft();
      if (focus) { var t = st[i].querySelector('input,select,button'); if (t) t.focus({ preventScroll: true }); }
    };
    f.addEventListener('click', function (e) {
      var t = e.target.closest('[data-opt],[data-next],[data-back]'); if (!t) return;
      if (t.hasAttribute('data-opt')) {
        f.elements.need.value = t.getAttribute('data-opt');
        f.querySelectorAll('[data-opt]').forEach(function (x) { x.setAttribute('aria-pressed', x === t ? 'true' : 'false'); });
        show(1, true);
      } else show(i + (t.hasAttribute('data-next') ? 1 : -1), true);
    });
    f.addEventListener('keydown', function (e) { if (e.key === 'Enter' && i < st.length - 1 && e.target.tagName === 'INPUT') { e.preventDefault(); show(i + 1, true); } });
    f.addEventListener('input', draft);
    show(0);
  });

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
