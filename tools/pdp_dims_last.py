import re, sys, glob

SVG = ('<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" '
       'stroke-width="1.3" aria-hidden="true"><rect x="2.5" y="8" width="19" height="8" rx="1"/>'
       '<path d="M6.5 8v3M10 8v4.5M13.5 8v3M17 8v4.5"/></svg>')

CSS = ('.pdp__pricerow{display:flex;align-items:center;gap:16px;flex-wrap:wrap;margin-top:34px}\n'
       '.pdp__pricerow .pdp__price{margin:0;padding:0;line-height:1}\n'
       '.pdp__dimlink{display:inline-flex;align-items:center;gap:8px;font-family:var(--f-he);font-weight:400;'
       'font-size:15px;line-height:1;color:var(--ink);text-decoration:none;border:1px solid rgba(46,37,31,.35);'
       'border-radius:100px;padding:9px 14px 9px 16px;background:#fff;transition:background .2s,border-color .2s,color .2s}\n'
       '.pdp__dimlink:hover{background:var(--ink);border-color:var(--ink);color:#fff}\n'
       '#dims{scroll-margin-top:96px}\n')

JS = '''<script>
(function(){var a=document.querySelector('[data-dimlink]'),s=document.getElementById('dims');if(!a||!s)return;
a.addEventListener('click',function(e){e.preventDefault();var sm=!matchMedia('(prefers-reduced-motion:reduce)').matches;
var wide=window.innerWidth>960;s.scrollIntoView({behavior:sm?'smooth':'auto',block:wide?'center':'start',inline:'nearest'});});})();
</script>
'''

def fail(f, m):
    sys.exit('FAIL ' + f + ': ' + m)

def lazy(tag):
    tag = tag.replace(' fetchpriority="high"', '')
    if 'loading="lazy"' not in tag:
        tag = tag[:-1] + ' loading="lazy">'
    return tag

def eager(tag):
    return tag.replace(' loading="lazy"', '')

done = []
for f in sorted(glob.glob('product-*.html')):
    t = open(f, encoding='utf-8').read()
    if 'pdp__track' not in t:
        print('skip', f); continue
    m = re.search(r'(<div class="pdp__track">\n?)(.*?)(\n?[ \t]*</div>\s*<div class="pdp__galfoot">)', t, re.S)
    if not m: fail(f, 'track')
    inner = m.group(2)
    sm = re.search(r'[ \t]*<div class="pdp__stage">.*?<button class="dimbtn"[^>]*>[^<]*</button>\s*</div>', inner, re.S)
    if not sm: fail(f, 'stage')
    stage = sm.group(0)
    shots = [(x.start(), x.group(0).strip()) for x in re.finditer(r'[ \t]*<img class="pdp__shot"[^>]*>', inner)]
    before = [s for p, s in shots if p < sm.start()]
    after = [s for p, s in shots if p > sm.start()]
    if len(before) + len(after) + 1 != len(re.findall(r'<img class="pdp__shot"|<div class="pdp__stage"', inner)):
        fail(f, 'count')
    order = ([after[0]] + before + after[1:]) if after else before
    if not order: fail(f, 'no shots')
    order = [eager(order[0])] + [lazy(x) for x in order[1:]]

    # stage: dims always on, no button, id for the link, lazy image
    st = stage.strip()
    st = st.replace('<div class="pdp__stage">', '<div class="pdp__stage" id="dims">', 1)
    st, k = re.subn(r'\s*<button class="dimbtn"[^>]*>[^<]*</button>', '', st)
    if k != 1: fail(f, 'btn')
    st, k = re.subn(r'(<div class="dims" data-dims aria-hidden="true")>', r'\1 data-on>', st)
    if k != 1: fail(f, 'dims')
    im = re.search(r'<img data-stage[^>]*>', st, re.S)
    if not im: fail(f, 'stage img')
    tag = im.group(0)
    ds = re.search(r'data-dim-src="([^"]+)"', tag)
    if ds:
        tag = re.sub(r'src="[^"]+"', 'src="' + ds.group(1) + '"', tag, count=1)
    tag = lazy(tag)
    st = st.replace(im.group(0), tag)

    new_inner = '\n'.join(order + [st])
    t = t[:m.start(2)] + new_inner + t[m.end(2):]

    # price row + button
    t, k = re.subn(r'(<div class="pdp__price">[^\n]*?</div>)',
                   r'<div class="pdp__pricerow">\1<a class="pdp__dimlink" href="#dims" data-dimlink><span>מידות הגוף</span>' + SVG.replace('\\', '\\\\') + '</a></div>',
                   t, count=1)
    if k != 1: fail(f, 'price')

    # page-local css
    t, k = re.subn(r'(\.pdp__bar\{display:none\}\n)', lambda x: x.group(1) + CSS, t, count=1)
    if k != 1: fail(f, 'css')

    # js
    t, k = re.subn(r'(<script src="assets/js/blackfriday\.js\?v5"></script>\n)', lambda x: x.group(1) + JS, t, count=1)
    if k != 1:
        t, k = re.subn(r'(<script src="assets/js/main\.js\?v60"></script>\n)', lambda x: x.group(1) + JS, t, count=1)
    if k != 1: fail(f, 'js')

    open(f, 'w', encoding='utf-8').write(t)
    done.append((f, len(order) + 1, bool(after)))

for d in done: print(d)
if len(done) != 11: sys.exit('FAIL expected 11 pages, got %d' % len(done))
