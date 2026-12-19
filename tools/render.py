"""Grafiche dei post AyoSiteLab: ogni slide in due formati, 4:5 (1080x1350, Instagram e Facebook)
e 9:16 (1080x1920, TikTok nativo, testi a sinistra di x=930 e tra y=130 e y=1510).

Uso:   python3 tools/render.py specs/<file>.json OUT_DIR
Esce:  OUT_DIR/<post>_45_<n>.jpg  e  OUT_DIR/<post>_916_<n>.jpg   (+ un controllo dei bordi)

Spec:  {"post": "2026-12-07-portfolio-calcioallday", "rubric": "<rubrica>", "slides": [ {...}, ... ]}

Rubriche (colori e copertina propri, una per giorno):
  portfolio  lunedì     Dal portfolio            nero, schermo del sito
  tip        martedì    Consiglio pratico        crema, numero arancio
  circle     mercoledì  Come gira il cerchio     crema, cerchio arancio a quattro tappe
  social     giovedì    Dal portfolio: i social  nero, telefono con un post vero
  faq        venerdì    Domande frequenti        crema, domanda grande
  packages   sabato     I pacchetti              arancio, prezzi «from»
  behind     domenica   Prima e dopo / curiosità crema, due foto affiancate oppure «Did you know?»

Tipi di slide:
  cover     copertina della rubrica. Campi: title, sub, e secondo la rubrica:
            portfolio: image, url  ·  tip: num  ·  circle: step (1-4)  ·  social: image
            behind: before, after (foto vere del cliente) oppure nessuna foto = curiosità
  text      title, text
  list      title, items[] (meglio 5 voci, mai 3)
  steps     il cerchio completo con le quattro tappe; campo active (1-4), title
  package   name, price, text, items[], badge
  cta       title, text, contact (default info@ayositelab.com)

"image", "before", "after": percorso locale (relativo alla spec o a tools/assets) o URL https.
"""
import html, json, os, sys
from playwright.sync_api import sync_playwright
from scenes import scene_svg

HERE = os.path.dirname(os.path.abspath(__file__))
RUBRICS = {
    "portfolio": ("From the portfolio", "dark"),
    "tip": ("Practical tip", "cream"),
    "circle": ("How the circle turns", "cream"),
    "social": ("Portfolio · socials", "dark"),
    "faq": ("You asked", "cream"),
    "packages": ("The packages", "orange"),
    "behind": ("Before & after", "cream"),
}
STEPS = ["You send\nan email", "We create\neverything", "You\napprove", "It goes out\neverywhere"]

