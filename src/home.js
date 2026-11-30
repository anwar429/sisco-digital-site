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
