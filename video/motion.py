"""Scene grafiche animate del video di presentazione AyoSiteLab (scene 3, 5, 6).

Uso: python3 video/motion.py <scena> <formato> [--frames t1,t2,...]
  scena:   circle | portfolio | logo
  formato: 169 (1920x1080) | 916 (1080x1920)
  --frames: salva solo alcuni fotogrammi PNG di controllo (secondi), senza video.
Esce: video/out/<scena>_<formato>.mp4 (30 fps, H.264, senza audio).
"""
import json, os, subprocess, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONTS = "file://" + ROOT + "/tools/fonts/"
ASSETS = "file://" + ROOT + "/tools/assets/"
OUT = os.path.join(HERE, "out")
FPS = 30
DUR = {"circle": 10.0, "portfolio": 10.0, "logo": 8.0, "approve": 4.0}
LANG = os.environ.get("LANG_VIDEO", "en")
IT = {"New project": "Nuovo progetto", "Before &amp; after": "Prima e dopo", "Website": "Sito", "Website + social": "Sito + social",
 "Website and socials,<br><em>updated together.</em>": "Sito e social,<br><em>aggiornati insieme.</em>",
 "now": "ora", "Ready for you": "Pronto per te", "1 website update · 3 posts": "1 pagina del sito · 3 post", "Yes, publish": "Sì, pubblica",
 "You see it first.<br><em>Only what you<br>approve goes live.</em>": "Lo vedi prima tu.<br><em>Esce solo quello<br>che approvi.</em>",
 "Enjoy your free time.<br><em>We’ll take care of your online image.</em>": "Goditi il tuo tempo.<br><em>Alla tua immagine online pensiamo noi.</em>",
 "Websites from €290 · English &amp; Italiano": "Siti da 290 € · Italiano &amp; English"}


def tr(x):
    return IT.get(x, x) if LANG == "it" else x


LOGO = json.load(open(os.path.join(HERE, "logo_parts.json")))

PHOTO = """<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" width="100%" height="100%">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB08A"/><stop offset="1" stop-color="#F7E3D3"/></linearGradient></defs>
<rect width="400" height="300" fill="url(#sky)"/><circle cx="290" cy="110" r="42" fill="#FF5B1F" opacity=".85"/>
<path d="M0 220 L90 150 L170 205 L250 135 L400 230 L400 300 L0 300Z" fill="#3D3A35"/>
<path d="M0 250 L120 200 L230 245 L330 205 L400 240 L400 300 L0 300Z" fill="#111"/></svg>"""

CSS = f"""
@font-face{{font-family:G;src:url({FONTS}geist-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:G;src:url({FONTS}geist-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:G;src:url({FONTS}geist-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:GM;src:url({FONTS}geist-mono-latin-500-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}
html,body{{margin:0;overflow:hidden;background:#F0EEE9}}
#st{{position:relative;overflow:hidden;background:#F0EEE9;font-family:G;color:#111}}
.abs{{position:absolute;left:0;top:0;will-change:transform,opacity}}
.card{{background:#fff;border-radius:18px;box-shadow:0 24px 60px rgba(17,17,17,.18);overflow:hidden}}
.lbl{{font:500 22px GM;letter-spacing:.08em;color:#FF5B1F;text-transform:uppercase;white-space:nowrap}}
.bar{{height:36px;background:#2a2926;display:flex;align-items:center;gap:9px;padding:0 14px}}
.bar i{{width:11px;height:11px;border-radius:50%;background:#55524C}}.bar i:first-child{{background:#FF5B1F}}
.bar span{{margin-left:10px;font:500 15px GM;color:#CFCBC3}}
.ln{{height:12px;border-radius:6px;background:#E4E1DA;margin:10px 0}}
h1{{font-weight:700;letter-spacing:-.04em;line-height:1}}
h1 em{{font-style:normal;color:#FF5B1F}}
"""


