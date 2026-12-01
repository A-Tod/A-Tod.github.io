import re, sys

P = 'index.html'
t = open(P, encoding='utf-8').read()

# studio product photos, as in Or's reference
SW = {
    '177757_354dc0e4d98943919682a52fdf119ff0': '177757_146abf6909e443c8a0be70ec5702cd00',  # Holo
    '177757_634631d9bf624eb4b81cfbc9cfdcac5d': '177757_59c6c9a2e8c148779e94d47d0e948d7c',  # Ved
    '177757_feac0843bf5f4dc2a1db869de6ae960b': '177757_e38d0f5c39e3457a917a69b1317d8dcc',  # Ule
    'opo-home': '177757_c7b6998ecbf8463daffc42bd8d1b8846',                                  # Opo
}
sec = re.search(r'<section class="wrap home-picks">.*?</section>', t, re.S)
if not sec:
    sys.exit('FAIL section')
s = sec.group(0)
for a, b in SW.items():
    if s.count('assets/img/' + a + '.jpg') != 1:
        sys.exit('FAIL img ' + a)
    s = s.replace('assets/img/' + a + '.jpg', 'assets/img/' + b + '.jpg')
t = t.replace(sec.group(0), s)

old = '.home-picks__grid>.card{flex:0 0 86%;scroll-snap-align:center;scroll-snap-stop:always}'
if old not in t:
    sys.exit('FAIL mobile css')
t = t.replace(old, '.home-picks__grid>.card{flex:0 0 calc(50% - 7px);scroll-snap-align:start;scroll-snap-stop:always}')

old2 = '.home-picks__grid{padding-bottom:0;grid-template-columns:repeat(4,1fr)}'
if old2 not in t:
    sys.exit('FAIL desktop css')
t = t.replace(old2, '.home-picks__grid{padding-bottom:0;grid-template-columns:repeat(4,1fr);max-width:920px;margin-inline:auto}')

open(P, 'w', encoding='utf-8').write(t)
print('ok')
