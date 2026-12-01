/**
 * Super Routine – website → Google Sheet ("Responses" tab)
 *
 * Receives BOTH forms on superroutine.in:
 *   - the product-page Login (name + mobile)
 *   - the founding-list survey at /waitlist/
 * and writes one row per entry:
 *   A Person name | B Contact no | C Submitted at (IST) | D Source / referrer | E Page URL
 *
 * Install (keeps the same URL, so the website needs no change):
 *   1. In the sheet: Extensions → Apps Script.
 *   2. Replace everything in Code.gs with this file → Save.
 *   3. Deploy → Manage deployments → select the existing Web app → ✏️ Edit
 *      → Version: "New version" → Deploy.  (Execute as: Me · Who has access: Anyone)
 */
const SHEET_NAME = 'Responses';
const HEADERS = ['Person name', 'Contact no', 'Submitted at', 'Source / referrer', 'Page URL'];

function doPost(e) {
  try {
    let p = {};
    const raw = e && e.postData && e.postData.contents;
    if (raw) { try { p = JSON.parse(raw); } catch (_) { p = (e && e.parameter) || {}; } }
    else p = (e && e.parameter) || {};

    if (p.hp || p.website) return out_({ ok: true }); // honeypot: bots fill it, people don't

    const name = clean_(p.first_name || p.name, 60);
    let digits = String(p.phone || '').replace(/\D/g, '');
    if (digits.length === 12 && digits.indexOf('91') === 0) digits = digits.slice(2);
    if (digits.length === 11 && digits.charAt(0) === '0') digits = digits.slice(1);
    if (name.length < 2 || !/^[6-9]\d{9}$/.test(digits)) return out_({ ok: false, error: 'invalid' });

    const when = Utilities.formatDate(
      p.submitted_at ? new Date(p.submitted_at) : new Date(), 'Asia/Kolkata', 'M/d/yyyy H:mm:ss');
    const source = clean_(p.source || 'direct', 200);
    const page = clean_(p.page || '', 300);

    const lock = LockService.getScriptLock();
    lock.waitLock(10000);
    try {
      const ss = SpreadsheetApp.getActiveSpreadsheet();
      const sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
      if (sh.getLastRow() === 0) sh.appendRow(HEADERS);
      // Leading apostrophe keeps the number as text (no lost digits, no formula)
      sh.appendRow([name, "'+91 " + digits, when, source, page]);
    } finally {
      lock.releaseLock();
    }
    return out_({ ok: true });
  } catch (err) {
    return out_({ ok: false, error: 'server' });
  }
}

/** Run once from the editor (▶ testRow) to check it writes correctly, then delete the test row. */
function testRow() {
  return doPost({ postData: { contents: JSON.stringify({
    first_name: 'Test Entry', phone: '919999999999',
    submitted_at: new Date().toISOString(), source: 'Apps Script test', page: 'https://www.superroutine.in/'
  }) } });
}

function clean_(v, n) {
  return String(v == null ? '' : v)
    .replace(/[\u0000-\u001F\u007F<>]/g, '')
    .trim()
    .replace(/^[=+\-@]+/, '') // stop spreadsheet formula injection
    .slice(0, n);
}

function out_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