def stage(W, H, scene):
    tall = H > W
    if scene == "circle":
        R = 300 if not tall else 330
        cards = {
            "web": f"""<div class="card" style="width:420px"><div class="bar"><i></i><i></i><i></i><span>yourbusiness.com</span></div>
              <div style="padding:20px"><div style="font:700 26px G;letter-spacing:-.02em">{tr("New project")}</div><div class="ln" style="width:60%"></div>
              <div style="height:180px;border-radius:10px;overflow:hidden;margin-top:12px">{PHOTO}</div><div class="ln" style="width:90%"></div><div class="ln" style="width:70%"></div></div></div>""",
            "ig": f"""<div class="card" style="width:260px"><div style="padding:12px 14px;display:flex;gap:10px;align-items:center"><span style="width:28px;height:28px;border-radius:50%;background:#FF5B1F"></span><span style="font:500 15px G">yourbusiness</span></div>
              <div style="aspect-ratio:4/5">{PHOTO}</div><div style="padding:12px 14px"><div class="ln" style="width:80%;margin:4px 0"></div></div></div>""",
            "fb": f"""<div class="card" style="width:300px"><div style="padding:14px"><div style="font:700 16px G">Your Business</div><div class="ln" style="width:85%"></div><div class="ln" style="width:55%"></div></div>
              <div style="aspect-ratio:4/3">{PHOTO}</div><div style="padding:12px 14px;font:500 14px G;color:#55524C">Like · Comment · Share</div></div>""",
            "yt": f"""<div class="card" style="width:190px;background:#111"><div style="aspect-ratio:9/16;position:relative">{PHOTO}
              <div style="position:absolute;left:12px;right:12px;bottom:16px;color:#fff;font:700 18px G;line-height:1.1">{tr("Before &amp; after")}</div></div></div>""",
        }
        labels = {"web": tr("Website"), "ig": "Instagram", "fb": "Facebook", "yt": "YouTube Shorts"}
        html = f"""<svg class="abs" id="ring" width="{W}" height="{H}"><circle id="rc" cx="{W/2}" cy="{H/2}" r="{R}" fill="none" stroke="#FF5B1F" stroke-width="64" stroke-linecap="round"/>
          <circle id="glow" cx="{W/2}" cy="{H/2}" r="{R}" fill="none" stroke="#FF5B1F" stroke-width="140" opacity="0" style="filter:blur(40px)"/></svg>"""
        for k, v in cards.items():
            html += f'<div class="abs" id="c_{k}" style="opacity:0">{v}<div class="lbl" style="margin-top:14px;text-align:center">{labels[k]}</div></div>'
        # busta: corpo, foto, lembo
        html += f"""<div class="abs" id="env" style="width:300px;height:200px">
          <div class="abs" id="ph1" style="width:220px;height:160px;left:40px;top:20px;border:8px solid #fff;border-radius:6px;box-shadow:0 10px 30px rgba(0,0,0,.2);overflow:hidden">{PHOTO}</div>
          <div class="abs" id="ph2" style="width:220px;height:160px;left:40px;top:20px;border:8px solid #fff;border-radius:6px;box-shadow:0 10px 30px rgba(0,0,0,.2);overflow:hidden;filter:saturate(.6) brightness(.9)">{PHOTO}</div>
          <svg class="abs" width="300" height="200"><path d="M0 40 L150 130 L300 40 L300 200 L0 200Z" fill="#FBFAF7"/><path d="M0 200 L150 110 L300 200" fill="none" stroke="#E4E1DA" stroke-width="3"/></svg>
          <svg class="abs" id="flap" width="300" height="200" style="transform-origin:150px 40px"><path d="M0 40 L150 140 L300 40Z" fill="#F4F2EE" stroke="#E4E1DA" stroke-width="2"/></svg>
          <div class="abs" style="width:300px;height:200px;border-radius:6px;box-shadow:0 30px 60px rgba(17,17,17,.25);z-index:-1"></div></div>"""
        return html
    if scene == "portfolio":
        sites = [("calcioallday", "calcioallday.it"), ("allyoucanwedding", "allyoucan.wedding"), ("crescendobooks", "crescendobooks.it"), ("viviamolarte", "viviamolarte.com")]
        R = 340 if not tall else 300
        html = f"""<svg class="abs" width="{W}" height="{H}"><g id="rg" style="transform-origin:{W/2}px {H/2}px">
          <circle cx="{W/2}" cy="{H/2}" r="{R}" fill="none" stroke="#FF5B1F" stroke-width="40" stroke-dasharray="120 40"/></g></svg>"""
        for i, (k, d) in enumerate(sites):
            html += f"""<div class="abs" id="s{i}" style="opacity:0"><div class="card" style="width:{380 if not tall else 420}px"><div class="bar"><i></i><i></i><i></i><span>{d}</span></div>
              <img src="{ASSETS}lavori-{k}.jpg" style="display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top"></div>
              <div style="display:flex;gap:10px;align-items:center;justify-content:center;margin-top:14px"><span class="dot" style="width:12px;height:12px;border-radius:50%;background:#FF5B1F"></span><span class="lbl" style="color:#111">{tr("Website + social")}</span></div></div>"""
        fs = 96 if not tall else 80
        html += f"""<div class="abs" id="tx" style="width:{W}px;text-align:center;opacity:0"><h1 style="font-size:{fs}px">{tr("Website and socials,<br><em>updated together.</em>")}</h1></div>"""
        return html
    if scene == "approve":
        pw_ = 440 if not tall else 560
        return f"""<div class="abs" id="ph" style="width:{pw_}px;height:{int(pw_*2.05)}px;border-radius:70px;background:#111;padding:18px;box-shadow:0 40px 90px rgba(17,17,17,.35)">
          <div style="width:100%;height:100%;border-radius:54px;background:linear-gradient(180deg,#2a2926,#111);position:relative;overflow:hidden">
          <div id="nt" class="abs" style="left:22px;right:22px;top:70px;width:auto;background:#F0EEE9;border-radius:28px;padding:22px 24px;box-shadow:0 10px 30px rgba(0,0,0,.4)">
            <div style="display:flex;gap:14px;align-items:center"><span style="width:44px;height:44px;border-radius:12px;background:#FF5B1F;display:inline-block"></span>
            <div><div style="font:700 24px G">AyoSiteLab</div><div style="font:500 18px GM;color:#55524C">{tr("now")}</div></div></div>
            <div style="font:700 34px G;margin-top:16px;letter-spacing:-.02em">{tr("Ready for you")}</div>
            <div style="font:400 24px G;color:#2b2a27;margin-top:6px">{tr("1 website update · 3 posts")}</div>
            <div style="display:flex;gap:10px;margin-top:18px">{''.join('<div style="flex:1;aspect-ratio:4/5;border-radius:10px;overflow:hidden">'+PHOTO+'</div>' for _ in range(3))}</div>
            <div id="yes" style="margin-top:22px;background:#111;color:#F0EEE9;text-align:center;font:700 34px G;padding:20px;border-radius:60px">{tr("Yes, publish")}</div>
          </div>
          <div id="ok" class="abs" style="left:0;top:0;width:100%;height:100%;display:flex;align-items:center;justify-content:center;opacity:0">
            <div style="width:220px;height:220px;border-radius:50%;background:#FF5B1F;display:flex;align-items:center;justify-content:center">
            <svg width="120" height="120" viewBox="0 0 24 24"><path id="ck" d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#111" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div></div>
          </div></div>
          <div class="abs" id="hl" style="opacity:0"><h1 style="font-size:{86 if not tall else 70}px;text-align:{'left' if not tall else 'center'}">{tr("You see it first.<br><em>Only what you<br>approve goes live.</em>")}</h1></div>
          <div class="abs" id="th" style="width:150px;height:150px;border-radius:50%;background:rgba(255,91,31,.35);border:4px solid #FF5B1F;opacity:0"></div>"""
    if scene == "logo":
        lw = 900 if not tall else 760
        svg = f'<svg viewBox="{LOGO["vb"]}" width="{lw}">'
        svg += LOGO["ay"].replace("<path", '<path id="ay"')
        svg += LOGO["top"].replace("<path", '<path id="top" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"')
        svg += LOGO["bottom"].replace("<path", '<path id="bot" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"')
        svg += LOGO["ticks"].replace("<path", '<path id="tk" opacity="0"')
        svg += LOGO["sitelab"].replace("<path", '<path id="sl" opacity="0"')
        svg += "</svg>"
        fs = 64 if not tall else 54
        return f"""<div class="abs" id="lg">{svg}</div>
          <div class="abs" id="tag" style="width:{W}px;text-align:center;opacity:0"><h1 style="font-size:{fs}px">{tr("Enjoy your free time.<br><em>We’ll take care of your online image.</em>")}</h1></div>
          <div class="abs" id="end" style="width:{W}px;text-align:center;opacity:0"><div style="display:inline-block;background:#FF5B1F;color:#111;font:700 44px G;padding:22px 46px;border-radius:70px">ayositelab.com</div>
          <div style="font:500 26px GM;color:#55524C;margin-top:26px;letter-spacing:.04em">{tr("Websites from €290 · English &amp; Italiano")}</div></div>"""