CSS = """
@font-face{font-family:G;src:url(FONTS/geist-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:G;src:url(FONTS/geist-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:G;src:url(FONTS/geist-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:GM;src:url(FONTS/geist-mono-latin-500-normal.woff2);font-weight:500}
:root{--cr:#F0EEE9;--ink:#111;--or:#FF5B1F;--mute:#55524C}
*{box-sizing:border-box;margin:0}
body{background:#777;margin:0}
.s{width:1080px;position:relative;overflow:hidden;font-family:G,sans-serif}
.f45{height:1350px}.f916{height:1920px}
.cream{background:var(--cr);color:var(--ink)}
.dark{background:var(--ink);color:var(--cr)}
.orange{background:var(--or);color:var(--ink)}
.safe{position:absolute;display:flex;flex-direction:column;z-index:2}
.f45 .safe{left:90px;right:90px;top:84px;bottom:76px}
.f916 .safe{left:90px;right:150px;top:140px;bottom:410px}
.hd{display:flex;justify-content:space-between;align-items:center;gap:20px;flex:none}
.hd img{height:64px}
.tag{font:500 24px GM,monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--or);text-align:right}
.orange .tag{color:var(--ink)}
.body{flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px;min-height:0;padding:30px 0}
.ft{display:flex;justify-content:space-between;font:500 24px GM,monospace;letter-spacing:.04em;flex:none;opacity:.8}
h1,h2{font-weight:700;letter-spacing:-.035em;line-height:1;text-wrap:balance}
p{text-wrap:pretty}
h1{font-size:104px}h2{font-size:86px}
h1 em,h2 em{font-style:normal;color:var(--or)}
.orange h1 em,.orange h2 em{color:var(--cr)}
p{font-size:42px;line-height:1.3;max-width:860px}
.cream p{color:#2b2a27}.dark p{color:#CFCBC3}
.eye{font:500 26px GM,monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--or)}
.orange .eye{color:var(--ink)}
/* decorazione: l'anello del logo */
.ring{position:absolute;border-radius:50%;border:78px solid var(--or);z-index:1}
.f45 .ring{width:620px;height:620px;right:-300px;bottom:-300px}
.f916 .ring{width:900px;height:900px;right:-200px;bottom:-560px}
.f916 .ring.low{right:-200px;bottom:-560px}
/* portfolio: schermo */
.browser{border-radius:22px;overflow:hidden;background:#2a2926;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.browser .bar{height:54px;display:flex;align-items:center;gap:12px;padding:0 22px}
.browser .bar i{width:15px;height:15px;border-radius:50%;background:#55524C}
.browser .bar i:first-child{background:var(--or)}
.browser .bar span{margin-left:18px;font:500 22px GM,monospace;color:#CFCBC3}
.browser .shot{aspect-ratio:16/10;background-size:cover;background-position:top center}
/* tip */
.num{font-weight:700;font-size:300px;line-height:.8;letter-spacing:-.06em;color:var(--or)}
.f916 .num{font-size:380px}
/* social: telefono */
.split{display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:36px;align-items:center}
.phone{box-sizing:border-box;width:100%;border-radius:50px;border:12px solid #2a2926;background:#000;padding:44px 0 50px;box-shadow:0 30px 80px rgba(0,0,0,.5)}
.phone .post{aspect-ratio:4/5;background-size:contain;background-repeat:no-repeat;background-color:#0b0b0b;background-position:center}
.phone .ig{height:16px;margin:16px 18px 0;display:flex;gap:10px}.phone .ig i{width:16px;height:16px;border-radius:50%;border:2px solid #CFCBC3}
.f916 .split{grid-template-columns:1fr;gap:56px}
.f916 .phone{width:520px;margin:0 auto 0 0}
/* faq */
.qmark{position:absolute;font-weight:700;color:var(--or);line-height:1;z-index:1}
.f45 .qmark{font-size:780px;right:-110px;top:250px}
.f916 .qmark{font-size:800px;right:-110px;top:860px}
.faq .body h1{position:relative;z-index:2;max-width:720px}
.prices{display:flex;flex-wrap:wrap;gap:18px}.prices span{border:3px solid var(--ink);border-radius:60px;padding:16px 30px;font-weight:700;font-size:40px}
/* circle */
.circ{position:relative;align-self:flex-start}
.circ svg{display:block}
/* before after */
.ba{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.ba div{aspect-ratio:3/4;background-size:cover;background-position:center;border-radius:18px;position:relative}
.ba b{position:absolute;left:16px;top:16px;background:var(--ink);color:var(--cr);font:500 22px GM,monospace;padding:8px 14px;border-radius:30px;letter-spacing:.06em}
.ba div:last-child b{background:var(--or);color:var(--ink)}
/* list */
.items{display:grid;gap:26px;counter-reset:n}
.items div{display:grid;grid-template-columns:86px 1fr;font-size:40px;line-height:1.25;align-items:baseline}
.items div::before{counter-increment:n;content:"0" counter(n);font:500 32px GM,monospace;color:var(--or)}
.orange .items div::before{color:var(--ink)}
/* package */
.price{font-weight:700;font-size:150px;letter-spacing:-.05em;line-height:.9}
.price small{font-size:52px;letter-spacing:-.02em;font-weight:500;margin-right:14px}
.badge{align-self:flex-start;background:var(--ink);color:var(--cr);font:500 24px GM,monospace;letter-spacing:.08em;padding:12px 22px;border-radius:40px;text-transform:uppercase}
.orange .items div{font-size:38px}
/* cta */
.pill{align-self:flex-start;background:var(--or);color:var(--ink);font-weight:700;font-size:44px;padding:26px 44px;border-radius:70px}
.orange .pill,.cta.orange .pill{background:var(--ink);color:var(--cr)}
.mail{font:500 36px GM,monospace}
/* variante "big": meno vuoto, testo piu grande */
.big h1{font-size:150px}.big h2{font-size:124px}.big p{font-size:54px}
.big .num{font-size:440px}.f916.big .num{font-size:480px}
.big .eye{font-size:32px}
.big .items{gap:0}.big .items div{font-size:58px;grid-template-columns:120px 1fr;padding:26px 0;border-top:3px solid rgba(17,17,17,.15)}
.big .items div:last-child{border-bottom:3px solid rgba(17,17,17,.15)}
.big .items div::before{font-size:40px}
.big .pill{font-size:54px;padding:30px 52px}.big .mail{font-size:42px}
.f916.big.circle.cover h1{font-size:134px}
.big.cover .body{justify-content:flex-start}.big.cover .body>:first-child{margin-top:auto}
.big.social.cover h1,.big.portfolio.cover h1{font-size:104px}
.f45.big.behind.cover .ring{width:440px;height:440px;right:-220px;bottom:-220px;border-width:64px}
.f45.big.behind.cover h1{max-width:760px}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.vs div{aspect-ratio:1/1;border-radius:24px;position:relative;display:flex;align-items:center;justify-content:center}
.vs .stock{background:#DCD8D0}.vs .real{background:var(--ink)}
.vs svg{width:52%}
.vs b{position:absolute;left:20px;top:20px;font:500 26px GM,monospace;letter-spacing:.08em;padding:10px 18px;border-radius:30px}
.vs .stock b{background:#F0EEE9;color:#8a857c;text-decoration:line-through}
.vs .real b{background:var(--or);color:var(--ink)}
.f916 .vs{gap:24px}
.ef{display:grid;grid-template-columns:300px 80px 1fr;align-items:center;gap:20px}
.ef .env svg{width:100%;display:block}
.ef .arr{font-weight:700;font-size:110px;color:var(--or);text-align:center;line-height:1}
.ef .tiles{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:end}
.ef i{display:flex;align-items:flex-end;justify-content:flex-start;border-radius:16px;padding:14px;font:500 24px GM,monospace;font-style:normal;letter-spacing:.06em}
.ef .t45{aspect-ratio:4/5;background:var(--or);color:var(--ink)}
.ef .t916{aspect-ratio:9/16;background:var(--ink);color:var(--or);width:72%}
.ef .tweb{aspect-ratio:16/10;background:#DCD8D0;color:var(--ink)}
.ef .tlang{aspect-ratio:16/10;border:4px solid var(--ink);color:var(--ink)}
.looks{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.looks i{aspect-ratio:4/5;border-radius:16px;padding:18px;display:flex;flex-direction:column;gap:12px;font-style:normal}
.looks b{font:500 20px GM,monospace;letter-spacing:.06em;margin-bottom:auto}
.looks u{display:block;height:14px;border-radius:7px;background:currentColor;opacity:.85;text-decoration:none}
.looks u.sh{width:60%}
.looks .lk1{background:#1F2A44;color:#F0EEE9}.looks .lk2{background:#1E5C3A;color:#F0EEE9}
.looks .lk3{background:#F0EEE9;color:#111}.looks .lk4{background:#B4532F;color:#F0EEE9}
.f916 .looks{grid-template-columns:repeat(2,1fr);width:620px}
/* social cover piena (4:5): telefono grande a destra */
.f45.big.social.cover .split{grid-template-columns:minmax(0,1fr) 400px;align-items:end;flex:1}
.f45.big.social.cover h1{font-size:88px}
.f45.big.social.cover .split>.phone{align-self:start}
.f45.big.social.cover .split>:first-child{padding-bottom:10px}
.tl{display:grid;grid-template-columns:repeat(4,1fr);position:relative;margin-bottom:30px}
.tl::before{content:"";position:absolute;left:12%;right:12%;top:58px;height:14px;background:var(--or);border-radius:7px}
.tl div{display:flex;flex-direction:column;align-items:center;gap:22px;position:relative}
.tl i{width:116px;height:116px;border-radius:50%;background:var(--bg,#F0EEE9);border:6px solid var(--ink);display:flex;align-items:center;justify-content:center;font:500 36px GM,monospace;font-style:normal;color:var(--ink);background:#F0EEE9}
.tl .on i{background:var(--ink);color:var(--or)}
.tl span{font-weight:700;font-size:32px;text-align:center;line-height:1.15}
.big.text .body{justify-content:space-between}
.big.text .body>.eye{margin-top:auto}
.big .huge{font-size:210px;line-height:.95}
.big.text .tl{margin-bottom:0}
.packages .ring{border-color:var(--ink)}
.ol{display:grid;grid-template-columns:1.7fr 1fr 1fr;gap:20px;align-items:end}
.ol>div{background:var(--ink);border-radius:20px;padding:10px;display:flex;flex-direction:column}
.ol .web{aspect-ratio:4/3.2}.ol .ph{aspect-ratio:9/16}
.ol .bar{height:34px;display:flex;align-items:center;padding:0 8px}
.ol .bar b{font:500 17px GM,monospace;letter-spacing:.06em;color:#F0EEE9}
.ol .scr{flex:1;background:#F0EEE9;border-radius:12px;padding:16px;display:flex;flex-direction:column;gap:10px}
.ol u{display:block;height:12px;border-radius:6px;background:#111;opacity:.8;text-decoration:none}
.ol u.h{height:22px;width:80%;background:#FF5B1F;opacity:1}.ol u.sh{width:55%}
.ol .scr i{margin-top:auto;height:34%;border-radius:10px;background:#FF5B1F}
.f916 .ol{width:820px}
.bub{position:relative;height:420px;flex:none}
.big.cover .body>.bub{margin-top:0}.big.cover .body>.bub+*{margin-top:auto}
.f45 .bub{height:330px}.f45 .bub div{width:270px;height:220px;font-size:120px;border-radius:50px}.f45 .bub .b2{left:210px;top:90px}
.bub div{position:absolute;width:330px;height:270px;border-radius:60px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:150px;letter-spacing:-.03em}
.bub div::after{content:"";position:absolute;bottom:-40px;width:0;height:0;border:40px solid transparent}
.bub .b1{left:0;top:0;background:var(--ink);color:#F0EEE9}.bub .b1::after{left:70px;border-top-color:var(--ink);border-bottom:0}
.bub .b2{left:250px;top:120px;background:var(--or);color:var(--ink)}.bub .b2::after{right:70px;border-top-color:var(--or);border-bottom:0}
.cap2{display:grid;gap:18px}
.cap2 div{background:#fff;border-radius:22px;padding:24px 28px;display:flex;flex-direction:column;gap:12px;border:3px solid rgba(17,17,17,.1)}
.cap2 b{font:500 26px GM,monospace;letter-spacing:.08em;color:var(--or)}
.cap2 u{display:block;height:14px;border-radius:7px;background:var(--ink);opacity:.75;text-decoration:none}.cap2 u.sh{width:55%}
.cap2 .it{margin-left:80px}
.wel{display:flex;flex-wrap:wrap;gap:16px}
.wel span{font-weight:700;font-size:46px;padding:16px 30px;border-radius:50px;border:4px solid var(--ink)}
.wel .w0{background:var(--ink);color:#F0EEE9}.wel .w1{background:var(--or);border-color:var(--or)}
.shelf{height:400px;display:flex;align-items:flex-end;gap:14px;border-bottom:14px solid #F0EEE9;padding:0 10px}
.shelf i{flex:1;border-radius:10px 10px 0 0;display:flex;align-items:flex-start;justify-content:center;padding-top:18px}
.shelf i{flex-direction:column;align-items:stretch;gap:10px;padding:26px 12px 0}
.shelf b{display:block;height:8px;border-radius:4px;background:rgba(17,17,17,.35)}
.shelf i:nth-child(odd){flex:1.25}.shelf i:nth-child(3n){flex:.8}
.f916 .shelf{height:520px}
.tapb{display:flex;justify-content:space-between;gap:14px}
.tapb i{width:150px;height:150px;border-radius:50%;background:var(--ink);color:#F0EEE9;display:flex;align-items:center;justify-content:center}
.tapb i.on{background:var(--or);color:var(--ink)}
.tapb svg{width:58%}
.f916 .tapb{width:840px}
.pyes{display:flex;flex-direction:column;gap:22px}
.pyes .pv{width:62%;background:#fff;border-radius:26px 26px 26px 6px;padding:22px;display:flex;flex-direction:column;gap:12px;border:3px solid rgba(17,17,17,.1)}
.pyes .pv b{font:500 22px GM,monospace;letter-spacing:.08em;color:var(--or)}
.pyes .pv i{height:150px;border-radius:14px;background:var(--ink)}
.pyes u{display:block;height:13px;border-radius:7px;background:var(--ink);opacity:.7;text-decoration:none}.pyes u.sh{width:55%}
.pyes .ans{align-self:flex-end;background:var(--or);color:var(--ink);font-weight:700;font-size:54px;padding:24px 40px;border-radius:40px 40px 6px 40px}
.f916 .pyes{width:840px}
/* grafiche di sfondo sul crema */
.big.cream{background-image:radial-gradient(rgba(17,17,17,.14) 2.4px,transparent 2.8px);background-size:40px 40px;background-position:20px 20px}
.bgd{position:absolute;inset:0;z-index:0;pointer-events:none}
.bgd i,.bgd b{position:absolute;border-radius:50%;display:block}
.bgd i{background:rgba(255,91,31,.16)}
.bgd b{border:16px solid rgba(17,17,17,.08)}
.f45 .bgd0 i{width:760px;height:760px;right:-300px;top:-260px}.f45 .bgd0 b{width:300px;height:300px;left:-120px;bottom:120px}
.f45 .bgd1 i{width:640px;height:640px;left:-260px;bottom:-240px}.f45 .bgd1 b{width:420px;height:420px;right:-140px;top:140px}
.f45 .bgd2 i{width:700px;height:700px;right:-280px;bottom:-200px}.f45 .bgd2 b{width:340px;height:340px;left:-150px;top:-90px}
.f916 .bgd0 i{width:980px;height:980px;right:-380px;top:-300px}.f916 .bgd0 b{width:380px;height:380px;left:-150px;bottom:520px}
.f916 .bgd1 i{width:860px;height:860px;left:-320px;bottom:120px}.f916 .bgd1 b{width:520px;height:520px;right:-180px;top:200px}
.f916 .bgd2 i{width:900px;height:900px;right:-340px;bottom:60px}.f916 .bgd2 b{width:420px;height:420px;left:-180px;top:-100px}
.cta .bgd i{display:none}
.duo{display:flex;gap:30px;justify-content:center;padding:14px 0}
.duo i{height:400px;aspect-ratio:1/1;border-radius:22px;background-size:cover;background-position:center;box-shadow:0 24px 60px rgba(0,0,0,.45)}
.duo i:first-child{transform:rotate(-2deg)}.duo i:last-child{transform:rotate(2deg)}
.f916 .duo{width:840px}.f916 .duo i{height:380px}
.wk{display:grid;grid-template-columns:repeat(7,1fr);gap:12px}
.wk div{display:flex;flex-direction:column;gap:12px;align-items:stretch}
.wk b{font:500 22px GM,monospace;letter-spacing:.06em;text-align:center}
.wk i{aspect-ratio:4/5;border-radius:14px;border:4px solid rgba(17,17,17,.35)}
.wk .on i{background:var(--ink);border-color:var(--ink);box-shadow:inset 0 -40px 0 #F0EEE9}
.f916 .wk{width:840px}
.xm{position:relative;height:470px;flex:none;display:flex;justify-content:flex-end}
.xm .xt{height:100%;position:relative;z-index:1}
.xm .sn{position:absolute;inset:0}
.xm .sn i{position:absolute;border-radius:50%;background:#FF5B1F;opacity:.35}
.f916 .xm{height:620px}
.big.cover .body>.xm{margin-top:0}.big.cover .body>.xm+*{margin-top:auto}
.pai{display:flex;align-items:center;gap:0;height:300px;flex:none}
.pai div{height:100%}.pai svg{height:100%;display:block}
.pai span{width:140px;border-top:10px dashed var(--ink);margin:0 10px}
.big.cover .body>.pai{margin-top:0}.big.cover .body>.pai+*{margin-top:auto}
.f916 .pai{height:320px}
.drf{position:relative;height:380px;margin:18px 0 0 18px}
.drf div{position:absolute;width:480px;height:300px;background:#fff;border-radius:24px;border:3px solid rgba(17,17,17,.12);padding:26px;display:flex;flex-direction:column;gap:14px;box-shadow:0 18px 40px rgba(17,17,17,.08)}
.drf b{font:500 24px GM,monospace;letter-spacing:.08em;color:var(--or)}
.drf u{display:block;height:14px;border-radius:7px;background:var(--ink);opacity:.7;text-decoration:none}.drf u.sh{width:55%}
.drf .d0{left:0;top:0;transform:rotate(-4deg)}.drf .d1{left:150px;top:30px;transform:rotate(2deg)}.drf .d2{left:300px;top:70px;transform:rotate(-1deg)}
.f916 .drf div{width:440px}.f916 .drf .d2{left:260px}
.chk{display:flex;align-items:center;gap:36px;height:260px}
.chk svg{height:100%}.chk span{font-weight:700;font-size:200px;letter-spacing:-.04em;color:var(--or)}
.arts{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.arts div{aspect-ratio:3/4;border-radius:20px;background:#2a2926;color:#F0EEE9;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px}
.arts div.on{background:var(--or);color:var(--ink)}
.arts svg{width:62%}.arts b{font:500 20px GM,monospace;letter-spacing:.06em}
.f916 .arts{width:840px}
.sty{display:grid;gap:26px}
.sty>div{display:grid;grid-template-columns:150px 1fr;align-items:end;gap:20px}
.sty b{font:500 24px GM,monospace;letter-spacing:.08em;padding-bottom:6px}
.sty .bars{height:170px;display:flex;align-items:flex-end;gap:10px;border-bottom:5px solid var(--ink)}
.sty .bars i{flex:1;border-radius:8px 8px 0 0}
.sty .on{background:var(--or)}.sty .off{background:var(--ink)}
.f916 .sty{width:840px}
.fwk .fw{width:100%;height:100%}
/* cta piena */
.f45.big.cta .ring{width:900px;height:900px;right:-430px;bottom:-470px;border-width:110px}
.f916.big.cta .ring{width:1100px;height:1100px;right:-520px;bottom:-760px;border-width:120px}
/* illustrazioni di sfondo (tools/scenes.py) */
.scn{position:absolute;z-index:1;pointer-events:none}
.scn svg{width:100%;height:100%;display:block}
.f45 .scn.top{width:450px;height:450px;right:40px;top:120px}
.f916 .scn.top{width:700px;height:700px;right:40px;top:200px}
.f45 .scn.tr{width:430px;height:430px;right:50px;top:130px}
.f916 .scn.tr{width:380px;height:380px;right:50px;top:180px}
.scn.br{opacity:.28;mix-blend-mode:multiply}
.f45 .scn.br{width:620px;height:620px;right:-150px;bottom:-110px}
.f916 .scn.br{width:820px;height:820px;right:-170px;bottom:240px}
.scn.cta{z-index:1}
.f45 .scn.cta{width:500px;height:500px;right:40px;bottom:90px}
.f916 .scn.cta{width:440px;height:440px;right:60px;bottom:420px}
.scn~.ring,.scn~.qmark{display:none}
.f45.sc-tr .scn.tr{width:340px;height:340px;right:40px;top:115px}
.f45.sc-tr h1,.f45.sc-tr h2{max-width:590px}
.f45.sc-tr.package h2{font-size:104px}
.f916.sc-tr h1,.f916.sc-tr h2{max-width:500px}
.big.cream.sc-tr,.big.cream.sc-top,.big.cream.sc-cta,.big.cream.sc-mid{background-image:none}
.f45 .scn.mid{width:330px;height:330px;right:70px;top:330px}
.f916 .scn.mid{width:420px;height:420px;right:70px;top:420px}
.sc-tr.cover.tip h1{max-width:none}
.sc-tr .bgd,.sc-top .bgd,.sc-cta .bgd,.sc-mid .bgd{display:none}
.f45.cream .scn.cta{width:360px;height:360px;right:20px;bottom:40px}
"""


