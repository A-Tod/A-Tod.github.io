import sys

P = 'collection.html'
t = open(P, encoding='utf-8').read()
old = '<p class="bf-hero__text">בחרו דגם, השאירו מייל בעמוד המוצר וקבלו קישור לרכישה כשהמבצע נפתח.</p>'
new = '<p class="bf-hero__text">המבצע פתוח: 25% על גוף התאורה הראשון, 30% על כל גוף נוסף ומשלוח חינם. עד 30.11 בחצות.</p>'
if t.count(old) != 1:
    sys.exit('FAIL old text')
open(P, 'w', encoding='utf-8').write(t.replace(old, new))
print('ok')
