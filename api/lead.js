// Receives a signup from the website, writes it to the Google Sheet through the
// Apps Script web app, and only reports success once the sheet confirms the write.
// Failures are logged (without names or numbers) and returned as 502 so the page
// can offer the WhatsApp fallback instead of silently losing the lead.
const ENDPOINT = process.env.SHEET_ENDPOINT ||
  'https://script.google.com/macros/s/AKfycbyMRQyWq9Ju2evRYLQQa7RuwrSKNQ7B4rOBm8hAWiDkCXG5XeklnPxgoWKFIrxaHajveg/exec';

const clean = (v, n) => String(v == null ? '' : v)
  .replace(/[\u0000-\u001F\u007F<>]/g, '').trim().replace(/^[=+\-@]+/, '').slice(0, n);

// Only these extra fields may reach the sheet. Anything else a caller adds is dropped.
const TEXT_FIELDS = ['q2_supplement_form', 'q3_pack_format', 'q4_sachet_type', 'q5_packaging'];
const MAX_BODY = 10000;

const price = (v) => {
  const n = Math.round(Number(v));
  return v !== '' && v != null && Number.isFinite(n) && n >= 0 && n <= 100000 ? n : '';
};
const when = (v) => {
  const d = new Date(typeof v === 'string' ? v.slice(0, 40) : NaN);
  return Number.isNaN(d.getTime()) ? new Date().toISOString() : d.toISOString();
};

// Only our own pages may post here. Browsers always send Origin on a POST.
const fromOurSite = (req) => {
  if (req.headers['sec-fetch-site'] === 'cross-site') return false;
  const o = req.headers.origin;
  if (!o) return true;
  try {
    const h = new URL(o).host;
    return h === 'superroutine.in' || h === 'www.superroutine.in' || h === req.headers.host;
  } catch (_) { return false; }
};

// Best-effort limit, kept in this server instance's memory. Roomy, because many
// phones on one mobile network can share an IP address.
const WINDOW = 60000, MAX_HITS = 10, hits = new Map();
const tooMany = (ip) => {
  const now = Date.now();
  if (hits.size > 5000) hits.clear();
  const list = (hits.get(ip) || []).filter((t) => now - t < WINDOW);
  list.push(now); hits.set(ip, list.slice(-MAX_HITS - 1));
  return list.length > MAX_HITS;
};

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') { res.status(405).json({ ok: false }); return; }

  if (!fromOurSite(req)) { res.status(403).json({ ok: false }); return; }
  if (Number(req.headers['content-length'] || 0) > MAX_BODY) { res.status(413).json({ ok: false }); return; }
  if (tooMany(String(req.headers['x-real-ip'] || 'unknown'))) {
    res.setHeader('Retry-After', '60'); res.status(429).json({ ok: false }); return;
  }

  let b;
  try { b = req.body; } catch (_) { b = {}; } // malformed JSON
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch (_) { b = {}; } }
  if (!b || typeof b !== 'object') b = {};

  if (b.hp) { res.status(200).json({ ok: true }); return; } // honeypot
  const name = clean(b.first_name, 60);
  const digits = String(b.phone || '').replace(/\D/g, '');
  if (name.length < 2 || digits.length < 10 || digits.length > 13) {
    res.status(400).json({ ok: false, error: 'invalid' }); return;
  }
  const payload = {
    submitted_at: when(b.submitted_at),
    q1_interested_in: (Array.isArray(b.q1_interested_in) ? b.q1_interested_in : []).slice(0, 12).map((v) => clean(v, 60)),
    q6_price_min_inr: price(b.q6_price_min_inr), q6_price_max_inr: price(b.q6_price_max_inr),
    first_name: name, phone: digits, hp: '',
    source: clean(b.source, 200), page: clean(b.page, 300),
  };
  TEXT_FIELDS.forEach((k) => { payload[k] = clean(b[k], 60); });

  try {
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), 15000);
    const r = await fetch(ENDPOINT, {
      method: 'POST', redirect: 'follow', signal: ctrl.signal,
      headers: { 'Content-Type': 'text/plain;charset=utf-8' },
      body: JSON.stringify(payload),
    });
    clearTimeout(timer);
    const text = await r.text();
    let json = null; try { json = JSON.parse(text); } catch (_) {}
    let ok = r.ok;
    if (json && json.ok === false) ok = false;            // script said no
    if (!json && /<html|<!doctype/i.test(text)) ok = false; // script crashed / login page
    if (!ok) {
      console.error('sheet write failed', r.status, text.slice(0, 400).replace(/\d{6,}/g, '#'));
      res.status(502).json({ ok: false }); return;
    }
    res.status(200).json({ ok: true });
  } catch (e) {
    console.error('sheet unreachable', e && e.message);
    res.status(502).json({ ok: false });
  }
};
