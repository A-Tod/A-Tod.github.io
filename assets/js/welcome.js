/* ===== חלון הרשמה: 15% על ההזמנה הראשונה =====================================
   פעיל מ-1.12.2026 (אחרי סוף הבלאק פריידי). מופיע 8 שניות אחרי הכניסה.
   אחרי סגירה: לא מופיע שוב 7 ימים. אחרי הרשמה מוצלחת: לא מופיע שוב בדפדפן הזה.
   ההרשמה נשלחת ל-webhook של Make (אותו מנגנון של הבלאק פריידי), עם קמפיין welcome15.
   הודעת ההצלחה מוצגת רק אחרי תשובה חיובית מהשרת.
   ההסכמה לדיוור שיווקי נשלחת בנפרד מבקשת הקוד.
   גם טופס ה-10% שבפוטר עובר להצעת ה-15% ולאותו מנגנון.
   בדיקה לפני המועד: להוסיף welcometest=1 לכתובת (מציג מיד, בלי זיכרון סגירה).
============================================================================== */
(() => {
'use strict';

const ENDPOINT = 'https://hook.eu2.make.com/y76so83sptz4iv3wei11vr9pkn3hknnq';
const CAMPAIGN = 'welcome15';
const START = Date.parse('2026-12-01T00:00:00+02:00');
const DELAY = 8000;
const SNOOZE = 7 * 24 * 60 * 60 * 1000;
const K_DONE = 'atod_welcome_done';
const K_CLOSED = 'atod_welcome_closed';
const MARKETING_TEXT = 'אשמח לקבל גם עדכונים על דגמים חדשים ומבצעים מ-A-Tod.';
const IMG = 'assets/img/177757_a844bac1b74943dfba717a8ee7a2e8a6.jpg';

let test = false;
try { test = new URLSearchParams(location.search).get('welcometest') === '1'; } catch (_) {}
if (!test && Date.now() < START) return;

const ls = {
  get: k => { try { return localStorage.getItem(k); } catch (_) { return null; } },
  set: (k, v) => { try { localStorage.setItem(k, v); } catch (_) {} }
};
const validMail = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(String(v).trim());

/* מקור ההגעה: utm מהכתובת או מהביקור הראשון בסשן, אחרת ה-referrer */
function origin() {
  const o = {};
  try {
    const q = new URLSearchParams(location.search);
    ['utm_source', 'utm_medium', 'utm_campaign', 'gclid', 'fbclid'].forEach(k => { if (q.get(k)) o[k] = q.get(k); });
    if (Object.keys(o).length) sessionStorage.setItem('atod_origin', JSON.stringify(o));
    const saved = JSON.parse(sessionStorage.getItem('atod_origin') || '{}');
    Object.assign(o, saved, o);
    if (!sessionStorage.getItem('atod_ref')) sessionStorage.setItem('atod_ref', document.referrer || '');
    o.referrer = sessionStorage.getItem('atod_ref') || '';
  } catch (_) {}
  return o;
}
origin();

async function save(email, marketing, source) {
  const now = new Date().toISOString();
  const res = await fetch(ENDPOINT, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(Object.assign({
      campaign: CAMPAIGN,
      email: email,
      source: source,
      wantsCode: true,
      marketingConsent: !!marketing,
      marketingConsentText: marketing ? MARKETING_TEXT : '',
      marketingConsentAt: marketing ? now : '',
      ts: now,
      pageUrl: location.href,
      pagePath: location.pathname
    }, origin()))
  });
  if (!res.ok) throw new Error('http ' + res.status);
  ls.set(K_DONE, now);
  try { window.atodTrack && window.atodTrack('bf_signup', { method: source, item_name: 'welcome15' }); } catch (_) {}
}

const OK = 'נרשמתם. קוד ההנחה האישי יישלח אליכם למייל.';
const ERR_MAIL = 'כתובת המייל אינה תקינה. אפשר לתקן ולנסות שוב.';
const ERR_SAVE = 'ההרשמה לא נשמרה. אפשר לנסות שוב.';

/* ---------- עיצוב ---------- */
const css = `
#atod-welcome{box-sizing:border-box;width:min(460px,calc(100vw - 32px));max-height:calc(100dvh - 32px);padding:0;border:0;border-radius:12px;overflow:auto;background:#fff;color:#212121;font-family:Heebo,system-ui,sans-serif;text-align:center}
#atod-welcome::backdrop{background:rgb(0 0 0 / 48%)}
.atod-welcome__photo{display:block;width:100%;aspect-ratio:1.87;object-fit:cover;object-position:center 82%}
.atod-welcome__close{position:absolute;top:12px;left:12px;width:44px;height:44px;padding:0;border:0;border-radius:50%;background:#fff;color:#212121;font:28px/1 Heebo,system-ui,sans-serif;cursor:pointer}
.atod-welcome__body{padding:22px clamp(20px,7vw,36px) 24px;background:#fff}
#atod-welcome-title{margin:0;font-weight:200;line-height:1.2}
#atod-welcome-title span{display:block;font-size:clamp(36px,10vw,50px)}
#atod-welcome-title span+span{margin-top:4px;font-size:clamp(25px,7vw,34px)}
.atod-welcome__intro{margin:16px 0 12px;font-size:16px}
#atod-welcome-email{box-sizing:border-box;display:block;width:100%;min-height:48px;padding:10px 4px;border:0;border-bottom:1px solid #888;border-radius:0;background:transparent;color:#212121;font:inherit;font-size:16px;text-align:left;direction:ltr}
#atod-welcome-email::placeholder{color:#666;direction:rtl;text-align:right}
#atod-welcome-email:focus-visible{outline:2px solid #54565B;outline-offset:3px}
.atod-welcome__consent{display:flex;gap:8px;align-items:flex-start;margin-top:12px;text-align:right;font-size:13px;color:#555;line-height:1.4;cursor:pointer}
.atod-welcome__consent input{margin:2px 0 0;accent-color:#54565B}
.atod-welcome__submit{width:100%;min-height:48px;margin-top:12px;border:0;border-radius:999px;background:#54565B;color:#fff;font:inherit;cursor:pointer}
.atod-welcome__submit:hover{background:#45474C}
.atod-welcome__submit:disabled{opacity:.7;cursor:default}
.atod-welcome__terms,.atod-welcome__status{color:#666;font-size:13px}
.atod-welcome__terms{margin:16px 0 0}
.atod-welcome__terms a{color:inherit}
.atod-welcome__status{margin:12px 0 0}
.atod-welcome__status[data-kind="ok"]{color:#212121;font-size:16px}
.atod-welcome__status[data-kind="err"]{color:#a33}
.atod-welcome__status:empty{display:none}
.atod-welcome__sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
`;

const html = `
<dialog id="atod-welcome" dir="rtl" lang="he" aria-labelledby="atod-welcome-title">
  <button type="button" class="atod-welcome__close" aria-label="סגירה" data-atod-close>×</button>
  <img class="atod-welcome__photo" src="${IMG}" alt="מנורת Holo דולקת על מדף לצד פרחים וקערת מתכת">
  <div class="atod-welcome__body">
    <h2 id="atod-welcome-title"><span><bdi dir="ltr">15%</bdi> הנחה</span><span>על ההזמנה הראשונה</span></h2>
    <p class="atod-welcome__intro">הירשמו וקבלו קוד הנחה אישי למייל.</p>
    <form id="atod-welcome-form" novalidate>
      <label class="atod-welcome__sr-only" for="atod-welcome-email">כתובת המייל שלכם</label>
      <input id="atod-welcome-email" name="email" type="email" inputmode="email" autocomplete="email" placeholder="כתובת המייל שלכם" required>
      <label class="atod-welcome__consent"><input type="checkbox" name="marketing"><span>אשמח לקבל גם עדכונים על דגמים חדשים ומבצעים</span></label>
      <button class="atod-welcome__submit" type="submit">שלחו לי את הקוד</button>
    </form>
    <p class="atod-welcome__status" role="status" aria-live="polite"></p>
    <p class="atod-welcome__terms">קוד אישי לשימוש חד־פעמי. תקף על גופי תאורה במחיר מלא. <a href="privacy.html">מדיניות הפרטיות</a></p>
  </div>
</dialog>`;

function status(el, kind, text) { el.setAttribute('data-kind', kind); el.textContent = text; }

/* ---------- טופס הפוטר: 10% ← 15%, אותו מנגנון ---------- */
function wireFooter() {
  const form = document.querySelector('#news-form');
  if (!form) return;
  const box = form.closest('div');
  const h = box && box.querySelector('.news__h');
  if (h) h.textContent = '15% הנחה על ההזמנה הראשונה';
  const btn = form.querySelector('button[type="submit"]');
  if (btn) btn.textContent = 'שלחו לי קוד';
  const terms = box && box.querySelector('.news__terms');
  if (terms) terms.innerHTML = 'קוד אישי לשימוש חד־פעמי. ללקוחות חדשים, על גופי תאורה במחיר מלא. ההרשמה אינה מצטרפת לדיוור שיווקי. <a href="privacy.html">מדיניות הפרטיות</a>.';
  const msg = box && box.querySelector('.news__msg');
  const input = form.querySelector('input[type="email"]');

  // תופס את השליחה לפני הקוד הישן (שפותח חלון מייל) ועוצר אותו
  document.addEventListener('submit', async e => {
    if (e.target !== form) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    const v = input ? input.value.trim() : '';
    if (!validMail(v)) { if (msg) msg.textContent = ERR_MAIL; return; }
    if (btn) btn.disabled = true;
    if (msg) msg.textContent = 'שומר…';
    try {
      await save(v, false, 'footer');
      form.hidden = true; form.style.display = 'none';
      if (msg) msg.textContent = OK;
    } catch (_) {
      if (btn) btn.disabled = false;
      if (msg) msg.textContent = ERR_SAVE;
    }
  }, true);
}

/* ---------- החלון ---------- */
function wirePopup() {
  if (typeof HTMLDialogElement !== 'function') return;
  if (!test) {
    if (ls.get(K_DONE)) return;
    const closed = +ls.get(K_CLOSED) || 0;
    if (closed && Date.now() - closed < SNOOZE) return;
  }
  const st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);
  document.body.insertAdjacentHTML('beforeend', html);

  const dlg = document.getElementById('atod-welcome');
  const form = document.getElementById('atod-welcome-form');
  const mail = document.getElementById('atod-welcome-email');
  const btn = form.querySelector('.atod-welcome__submit');
  const msg = dlg.querySelector('.atod-welcome__status');
  let done = false;

  function close() { if (dlg.open) dlg.close(); }
  dlg.addEventListener('close', () => { if (!done && !test) ls.set(K_CLOSED, String(Date.now())); });
  dlg.querySelector('[data-atod-close]').addEventListener('click', close);
  dlg.addEventListener('click', e => { if (e.target === dlg) close(); });
  mail.addEventListener('input', () => { msg.textContent = ''; mail.removeAttribute('aria-invalid'); });

  form.addEventListener('submit', async e => {
    e.preventDefault();
    const v = mail.value.trim();
    if (!validMail(v)) { mail.setAttribute('aria-invalid', 'true'); status(msg, 'err', ERR_MAIL); mail.focus(); return; }
    const label = btn.textContent;
    btn.disabled = true; btn.textContent = 'שומר…'; msg.textContent = '';
    try {
      await save(v, form.querySelector('[name="marketing"]').checked, 'popup');
      done = true;
      form.hidden = true; form.style.display = 'none';
      status(msg, 'ok', OK);
    } catch (_) {
      btn.disabled = false; btn.textContent = label;
      status(msg, 'err', ERR_SAVE);
    }
  });

  setTimeout(() => {
    if (document.querySelector('dialog[open]')) return;
    try { dlg.showModal(); } catch (_) {}
  }, test ? 300 : DELAY);
}

function init() { wireFooter(); wirePopup(); }
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
else init();
})();
