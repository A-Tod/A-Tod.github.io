import re, sys

P = 'index.html'
t = open(P, encoding='utf-8').read()
orig = t

def must(cond, msg):
    if not cond:
        sys.exit('FAIL: ' + msg)

# 1. remove "לפי סוג" CSS
n0 = len(t)
t = re.sub(r'[ \t]*\.home-cats\{[^\n]*\n', '', t)
t = re.sub(r'[ \t]*\.home-cats__h\{[^\n]*\n', '', t)
t = re.sub(r'[ \t]*\.home-cats__grid\{[^\n]*\n', '', t)
t = re.sub(r'[ \t]*\.home-cat[ :\{][^\n]*\n', '', t)
t = re.sub(r'[ \t]*\.home-cat::after\{[^\n]*\n', '', t)
t = re.sub(r'[ \t]*\.home-cat__label\{[^\n]*\n', '', t)
t = re.sub(r'[ \t]*@media \(max-width:760px\)\{\.home-cats__grid[^\n]*\n', '', t)
must('.home-cat' not in t.split('</style>')[0], 'home-cats css left')

# 2. remove the section
t, k = re.subn(r'[ \t]*<section class="wrap home-cats".*?</section>[ \t]*\n\n?', '', t, flags=re.S)
must(k == 1, 'home-cats section')

# 3. heading
t, k = re.subn(r'<h2 class="home-picks__h">מהקולקציה</h2>',
               '<h2 class="home-picks__h">הדגמים הנמכרים ביותר</h2>', t)
must(k == 1, 'heading')

# 4. images: main = chosen in-space photo, hover = previous studio shot
IMG = 'assets/img/'
swaps = {
    'Holo': ('177757_146abf6909e443c8a0be70ec5702cd00', '177757_db7fbcf53a6046119dcebb33ac4b3669',
             '177757_354dc0e4d98943919682a52fdf119ff0.jpg'),
    'Ved':  ('177757_59c6c9a2e8c148779e94d47d0e948d7c', '177757_9a7590c9515b4a3b93a91ce2f57e8a82',
             '177757_634631d9bf624eb4b81cfbc9cfdcac5d.jpg'),
    'Ule':  ('177757_e38d0f5c39e3457a917a69b1317d8dcc', '177757_1e644e783ce74d7a8c009e4940337c44',
             '177757_feac0843bf5f4dc2a1db869de6ae960b.jpg'),
    'Opo':  ('177757_c7b6998ecbf8463daffc42bd8d1b8846', '177757_2858288634c14c08b91b98748febde4b',
             'opo-home.jpg'),
}
for name, (main, hover, new) in swaps.items():
    pat = (r'(<img src=")' + IMG + main + r'(\.jpg" alt="' + name +
           r' [^"]*" loading="lazy">)<img src="' + IMG + hover + r'\.jpg" alt="" loading="lazy">')
    rep = (r'\g<1>' + IMG + new.replace('.jpg', '') + r'\g<2><img src="' + IMG + main +
           '.jpg" alt="" loading="lazy">')
    t, k = re.subn(pat, rep, t)
    must(k == 1, 'img ' + name)

# 5. mobile: one product per swipe + dots
old = '.home-picks__grid>.card{flex:0 0 76%;scroll-snap-align:start;scroll-snap-stop:always}'
must(old in t, 'mobile card css')
t = t.replace(old,
    '.home-picks__grid>.card{flex:0 0 86%;scroll-snap-align:center;scroll-snap-stop:always}\n'
    '.home-picks__dots{display:flex}')
t, k = re.subn(r'(@media \(max-width:980px\)\{\.home-picks__grid\{grid-template-columns:repeat\(2,1fr\)\}\})',
    r'\1\n.home-picks__dots{display:none;justify-content:center;gap:8px;padding-top:14px}\n'
    r'.home-picks__dots span{width:7px;height:7px;border-radius:50%;background:currentColor;opacity:.22;transition:opacity .2s}\n'
    r'.home-picks__dots span[data-on]{opacity:.75}', t)
must(k == 1, 'dots css')

t, k = re.subn(r'([ \t]*)(<p class="home-picks__more">)',
    r'\1<div class="home-picks__dots" aria-hidden="true"><span data-on></span><span></span><span></span><span></span></div>\n\1\2', t)
must(k == 1, 'dots html')

js = '''<script>
(function(){var g=document.querySelector('.home-picks__grid'),d=document.querySelectorAll('.home-picks__dots span');if(!g||!d.length)return;
var cards=g.children,raf=0;function upd(){raf=0;var gr=g.getBoundingClientRect(),c=gr.left+gr.width/2,best=0,bd=1e9;
for(var i=0;i<cards.length;i++){var r=cards[i].getBoundingClientRect(),x=Math.abs(r.left+r.width/2-c);if(x<bd){bd=x;best=i}}
for(var j=0;j<d.length;j++){if(j===best)d[j].setAttribute('data-on','');else d[j].removeAttribute('data-on')}}
g.addEventListener('scroll',function(){if(!raf)raf=requestAnimationFrame(upd)},{passive:true});})();
</script>
'''
t, k = re.subn(r'(<script src="assets/js/main\.js\?v60"></script>\n)', lambda m: m.group(1) + js, t)
must(k == 1, 'js')

must(t != orig, 'no change')
open(P, 'w', encoding='utf-8').write(t)
print('ok', n0, len(t))