JS = r"""
const W=__W__,H=__H__,SC='__S__',TALL=H>W;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const p=(t,a,b)=>cl((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3), eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
function place(el,x,y,s=1,r=0,o=1){const w=el.offsetWidth,h=el.offsetHeight;el.style.transform=`translate(${x-w/2}px,${y-h/2}px) scale(${s}) rotate(${r}deg)`;el.style.opacity=o}
function render(t){
 const cx=W/2,cy=H/2;
 if(SC==='circle'){
  const R=+$('rc').getAttribute('r'),C=2*Math.PI*R;
  $('rc').style.strokeDasharray=C;$('rc').style.strokeDashoffset=C*(1-eio(p(t,0,1.3)));
  $('glow').style.opacity=.35*p(t,1.0,1.6)*(1-p(t,4.2,5));
  const push=1+0.05*eio(p(t,0,10));document.getElementById('st').style.transform=`scale(${push})`;
  const e=$('env'),drop=eo(p(t,.3,1.4)),fade=1-p(t,4.0,4.6);
  place(e,cx,cy-420*(1-drop)+ (TALL?0:0),1-0.15*p(t,3.6,4.6),-8*(1-drop),Math.min(drop*1.5,1)*fade);
  $('flap').style.transform=`perspective(600px) rotateX(${180*eio(p(t,1.4,2.2))}deg)`;
  const rise=eo(p(t,2.0,2.9)),spread=eo(p(t,2.6,3.4));
  $('ph1').style.transform=`translate(${-60*spread}px,${-150*rise}px) rotate(${-8*spread}deg)`;
  $('ph2').style.transform=`translate(${60*spread}px,${-130*rise}px) rotate(${7*spread}deg)`;
  const shrink=eio(p(t,3.4,4.6)),Rn=R-(R-(TALL?165:200))*shrink;
  $('rc').setAttribute('r',Rn);$('glow').setAttribute('r',Rn);
  $('rc').style.strokeDasharray=2*Math.PI*Rn;if(t>1.3)$('rc').style.strokeDashoffset=0;
  const keys=['web','ig','yt','fb'];
  const slots=TALL?[[-355,-190],[-355,215],[355,215],[355,-190]]:[[-700,0],[-385,0],[345,0],[650,0]];
  const sc=TALL?.56:.85;
  keys.forEach((k,i)=>{const a=p(t,3.6+i*.22,4.6+i*.22),[sx,sy]=slots[i];
   const fl=6*Math.sin((t+i)*1.6)*p(t,4.6,5.2);
   const fx=cx+sx*eo(a),fy=cy+sy*eo(a)+fl;
   place($('c_'+k),fx,fy,sc*(.6+.4*back(a)),0,cl(a*2));});
 }
 if(SC==='portfolio'){
  $('rg').style.transform=`rotate(${40*t}deg) scale(${1-.25*eio(p(t,4.6,5.6))})`;$('rg').style.opacity=1-.85*p(t,4.6,5.6);
  const R=TALL?300:340,pos=TALL?[[-.8,-1.65],[.8,-1.65],[-.8,1.65],[.8,1.65]]:[[-1.55,-.62],[1.55,-.62],[-1.55,.62],[1.55,.62]];
  for(let i=0;i<4;i++){const a=p(t,.3+i*.6,1.2+i*.6),el=$('s'+i);
   const [px,py]=pos[i];place(el,cx+px*R,cy+py*R+40*(1-eo(a)),(TALL?.75:.85)+.15*eo(a),0,eo(a)*(1-0.7*p(t,4.6,5.4)));
   el.querySelector('.dot').style.transform=`scale(${1+.6*Math.abs(Math.sin((t-i*.6)*3))})`;}
  const tx=$('tx'),a=p(t,4.8,5.8);place(tx,cx,cy+30*(1-eo(a)),1,0,eo(a));
 }
 if(SC==='approve'){
  const ph=$('ph'),a=eo(p(t,0,.6));place(ph,TALL?cx:cx+400,(TALL?cy+170:cy)+60*(1-a),TALL?.78:.96+.04*a,0,a);
  const hl=$('hl'),h=eo(p(t,.5,1.2));place(hl,TALL?cx:cx-330,TALL?cy-720:cy,1,0,h);
  const nt=$('nt'),b=back(p(t,.4,1.1));nt.style.transform=`translateY(${-160*(1-b)}px)`;nt.style.opacity=cl(p(t,.4,.8));
  const yes=$('yes'),r=ph.getBoundingClientRect(),y=yes.getBoundingClientRect();
  const press=p(t,2.0,2.25),rel=p(t,2.25,2.5);
  yes.style.transform=`scale(${1-.06*press+.06*rel})`;yes.style.background=t>2.2?'#FF5B1F':'#111';yes.style.color=t>2.2?'#111':'#F0EEE9';
  const th=$('th');place(th,y.left+y.width/2,y.top+y.height/2,1-.3*press,0,p(t,1.6,1.9)*(1-p(t,2.5,2.8)));
  const ok=$('ok');ok.style.opacity=p(t,2.6,2.9);nt.style.filter=`blur(${8*p(t,2.6,2.9)}px)`;
  $('ck').style.strokeDashoffset=1-eo(p(t,2.8,3.3));
 }
 if(SC==='logo'){
  const lg=$('lg');
  $('ay').style.opacity=eo(p(t,.2,1));$('ay').style.transform=`translateY(${60*(1-eo(p(t,.2,1.1)))}px)`;
  $('top').style.strokeDashoffset=1-eio(p(t,.7,1.6));
  $('bot').style.strokeDashoffset=1-eio(p(t,1.4,2.3));
  $('tk').style.opacity=p(t,2.1,2.4);
  $('sl').style.opacity=eo(p(t,2.3,3.1));$('sl').style.transform=`translateY(${30*(1-eo(p(t,2.3,3.1)))}px)`;
  const up=eio(p(t,3.6,4.6));
  place(lg,cx,cy-(TALL?420:250)*up,1-.45*up,0,1);
  const tg=$('tag'),a=p(t,4.2,5.1);place(tg,cx,cy+(TALL?-40:-10)+30*(1-eo(a)),1,0,eo(a));
  const en=$('end'),b=p(t,5.4,6.2);place(en,cx,cy+(TALL?260:200)+30*(1-eo(b)),1,0,eo(b));
 }
}
window.render=render;
"""


