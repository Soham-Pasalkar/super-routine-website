/**
 * SUPER ROUTINE — website signups → "Responses" tab
 * Used by the product-page Login form and the /waitlist/ survey.
 *
 * Columns: A Person name | B Contact no | C Submitted at | D Source / referrer | E Page URL
 *
 * Rules:
 * - A row is ALWAYS written for a valid name + number (no header check can block it).
 * - The same 10-digit number is not added twice (reply: already_registered).
 * - Text that could act as a spreadsheet formula is neutralised.
 */

const SPREADSHEET_ID = '1MfYqSSiV5WDnqlEnwz54Qc3GsdC5dOtVHbrc_nbFDZk';
const SHEET_NAME = 'Responses';
const HEADERS = ['Person name', 'Contact no', 'Submitted at', 'Source / referrer', 'Page URL'];

function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    lock.waitLock(30000);
    const payload = parseIncomingPayload_(e);
    if (!payload) return json_({ ok: false, reason: 'invalid_payload' });
    return json_(saveResponse_(payload));
  } catch (error) {
    console.error('Signup save failed: ' + error);
    return json_({ ok: false, reason: 'server_error' });
  } finally {
    try { lock.releaseLock(); } catch (ignore) {}
  }
}

/** Optional: GET returns the number of unique signups. */
function doGet() {
  try {
    return json_({ ok: true, count: getUniqueContactCount_(getResponsesSheet_()) });
  } catch (error) {
    console.error(error);
    return json_({ ok: false });
  }
}

function parseIncomingPayload_(e) {
  if (!e) return null;
  if (e.postData && e.postData.contents) {
    try {
      const parsed = JSON.parse(String(e.postData.contents).trim());
      if (parsed && typeof parsed === 'object') return parsed;
    } catch (ignore) {}
  }
  if (e.parameter && e.parameter.payload) {
    try { return JSON.parse(e.parameter.payload); } catch (ignore) {}
  }
  if (e.parameter && (e.parameter.first_name || e.parameter.name)) return e.parameter;
  return null;
}

function saveResponse_(payload) {
  if (payload.hp || payload.website) return { ok: true, message: 'ignored' }; // honeypot

  const sheet = getResponsesSheet_();
  const name = clean_(payload.first_name || payload.name, 100);
  const phone = clean_(payload.phone || payload.whatsapp_number, 40);
  const phoneKey = normalizePhone_(phone);

  if (name.length < 2 || phoneKey.length < 10) {
    return { ok: false, reason: 'invalid_contact' };
  }

  const lastRow = sheet.getLastRow();
  if (lastRow > 1) {
    const existing = sheet.getRange(2, 2, lastRow - 1, 1).getDisplayValues().flat();
    if (existing.some(v => normalizePhone_(v) === phoneKey)) {
      return { ok: true, duplicate: true, reason: 'already_registered' };
    }
  }

  sheet.appendRow([
    safeCell_(name),
    "'" + phone.replace(/[^\d+ ]/g, ''),          // kept as text, digits never lost
    parseSubmittedAt_(payload.submitted_at),
    safeCell_(clean_(payload.source, 1000) || 'direct'),
    safeCell_(clean_(payload.page, 2000))
  ]);
  SpreadsheetApp.flush();
  return { ok: true, success: true, message: 'Registration saved.' };
}

/** Never blocks a write: recreates the header row only if row 1 is empty. */
function getResponsesSheet_() {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  let sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) sheet = ss.insertSheet(SHEET_NAME);
  if (sheet.getLastRow() === 0) {
    sheet.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]);
    sheet.setFrozenRows(1);
  }
  return sheet;
}

function parseSubmittedAt_(value) {
  const d = value ? new Date(value) : new Date();
  return isNaN(d.getTime()) ? new Date() : d;
}

function getUniqueContactCount_(sheet) {
  const lastRow = sheet.getLastRow();
  if (lastRow < 2) return 0;
  const set = new Set(sheet.getRange(2, 2, lastRow - 1, 1).getDisplayValues().flat()
    .map(normalizePhone_).filter(n => n.length >= 10));
  return set.size;
}

function normalizePhone_(value) {
  const digits = String(value == null ? '' : value).replace(/\D/g, '');
  return digits.length >= 10 ? digits.slice(-10) : digits;
}

function clean_(value, maxLength) {
  return String(value == null ? '' : value)
    .replace(/[\u0000-\u001F\u007F<>]/g, '').trim().slice(0, maxLength);
}

function safeCell_(value) {
  const text = clean_(value, 2000);
  return /^[=+@\-]/.test(text) ? "'" + text : text;
}

function json_(data) {
  return ContentService.createTextOutput(JSON.stringify(data))
    .setMimeType(ContentService.MimeType.JSON);
}

/** Editor test: Run ▶ testRow. Adds one dummy row (number 9999999999). */
function testRow() {
  const out = saveResponse_({
    first_name: 'Test User (dummy)', phone: '919999999999',
    submitted_at: new Date().toISOString(),
    source: 'TEST · Apps Script editor', page: 'https://www.superroutine.in/'
  });
  console.log(JSON.stringify(out));
}
