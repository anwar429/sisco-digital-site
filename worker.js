// Sisco Digital: live website check. Only /api/audit reaches this script; every other path is served as a static file.
// It asks Google PageSpeed Insights to test the address on a phone and returns a small summary. Nothing is stored.
export default {
  async fetch(req, env) {
    const u = new URL(req.url);
    if (u.pathname !== '/api/audit') return env.ASSETS.fetch(req);
    const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });
    let t = (u.searchParams.get('url') || '').trim();
    if (!t) return json({ error: 'Enter a website address.' }, 400);
    if (!/^https?:\/\//i.test(t)) t = 'https://' + t;
    let target;
    try { target = new URL(t); } catch (e) { return json({ error: 'That does not look like a website address.' }, 400); }
    const h = target.hostname;
    if (!/^[a-z0-9.-]+\.[a-z]{2,}$/i.test(h) || t.length > 200) return json({ error: 'That does not look like a public website address.' }, 400);
    const api = new URL('https://www.googleapis.com/pagespeedonline/v5/runPagespeed');
    api.searchParams.set('url', target.origin + target.pathname); api.searchParams.set('strategy', 'mobile');
    ['performance', 'accessibility', 'best-practices', 'seo'].forEach((c) => api.searchParams.append('category', c));
    if (env.PSI_KEY) api.searchParams.set('key', env.PSI_KEY);
    try {
      const r = await fetch(api, { signal: AbortSignal.timeout(55000) });
      if (!r.ok) return json({ error: 'The live check is busy right now. Send the address on WhatsApp and we will review it by hand.' }, 502);
      const d = await r.json(), L = d.lighthouseResult || {}, c = L.categories || {}, a = L.audits || {};
      const s = (k) => (c[k] && c[k].score != null ? Math.round(c[k].score * 100) : null), v = (k) => (a[k] && a[k].displayValue) || null;
      return json({ url: L.finalDisplayedUrl || target.href, scores: { speed: s('performance'), access: s('accessibility'), practice: s('best-practices'), seo: s('seo') },
        lcp: v('largest-contentful-paint'), cls: v('cumulative-layout-shift'), tbt: v('total-blocking-time'), weight: v('total-byte-weight'), tested: 'Mobile test by Google PageSpeed Insights' });
    } catch (e) { return json({ error: 'The check took too long. Send the address on WhatsApp and we will review it by hand.' }, 504); }
  }
};
