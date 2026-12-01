import os
from playwright.sync_api import sync_playwright
R='/home/claude/ayo-social'
F='file://'+R+'/tools/fonts/'
for lang,(l1,l2,tag) in {'en':("One email.","Website and socials, done.","New · in one circle"),'it':("Una mail.","Sito e social, fatti.","Novità · in un unico cerchio")}.items():
    html=f"""<style>@font-face{{font-family:G;src:url({F}geist-latin-700-normal.woff2);font-weight:700}}@font-face{{font-family:GM;src:url({F}geist-mono-latin-500-normal.woff2)}}
*{{margin:0}}body{{margin:0}}.c{{width:1280px;height:720px;background:#F0EEE9;position:relative;overflow:hidden;font-family:G}}
.img{{position:absolute;right:0;top:0;width:720px;height:720px;background:url(file://{R}/video/out/hero_cover.png) center/cover}}
.fade{{position:absolute;right:560px;top:0;width:200px;height:720px;background:linear-gradient(90deg,#F0EEE9,rgba(240,238,233,0))}}
.t{{position:absolute;left:70px;top:150px;width:640px}}
.t img{{height:96px;margin-bottom:46px}}
h1{{font-weight:700;font-size:92px;line-height:.98;letter-spacing:-.045em;color:#111}}h1 em{{font-style:normal;color:#FF5B1F}}
p{{font:500 26px GM;letter-spacing:.06em;text-transform:uppercase;color:#55524C;margin-top:34px}}</style>
<div class=c><div class=img></div><div class=fade></div><div class=t><img src="file://{R}/tools/assets/logo.svg"><h1>{l1}<br><em>{l2}</em></h1><p>{tag}</p></div></div>"""
    open('/tmp/cov.html','w').write(html)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':720}); pg.goto('file:///tmp/cov.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{R}/out/copertina-{lang}.jpg',type='jpeg',quality=92); b.close()
