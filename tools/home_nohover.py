import re, sys

P = 'index.html'
t = open(P, encoding='utf-8').read()
m = re.search(r'<section class="wrap home-picks">.*?</section>', t, re.S)
if not m:
    sys.exit('FAIL section')
sec = m.group(0)
new, k = re.subn(r'(<img src="[^"]+" alt="[^"]+" loading="lazy">)<img src="[^"]+" alt="" loading="lazy">', r'\1', sec)
if k != 4:
    sys.exit('FAIL expected 4 hover images, got %d' % k)
t = t.replace(sec, new)
open(P, 'w', encoding='utf-8').write(t)
print('ok', k)
