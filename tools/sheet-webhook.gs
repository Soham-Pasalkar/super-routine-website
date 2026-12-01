/**
 * Super Routine – website → Google Sheet ("Responses" tab)
 * Handles BOTH the product-page Login form and the /waitlist/ survey.
 *
 * Columns written:
 *   A Person name | B Contact no | C Submitted at (IST) | D Source / referrer | E Page URL
 *
 * Install (keeps the SAME website URL, so nothing on the site changes):
 *   1. Open the sheet → Extensions → Apps Script.
 *   2. Select all the code in Code.gs, delete it, paste this file, Save.
 *   3. Deploy → Manage deployments → pencil (Edit) on the existing Web app
 *      → Version: "New version" → Deploy.  (Do NOT create a new deployment,
 *      or the URL changes.)
 */
const SHEET_NAME = 'Responses';

function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    const raw = (e && e.postData && e.postData.contents) || '{}';
    let p;
    try { p = JSON.parse(raw); } catch (_) { p = (e && e.parameter) || {}; }

    if (p.hp || p.website) return out_({ ok: true }); // honeypot: bots fill it, people don't

    const name = clean_(p.first_name || p.name, 60);
    const digits = String(p.phone || '').replace(/\D/g, '');
    const phone = digits.length > 10 ? digits.slice(-12) : digits; // keep 91 prefix if sent
    if (name.length < 2 || digits.length < 10) return out_({ ok: false, error: 'invalid' });

    const when = Utilities.formatDate(
      p.submitted_at ? new Date(p.submitted_at) : new Date(),
      'Asia/Kolkata', 'M/d/yyyy H:mm:ss');
    const source = clean_(p.source || 'direct', 200);
    const page = clean_(p.page || '', 300);

    lock.waitLock(10000);
    const sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(SHEET_NAME);
    // Phone written as text so leading digits are never lost or turned into a number
    sh.appendRow([name, "'" + phone, when, source, page]);
    return out_({ ok: true });
  } catch (err) {
    return out_({ ok: false, error: 'server' });
  } finally {
    try { lock.releaseLock(); } catch (_) {}
  }
}

function clean_(v, n) {
  return String(v || '')
    .replace(/[\u0000-\u001F\u007F<>]/g, '')
    .trim()
    .replace(/^[=+\-@]+/, '') // blocks spreadsheet formula injection
    .slice(0, n);
}

function out_(o) {
  return ContentService.createTextOutput(JSON.stringify(o))
    .setMimeType(ContentService.MimeType.JSON);
}

/** Optional: run this once from the editor (Run ▶ testRow) to see a dummy row appear. */
function testRow() {
  doPost({ postData: { contents: JSON.stringify({
    first_name: 'Test User (dummy)', phone: '919999999999',
    submitted_at: new Date().toISOString(),
    source: 'TEST · Apps Script editor', page: 'https://www.superroutine.in/'
  }) } });
}