def build(scene, fmt):
    W, H = (1920, 1080) if fmt == "169" else (1080, 1920)
    js = JS.replace("__W__", str(W)).replace("__H__", str(H)).replace("__S__", scene)
    html = f"""<!doctype html><meta charset=utf-8><style>{CSS}</style>
<div id="st" style="width:{W}px;height:{H}px">{stage(W, H, scene)}</div><script>{js}</script>"""
    path = os.path.join(HERE, f"_{scene}_{fmt}.html")
    open(path, "w").write(html)
    return path, W, H


def main():
    scene, fmt = sys.argv[1], sys.argv[2]
    frames = None
    speed = float(sys.argv[sys.argv.index("--speed") + 1]) if "--speed" in sys.argv else 1.0
    if "--frames" in sys.argv:
        frames = [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
    os.makedirs(OUT, exist_ok=True)
    path, W, H = build(scene, fmt)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + path)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(800)
        if frames:
            for t in frames:
                pg.evaluate(f"render({t})")
                pg.screenshot(path=os.path.join(OUT, f"check_{scene}_{fmt}_{LANG}_{t:.1f}.png"))
        else:
            tmp = os.path.join(OUT, f"_{scene}_{fmt}.tmp.mp4")
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
            n = int(round(DUR[scene] / speed * FPS))
            for i in range(n):
                pg.evaluate(f"render({i / FPS * speed})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() == 0:
                os.replace(tmp, os.path.join(OUT, f"{scene}_{fmt}{'_it' if LANG=='it' else ''}.mp4"))
        b.close()
    os.remove(path)


if __name__ == "__main__":
    main()