def e(s):
    return html.escape(str(s or ""))


def rich(s):
    """*parola* diventa arancio; \n diventa a capo."""
    out, on = "", False
    for part in e(str(s or "").replace("'", "’")).split("*"):
        out += ("<em>" if on else "") + part + ("</em>" if on else "")
        on = not on
    return out.replace("\n", "<br>").replace("</em><em>", "")


def url_of(src, base):
    if not src:
        return ""
    if src.startswith("http"):
        return src
    for d in (base, os.path.join(HERE, "assets")):
        p = os.path.join(d, src)
        if os.path.exists(p):
            return "file://" + os.path.abspath(p)
    raise SystemExit("Immagine non trovata: " + src)


def circle_svg(active, size, dark=False):
    r = size * 0.36
    c = size / 2
    stroke = "#F0EEE9" if dark else "#111"
    pts = [(c, c - r), (c + r, c), (c, c + r), (c - r, c)]
    out = [f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">',
           f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="#FF5B1F" stroke-width="{size*0.07}"/>']
    for i, (x, y) in enumerate(pts, 1):
        on = i == active
        rr = size * 0.085
        fill = "#111" if on else "#F0EEE9"
        txt = "#FF5B1F" if on else "#111"
        out.append(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{fill}" stroke="{stroke}" stroke-width="4"/>')
        out.append(f'<text x="{x}" y="{y + rr*0.36}" text-anchor="middle" font-family="GM" font-size="{rr*0.95}" fill="{txt}">0{i}</text>')
    out.append("</svg>")
    return "".join(out)


def steps_svg(active, w, h, big=False):
    # cerchio con le quattro tappe e le etichette
    c, cy, r = w * 0.5, h * 0.5, (min(w / 2 - 290, h * 0.3) if big else min(w, h) * (0.24 if w > 860 else 0.2))
    pts = [(c, cy - r, "middle", 0, -1), (c + r, cy, "start", 1, 0), (c, cy + r, "middle", 0, 1), (c - r, cy, "end", -1, 0)]
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<circle cx="{c}" cy="{cy}" r="{r}" fill="none" stroke="#FF5B1F" stroke-width="40"/>']
    for i, (x, y, anc, dx, dy) in enumerate(pts, 1):
        on = i == active
        out.append(f'<circle cx="{x}" cy="{y}" r="46" fill="{"#111" if on else "#F0EEE9"}" stroke="#111" stroke-width="4"/>')
        out.append(f'<text x="{x}" y="{y+15}" text-anchor="middle" font-family="GM" font-size="40" fill="{"#FF5B1F" if on else "#111"}">0{i}</text>')
        lines = STEPS[i - 1].split("\n")
        lx, ly = x + dx * 62, y + dy * 84
        if dy == 0:
            ly = y - 20
        elif dy < 0:
            ly = y - 90 - 40 * (len(lines) - 1)
        for k, ln in enumerate(lines):
            out.append(f'<text x="{lx}" y="{ly + k*(42 if big else 36)}" text-anchor="{anc}" font-family="G" font-weight="700" font-size="{36 if big else 31}" fill="#111">{e(ln)}</text>')
    out.append("</svg>")
    return "".join(out)


STOCK_SVG = '<svg viewBox="0 0 100 80"><rect x="2" y="2" width="96" height="76" rx="6" fill="none" stroke="#A9A39A" stroke-width="4"/><circle cx="72" cy="24" r="8" fill="#A9A39A"/><path d="M6 72 L36 36 L56 58 L68 46 L94 72 Z" fill="#A9A39A"/></svg>'
REAL_SVG = '<svg viewBox="0 0 100 80"><path d="M10 22 H30 L38 10 H62 L70 22 H90 V72 H10 Z" fill="none" stroke="#FF5B1F" stroke-width="5" stroke-linejoin="round"/><circle cx="50" cy="46" r="16" fill="none" stroke="#FF5B1F" stroke-width="5"/><circle cx="50" cy="46" r="6" fill="#FF5B1F"/></svg>'

ENV_SVG = '<svg viewBox="0 0 100 72"><rect x="3" y="3" width="94" height="66" rx="8" fill="#111"/><path d="M8 10 L50 42 L92 10" fill="none" stroke="#FF5B1F" stroke-width="6" stroke-linejoin="round"/></svg>'


def extra_vis(name):
    if name == "bubbles":
        return ('<div class="bub"><div class="b1">EN</div><div class="b2">IT</div></div>')
    if name == "caption-two":
        return ('<div class="cap2"><div><b>EN</b><u></u><u></u><u class="sh"></u></div>'
                '<div class="it"><b>IT</b><u></u><u></u><u class="sh"></u></div></div>')
    if name == "welcome":
        w = ["Welcome", "Benvenuti", "Bienvenue", "Willkommen", "Bienvenidos"]
        return '<div class="wel">' + "".join(f'<span class="w{k}">{x}</span>' for k, x in enumerate(w)) + '</div>'
    if name == "shelf":
        books = [("#FF5B1F", 92), ("#F0EEE9", 78), ("#6E6A63", 86), ("#F0EEE9", 70),
                 ("#FF5B1F", 96), ("#3a3834", 80), ("#F0EEE9", 90), ("#FF5B1F", 74)]
        out = "".join(f'<i style="background:{c};height:{h}%"><b></b><b></b></i>' for c, h in books)
        return f'<div class="shelf">{out}</div>'
    if name == "tap-buttons":
        st = 'fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
        ic = [
            f'<path {st} d="M30 18 L42 18 L48 34 L40 40 Q46 56 60 62 L66 54 L82 60 L82 72 Q82 80 74 80 Q26 78 22 28 Q22 18 30 18 Z"/>',
            f'<path {st} d="M20 24 H80 V66 H44 L30 80 V66 H20 Z"/>',
            f'<rect x="16" y="26" width="68" height="48" rx="6" {st}/><path {st} d="M18 30 L50 54 L82 30"/>',
            f'<path {st} d="M50 84 Q22 54 22 40 A28 28 0 0 1 78 40 Q78 54 50 84 Z"/><circle cx="50" cy="40" r="9" {st}/>',
            f'<path {st} d="M28 16 H62 L76 30 V84 H28 Z"/><path {st} d="M38 46 H66 M38 60 H66 M38 74 H54"/>',
        ]
        return '<div class="tapb">' + "".join(
            f'<i class="{"on" if k == 0 else ""}"><svg viewBox="0 0 100 100">{x}</svg></i>' for k, x in enumerate(ic)) + '</div>'
    if name == "preview-yes":
        return ('<div class="pyes"><div class="pv"><b>PREVIEW</b><i></i><u></u><u class="sh"></u></div>'
                '<div class="ans">Yes, go ahead.</div></div>')
    if name == "week":
        days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
        on = {1, 4}  # 2 post a settimana: martedi e venerdi
        return '<div class="wk">' + "".join(
            f'<div class="{"on" if k in on else ""}"><b>{d}</b><i></i></div>' for k, d in enumerate(days)) + '</div>'
    if name == "xmas":
        # albero geometrico originale, palline e stella
        tree = ('<svg viewBox="0 0 400 460" class="xt">'
                '<polygon points="200,40 330,190 70,190" fill="#111"/>'
                '<polygon points="200,120 360,300 40,300" fill="#FF5B1F"/>'
                '<polygon points="200,210 390,420 10,420" fill="#111"/>'
                '<rect x="178" y="420" width="44" height="40" fill="#FF5B1F"/>'
                '<polygon points="200,0 211,26 239,27 217,44 225,71 200,55 175,71 183,44 161,27 189,26" fill="#FF5B1F"/>'
                '<circle cx="150" cy="170" r="12" fill="#F0EEE9"/><circle cx="250" cy="250" r="14" fill="#111"/>'
                '<circle cx="130" cy="280" r="12" fill="#F0EEE9"/><circle cx="270" cy="370" r="16" fill="#FF5B1F"/>'
                '<circle cx="120" cy="390" r="14" fill="#FF5B1F"/><circle cx="210" cy="330" r="12" fill="#F0EEE9"/>'
                '</svg>')
        snow = "".join(f'<i style="left:{x}%;top:{y}%;width:{r}px;height:{r}px"></i>' for x, y, r in
                       [(8, 6, 22), (30, 18, 14), (52, 4, 18), (70, 26, 12), (88, 10, 24), (18, 34, 12), (60, 40, 16), (92, 44, 14)])
        return f'<div class="xm"><div class="sn">{snow}</div>{tree}</div>'
    if name == "person-ai":
        person = ('<svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="100" fill="#111"/>'
                  '<circle cx="100" cy="78" r="34" fill="#F0EEE9"/><path d="M38 170 Q100 100 162 170 Z" fill="#F0EEE9"/></svg>')
        chip = ('<svg viewBox="0 0 200 200"><rect x="20" y="20" width="160" height="160" rx="30" fill="#FF5B1F"/>'
                + "".join(f'<rect x="{x}" y="0" width="14" height="22" rx="4" fill="#FF5B1F"/><rect x="{x}" y="178" width="14" height="22" rx="4" fill="#FF5B1F"/>' for x in (55, 93, 131))
                + "".join(f'<rect x="0" y="{y}" width="22" height="14" rx="4" fill="#FF5B1F"/><rect x="178" y="{y}" width="22" height="14" rx="4" fill="#FF5B1F"/>' for y in (55, 93, 131))
                + '<text x="100" y="124" text-anchor="middle" font-family="G" font-weight="700" font-size="72" fill="#111">AI</text></svg>')
        return f'<div class="pai"><div>{chip}</div><span></span><div>{person}</div></div>'
    if name == "drafts":
        return ('<div class="drf">' + "".join(f'<div class="d{k}"><b>DRAFT 0{k+1}</b><u></u><u></u><u class="sh"></u></div>' for k in range(3))
                + '</div>')
    if name == "check":
        return ('<div class="chk"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="100" fill="#111"/>'
                '<path d="M55 104 L88 136 L148 70" fill="none" stroke="#FF5B1F" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                '<span>OK</span></div>')
    if name == "arts":
        st = 'fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
        ic = [("OPERA", f'<path {st} d="M20 30 Q50 18 80 30 Q80 62 50 82 Q20 62 20 30 Z"/><path {st} d="M34 44 h10 M56 44 h10 M38 62 Q50 70 62 62"/>'),
              ("CONCERTS", f'<path {st} d="M40 72 V24 L78 16 V64"/><circle cx="32" cy="72" r="10" {st}/><circle cx="70" cy="64" r="10" {st}/>'),
              ("SCHOOL", f'<path {st} d="M14 30 Q32 22 50 30 Q68 22 86 30 V78 Q68 70 50 78 Q32 70 14 78 Z M50 30 V78"/>'),
              ("INCLUSION", f'<circle cx="38" cy="50" r="22" {st}/><circle cx="62" cy="50" r="22" {st}/>')]
        return '<div class="arts">' + "".join(
            f'<div class="{"on" if k == 3 else ""}"><svg viewBox="0 0 100 100">{x}</svg><b>{n}</b></div>' for k, (n, x) in enumerate(ic)) + '</div>'
    if name == "steady":
        a = [2.4] * 12
        b = [0, 0, 6, 4, 0, 0, 0, 0, 0, 0, 0, 0]
        row = lambda v, c: "".join(f'<i class="{c}" style="height:{max(x, 0.15) * 16}%"></i>' for x in v)
        return (f'<div class="sty"><div><b>STEADY</b><div class="bars">{row(a, "on")}</div></div>'
                f'<div><b>SUDDEN</b><div class="bars">{row(b, "off")}</div></div></div>')
    if name == "fireworks":
        import math
        def burst(cx, cy, r, n, col, w):
            out = ""
            for k in range(n):
                a = 2 * math.pi * k / n
                x1, y1 = cx + math.cos(a) * r * .35, cy + math.sin(a) * r * .35
                x2, y2 = cx + math.cos(a) * r, cy + math.sin(a) * r
                out += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
                out += f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="{w * .9:.0f}" fill="{col}"/>'
            return out
        svg = ('<svg viewBox="0 0 900 460" class="fw">' + burst(640, 200, 190, 16, "#FF5B1F", 12)
               + burst(300, 150, 120, 12, "#111", 9) + burst(820, 390, 70, 10, "#111", 7) + burst(120, 360, 60, 10, "#FF5B1F", 7)
               + "".join(f'<rect x="{x}" y="{y}" width="14" height="26" rx="4" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, c, r in
                         [(460, 40, "#FF5B1F", 20), (80, 60, "#111", -30), (500, 400, "#111", 40), (230, 330, "#FF5B1F", -15), (880, 60, "#111", 10)])
               + '</svg>')
        return f'<div class="xm fwk">{svg}</div>'
    return ""


def slide(spec, s, i, n, fmt, base):
    rub = spec["rubric"]
    label, theme = RUBRICS[rub]
    theme = s.get("theme", theme)
    label = s.get("label", spec.get("label", label))
    t = s.get("type", "text")
    tall = fmt == "916"
    logo = {"dark": "logo-bianco.svg", "orange": "logo-nero.svg"}.get(theme, "logo.svg")
    logo = "file://" + os.path.join(HERE, "assets", logo)
    deco = ""
    body = ""
    if t == "cover":
        if rub == "portfolio":
            img = url_of(s.get("image"), base)
            body = (f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{e(s.get("url"))}</span></div>'
                    f'<div class="shot" style="background-image:url(\'{img}\')"></div></div>'
                    f'<h1>{rich(s["title"])}</h1>' + (f'<p>{rich(s["sub"])}</p>' if s.get("sub") else ""))
        elif rub == "tip":
            body = f'<div class="num">{e(s.get("num","01"))}</div><h1>{rich(s["title"])}</h1>' + (f'<p>{rich(s["sub"])}</p>' if s.get("sub") else "")
            deco = '<div class="ring low"></div>' if tall else ""
        elif rub == "circle":
            size = (640 if tall else 520) if spec.get("size") == "big" else (520 if tall else 400)
            body = f'<div class="circ">{circle_svg(s.get("step",1), size)}</div><h1>{rich(s["title"])}</h1>' + (f'<p>{rich(s["sub"])}</p>' if s.get("sub") else "")
        elif rub == "social":
            img = url_of(s.get("image"), base)
            ph = f'<div class="phone"><div class="post" style="background-image:url(\'{img}\')"></div><div class="ig"><i></i><i></i><i></i></div></div>'
            txt = f'<div style="display:grid;gap:30px"><h1>{rich(s["title"])}</h1>' + (f'<p>{rich(s["sub"])}</p>' if s.get("sub") else "") + "</div>"
            body = f'<div class="split">{txt}{ph}</div>' if not tall else f'<div class="split">{ph}{txt}</div>'
        elif rub == "faq":
            deco = '<div class="qmark">?</div>'
            body = f'<div class="eye">{e(s.get("eyebrow","Question"))}</div><h1>{rich(s["title"])}</h1>'
        elif rub == "packages":
            body = (f'<h1>{rich(s["title"])}</h1>' + (f'<p>{rich(s["sub"])}</p>' if s.get("sub") else "") +
                    ('<div class="prices">' + "".join(f"<span>{e(x)}</span>" for x in s.get("prices", [])) + "</div>" if s.get("prices") else ""))
        elif rub == "behind":
            if s.get("before") and s.get("after"):
                b, a = url_of(s["before"], base), url_of(s["after"], base)
                body = (f'<div class="ba"><div style="background-image:url(\'{b}\')"><b>BEFORE</b></div>'
                        f'<div style="background-image:url(\'{a}\')"><b>AFTER</b></div></div><h2>{rich(s["title"])}</h2>')
            else:
                label = s.get("label", spec.get("label", "Behind the lab"))
                body = f'<div class="eye">{e(s.get("eyebrow","Did you know?"))}</div><h1>{rich(s["title"])}</h1>' + (f'<p>{rich(s["sub"])}</p>' if s.get("sub") else "")
                deco = '<div class="ring"></div>'
    elif t == "text":
        vis = ""
        if s.get("visual") == "stock-vs-real":
            vis = (f'<div class="vs"><div class="stock"><b>STOCK</b>{STOCK_SVG}</div>'
                   f'<div class="real"><b>YOURS</b>{REAL_SVG}</div></div>')
        if s.get("visual") == "email-formats":
            tiles = "".join(f'<i class="{c}"><span>{e(x)}</span></i>' for c, x in
                            [("t45", "4:5"), ("t916", "9:16"), ("tweb", "WEB"), ("tlang", "EN · IT")])
            vis = (f'<div class="ef"><div class="env">{ENV_SVG}</div><div class="arr">→</div>'
                   f'<div class="tiles">{tiles}</div></div>')
        if s.get("visual") == "four-looks":
            looks = [("lk1", "PREVIEW"), ("lk2", "RESULTS"), ("lk3", "ARTICLE"), ("lk4", "REPORT")]
            vis = '<div class="looks">' + "".join(
                f'<i class="{c}"><b>{x}</b><u></u><u></u><u class="sh"></u></i>' for c, x in looks) + '</div>'
        if s.get("visual") == "timeline":
            st = [("01", "Your email"), ("02", "First draft"), ("03", "Your yes"), ("04", "Live")]
            vis = '<div class="tl">' + "".join(
                f'<div class="{"on" if k == 3 else ""}"><i>{n}</i><span>{e(x)}</span></div>' for k, (n, x) in enumerate(st)) + '</div>'
        if s.get("visual") == "one-look":
            def mock(cls, lab):
                return (f'<div class="{cls}"><div class="bar"><b>{lab}</b></div><div class="scr"><u class="h"></u><u></u><u class="sh"></u>'
                        f'<i></i></div></div>')
            vis = '<div class="ol">' + mock("web", "WEBSITE") + mock("ph", "INSTAGRAM") + mock("ph", "FACEBOOK") + '</div>'
        if not vis and s.get("images"):
            vis = '<div class="duo">' + "".join(
                f'<i style="background-image:url(\'{"file://" + os.path.abspath(os.path.join(base, x))}\')"></i>' for x in s["images"]) + '</div>'
        if not vis:
            vis = extra_vis(s.get("visual", ""))
        body = vis + (f'<div class="eye">{e(s["eyebrow"])}</div>' if s.get("eyebrow") else "") + (f'<h2 class="huge">' if spec.get("size") == "big" and len(s["title"].replace("*", "")) <= 14 else '<h2>') + f'{rich(s["title"])}</h2>' + (f'<p>{rich(s["text"])}</p>' if s.get("text") else "")
    elif t == "list":
        items = "".join(f"<div>{rich(x)}</div>" for x in s["items"])
        body = f'<h2>{rich(s["title"])}</h2><div class="items">{items}</div>'
    elif t == "steps":
        w, h = (840, 760) if tall else (900, 640)
        if spec.get("size") == "big":
            w, h = (840, 900) if tall else (900, 820)
        body = f'<h2>{rich(s["title"])}</h2><div class="circ">{steps_svg(s.get("active",0), w, h, spec.get("size") == "big")}</div>'
    elif t == "package":
        items = "".join(f"<div>{rich(x)}</div>" for x in s.get("items", []))
        price = e(s.get("price")).replace("from ", "<small>from</small>")
        body = ((f'<div class="badge">{e(s["badge"])}</div>' if s.get("badge") else "") +
                f'<h2>{rich(s["name"])}</h2>' + (f'<div class="price">{price}</div>' if price else "") +
                (f'<p>{rich(s["text"])}</p>' if s.get("text") else "") + (f'<div class="items">{items}</div>' if items else ""))
    elif t == "cta":
        body = (f'<h1>{rich(s.get("title","Shall we join *the circle?*"))}</h1>'
                f'<p>{rich(s.get("text","Free, no-obligation quote. We reply within 24\u00a0hours."))}</p>'
                f'<div class="pill">{e(s.get("button","ayositelab.com"))}</div>'
                f'<div class="mail">{e(s.get("contact","info@ayositelab.com"))}</div>')
        if theme == "cream" or spec.get("size") == "big":
            deco = '<div class="ring"></div>'
    if t == "cover" and s.get("visual"):
        body = extra_vis(s["visual"]) + body
    if spec.get("size") == "big":
        theme += " big"
        if theme.startswith("cream"):
            deco += f'<div class="bgd bgd{i % 3}"><i></i><b></b></div>'
    if s.get("scene"):
        deco = f'<div class="scn {e(s.get("scene_pos","br"))}">{scene_svg(s["scene"], theme)}</div>' + deco
    pg = f"{i} / {n}" if n > 1 else ""
    if t == "cover" and n > 1:
        pg = "Swipe →"
    if s.get("scene"):
        t += " sc-" + s.get("scene_pos", "br")
    return (f'<div class="s f{fmt} {theme} {rub} {t}" id="s{fmt}_{i}">{deco}<div class="safe">'
            f'<div class="hd"><img src="{logo}"><span class="tag">{e(label)}</span></div>'
            f'<div class="body">{body}</div>'
            f'<div class="ft"><span>ayositelab.com</span><span>{e(pg)}</span></div></div></div>')


FIT = """
() => { const out=[];
 for (const s of document.querySelectorAll('.s')) {
   const b=s.querySelector('.body'); let k=0;
   const q=s.querySelector('.qmark'), qh=s.querySelector('.body h1');
   if (q && qh) { const range=document.createRange(); range.selectNodeContents(q);
     for (let j=0;j<40;j++){ const a=range.getBoundingClientRect(), t=qh.getBoundingClientRect();
       const hit=!(a.right-a.width*0.12<t.left||a.left+a.width*0.12>t.right||a.bottom-a.height*0.12<t.top||a.top+a.height*0.12>t.bottom);
       if(!hit)break; q.style.fontSize=(parseFloat(getComputedStyle(q).fontSize)*0.96)+'px';} }
   const big=[...b.querySelectorAll('h1,h2,.num,.price')];
   while (b.scrollHeight > b.clientHeight + 1 && k < 30) {
     for (const h of big) h.style.fontSize = (parseFloat(getComputedStyle(h).fontSize)*0.95)+'px';
     for (const p of b.querySelectorAll('p,.items div')) p.style.fontSize=(parseFloat(getComputedStyle(p).fontSize)*0.97)+'px';
     k++; }
   const sb=s.querySelector('.safe').getBoundingClientRect();
   let bad=b.scrollHeight > b.clientHeight + 1;
   for (const el of s.querySelectorAll('.safe *')) { const r=el.getBoundingClientRect();
     if (r.width && (r.right>sb.right+1 || r.left<sb.left-1)) bad=true; }
   out.push([s.id,k,bad]); }
 return out; }
"""


def main(spec_path, out_dir):
    spec = json.load(open(spec_path))
    base = os.path.dirname(os.path.abspath(spec_path))
    os.makedirs(out_dir, exist_ok=True)
    n = len(spec["slides"])
    parts = [slide(spec, s, i, n, f, base) for f in ("45", "916") for i, s in enumerate(spec["slides"], 1)]
    css = CSS.replace("FONTS/", "file://" + os.path.join(HERE, "fonts") + "/")
    page = os.path.join(out_dir, "_" + spec["post"] + ".html")
    open(page, "w").write(f"<!doctype html><meta charset=utf-8><style>{css}</style>" + "".join(parts))
    problems = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file://" + os.path.abspath(page))
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(500)
        for sid, k, bad in pg.evaluate(FIT):
            if bad:
                problems.append(sid)
        from PIL import Image
        for f in ("45", "916"):
            pg.set_viewport_size({"width": 1080, "height": 1350 if f == "45" else 1920})
            for i in range(1, n + 1):
                pg.evaluate("id => { for (const s of document.querySelectorAll('.s')) s.style.display = s.id === id ? '' : 'none'; window.scrollTo(0,0); }", f"s{f}_{i}")
                pg.wait_for_timeout(150)
                png = os.path.join(out_dir, f"_{f}_{i}.png")
                pg.screenshot(path=png)
                Image.open(png).convert("RGB").save(os.path.join(out_dir, f"{spec['post']}_{f}_{i}.jpg"), quality=90)
                os.remove(png)
        b.close()
    os.remove(page)
    print("OK" if not problems else "TESTO FUORI DAI BORDI: " + ", ".join(problems))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
