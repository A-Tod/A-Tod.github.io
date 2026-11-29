import glob, re, sys

JS = 'assets/js/blackfriday.js'
t = open(JS, encoding='utf-8').read()

old_init = "function init(){\nwireShrink();"
m = re.search(r'function init\(\)\{\s*wireShrink\(\);', t)
if not m:
    sys.exit('FAIL init')
indent_block = m.group(0)
new_init = indent_block.replace('wireShrink();', '''/* המבצע נגמר: הבאנר בעמוד הדגמים ובלוק המבצע בדף המוצר יורדים מעצמם.
   טופס ה-10% בפוטר חוזר מעצמו, כי wireLiveSale מסתיר אותו רק כשהמבצע פעיל.
   בדיקה לפני המועד: להוסיף bfended=1 לכתובת. */
if(saleEnded()){
document.querySelectorAll('.bf-hero, .bf-pdp').forEach(el => { el.hidden = true; el.style.display = 'none'; });
} else {
wireShrink();
}''', 1)
t = t.replace(indent_block, new_init, 1)

helper = '''/* ---------- סיום המבצע ---------- */
const SALE_END = Date.parse('2026-11-30T23:59:59+02:00');
function saleEnded(){
try{ if(new URLSearchParams(location.search).get('bfended') === '1') return true; }catch(_){}
return Date.now() > SALE_END;
}

/* ---------- הפעלה ---------- */'''
if t.count('/* ---------- הפעלה ---------- */') != 1:
    sys.exit('FAIL marker')
t = t.replace('/* ---------- הפעלה ---------- */', helper, 1)
open(JS, 'w', encoding='utf-8').write(t)

n = 0
for f in glob.glob('*.html'):
    h = open(f, encoding='utf-8').read()
    if 'blackfriday.js?v5' in h:
        open(f, 'w', encoding='utf-8').write(h.replace('blackfriday.js?v5', 'blackfriday.js?v6'))
        n += 1
print('bumped', n)
if n < 13:
    sys.exit('FAIL bump count %d' % n)
