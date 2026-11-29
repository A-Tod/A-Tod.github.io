import glob, re, sys

TAG = '<script src="assets/js/welcome.js?v1"></script>\n'
n = 0
for f in sorted(glob.glob('*.html')):
    t = open(f, encoding='utf-8').read()
    if 'welcome.js' in t or 'assets/js/main.js' not in t:
        continue
    t2, k = re.subn(r'(<script src="assets/js/main\.js\?v\d+"></script>\n)', lambda m: m.group(1) + TAG, t, count=1)
    if k != 1:
        sys.exit('FAIL ' + f)
    open(f, 'w', encoding='utf-8').write(t2)
    n += 1
print('pages', n)
if n < 25:
    sys.exit('FAIL too few pages %d' % n)
