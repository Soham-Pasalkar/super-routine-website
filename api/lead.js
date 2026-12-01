// Receives a signup from the website, writes it to the Google Sheet through the
// Apps Script web app, and only reports success once the sheet confirms the write.
// Failures are logged (without names or numbers) and returned as 502 so the page
// can offer the WhatsApp fallback instead of silently losing the lead.
const ENDPOINT = process.env.SHEET_ENDPOINT ||
  'https://script.google.com/macros/s/AKfycbyMRQyWq9Ju2evRYLQQa7RuwrSKNQ7B4rOBm8hAWiDkCXG5XeklnPxgoWKFIrxaHajveg/exec';

const clean = (v, n) => String(v == null ? '' : v)
  .replace(/[\u0000-\u001F\u007F<>]/g, '').trim().replace(/^[=+\-@]+/, '').slice(0, n);

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') { res.status(405).json({ ok: false }); return; }

  let b = req.body;
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch (_) { b = {}; } }
  if (!b || typeof b !== 'object') b = {};

  if (b.hp) { res.status(200).json({ ok: true }); return; } // honeypot
  const name = clean(b.first_name, 60);
  const digits = String(b.phone || '').replace(/\D/g, '');
  if (name.length < 2 || digits.length < 10 || digits.length > 13) {
    res.status(400).json({ ok: false, error: 'invalid' }); return;
  }
  const payload = Object.assign({}, b, {
    first_name: name, phone: digits,
    source: clean(b.source, 200), page: clean(b.page, 300),
    submitted_at: b.submitted_at || new Date().toISOString(),
  });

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
