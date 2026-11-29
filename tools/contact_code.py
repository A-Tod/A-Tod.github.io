import re, sys

P = 'contact.html'
t = open(P, encoding='utf-8').read()

FIELD = '''<div class="field">
          <label for="f-code">קוד הנחה (אם יש)</label>
          <input id="f-code" name="code" type="text" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="ATOD15-XXXXX" dir="ltr" style="text-align:right">
          <span class="field__err"></span>
        </div>
        '''

t, k = re.subn(r'(<div class="field">\s*<label for="f-msg")', lambda m: FIELD + m.group(1), t, count=1)
if k != 1:
    sys.exit('FAIL field')

JS = '''<script>
/* קוד הנחה בטופס ההזמנה: מצורף לגוף הפנייה ונרשם בגיליון (campaign redeem15) */
(function(){
var form=document.getElementById('contact-form'), inp=document.getElementById('f-code');
if(!form||!inp) return;
var HOOK='https://hook.eu2.make.com/y76so83sptz4iv3wei11vr9pkn3hknnq';
var box=inp.closest('.field'), err=box&&box.querySelector('.field__err');
function setErr(m){ if(box) box.dataset.error=m?'true':'false'; if(err) err.textContent=m||''; }
inp.addEventListener('input',function(){ setErr(''); });
document.addEventListener('submit',function(e){
  if(e.target!==form) return;
  var code=(inp.value||'').trim().toUpperCase().replace(/\\s+/g,'');
  if(!code){ setErr(''); return; }
  if(!/^ATOD15-[A-Z0-9]{4,6}$/.test(code)){
    e.preventDefault(); e.stopImmediatePropagation();
    setErr('הקוד לא בפורמט הנכון. הוא מופיע במייל ששלחנו, למשל ATOD15-1A2B3');
    inp.focus(); return;
  }
  setErr('');
  var msg=document.getElementById('f-msg');
  if(msg && msg.value.indexOf(code)<0) msg.value=(msg.value?msg.value+'\\n\\n':'')+'קוד הנחה: '+code;
  var mail=document.getElementById('f-mail');
  try{
    fetch(HOOK,{method:'POST',headers:{'Content-Type':'application/json'},keepalive:true,body:JSON.stringify({
      campaign:'redeem15', email:mail?mail.value.trim():'', modelId:'contact-order', modelName:code,
      source:'contact', ts:new Date().toISOString(), pageUrl:location.href, pagePath:location.pathname })});
  }catch(_){}
},true);
})();
</script>
'''
t, k = re.subn(r'(<script src="assets/js/welcome\.js\?v1"></script>\n)', lambda m: m.group(1) + JS, t, count=1)
if k != 1:
    sys.exit('FAIL js')
open(P, 'w', encoding='utf-8').write(t)
print('ok')
