import glob, sys

n = 0
for f in sorted(glob.glob('product-*.html')):
    t = open(f, encoding='utf-8').read()
    anchor = '#dims{scroll-margin-top:96px}\n'
    if anchor not in t:
        sys.exit('FAIL anchor ' + f)
    if '.pdp__info .wa-ask{' in t:
        continue
    t = t.replace(anchor, anchor + '.pdp__info .wa-ask{font-size:16px;line-height:1.5}\n', 1)
    open(f, 'w', encoding='utf-8').write(t)
    n += 1
print('pages', n)
if n != 12:
    sys.exit('FAIL expected 12')
