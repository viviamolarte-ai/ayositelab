#!/usr/bin/env python3
"""AyoSiteLab - "Tell us about your business" interview page for a new client.

Usage:  python3 tools/plan/make_intake.py intake.json

intake.json:
{
  "business": "Sparkle Mobile Detailing",              # required
  "sector": "detailing",                               # colours, same sectors as the preview
  "accent": "#1E6BFF",                                 # optional
  "out_dir": "preview/<client folder>/about",          # page goes here
  "plan_url": "https://ayositelab.com/preview/<client folder>/plan/"   # used to match the answers to the client
}
The answers arrive by email (Web3Forms -> info@ayositelab.com) with subject
"Plan: About <business> (interview)", so the Clienti task handles them and the
Accoglienza task skips them. The client can also answer by replying to Carlo's email.
No personal data is written into the page.
"""
import html, json, os, sys

COL = {"detailing": ("#1E6BFF", "#00C2FF"), "lawn": ("#1F9D55", "#A3D93B"), "cleaning": ("#0FA3A3", "#7BE0C8"),
       "windows": ("#1597E5", "#8FD3FF"), "handyman": ("#F08C00", "#FFD43B"), "painting": ("#7048E8", "#F783AC"),
       "pressure": ("#0B7285", "#3BC9DB"), "junk": ("#E8590C", "#FFA94D"), "fence": ("#8D5A2B", "#E9B872"),
       "other": ("#FF5B1F", "#FFB088")}
KEY = "d4461870-b3b4-4a02-b193-be1b1e977aff"  # same Web3Forms key as the site's contact form

# (name, label, hint, kind, required)
QUESTIONS = [
    ("first_name", "Your first name", "So your customers can put a name to the business.", "text", False),
    ("what_we_do", "What does your business do?", "One or two sentences, the way you'd say it to a new customer.", "area", True),
    ("services", "Which services do you offer?", "One per line. Only what you really do.", "area", True),
    ("area", "Where do you work?", "Towns, neighborhoods or how far you travel.", "text", True),
    ("how_to_book", "How should customers book or contact you?", "Phone, text, website, booking link… This goes in your posts.", "text", True),
    ("hours", "When do you work?", "Days and hours, if you want them in your posts.", "text", False),
    ("why_us", "What do your customers like most about you?", "In your own words. What makes you different?", "area", False),
    ("advice", "What do you always tell your customers?", "The advice you give again and again. We turn it into tip posts.", "area", False),
    ("customers", "Who are your typical customers?", "For example: busy families, car lovers, landlords, small offices.", "text", False),
    ("never", "Anything we should never say or post?", "Prices, promises, topics you'd rather avoid.", "area", False),
]

def esc(s):
    return html.escape(str(s or ""), quote=True)

def main(path):
    I = json.load(open(path))
    biz, out = I["business"], I["out_dir"]
    c1, c2 = COL.get(I.get("sector", "other"), COL["other"])
    c1 = I.get("accent") or c1
    os.makedirs(out, exist_ok=True)
    fields = ""
    for i, (name, label, hint, kind, req) in enumerate(QUESTIONS, 1):
        r = " required" if req else ""
        opt = "" if req else ' <span class="opt">optional</span>'
        inp = (f'<textarea name="{name}"{r}></textarea>' if kind == "area"
               else f'<input type="text" name="{name}"{r}>')
        fields += f'<label><b>{i}. {esc(label)}{opt}</b><small>{esc(hint)}</small>{inp}</label>\n'
    n = len(QUESTIONS)
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{esc(biz)} – tell us about your business</title>
<style>
@font-face{{font-family:Geist;font-weight:400;src:url(/assets/fonts/geist-latin-400-normal.woff2) format('woff2')}}
@font-face{{font-family:Geist;font-weight:600;src:url(/assets/fonts/geist-latin-600-normal.woff2) format('woff2')}}
@font-face{{font-family:Geist;font-weight:700;src:url(/assets/fonts/geist-latin-700-normal.woff2) format('woff2')}}
:root{{--c1:{c1};--c2:{c2}}}*{{box-sizing:border-box}}
body{{margin:0;font-family:Geist,system-ui,sans-serif;color:#15161a;background:#f4f2ee}}
.hero{{background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;padding:44px 18px 40px;text-align:center}}
.hero small{{display:inline-block;background:rgba(255,255,255,.2);padding:6px 14px;border-radius:99px;font-weight:600;font-size:13px;letter-spacing:.04em}}
.hero h1{{font-size:clamp(30px,5.5vw,50px);letter-spacing:-.04em;line-height:1.05;margin:14px auto 10px;max-width:820px}}
.hero p{{font-size:18px;max-width:620px;margin:0 auto;opacity:.95;line-height:1.5}}
.box{{max-width:720px;margin:-18px auto 60px;background:#fff;border-radius:22px;padding:26px 22px;box-shadow:0 18px 40px rgba(0,0,0,.08)}}
form{{display:flex;flex-direction:column;gap:22px}}
label{{display:flex;flex-direction:column;gap:6px}}label b{{font-size:17px}}label small{{color:#666;font-size:14px}}
.opt{{font-weight:400;color:#999;font-size:13px;margin-left:6px}}
input[type=text],textarea,select{{font:inherit;padding:13px 15px;border:1.5px solid #15161a;border-radius:12px;background:#fff;width:100%}}
textarea{{min-height:96px;resize:vertical}}
fieldset{{border:0;padding:0;margin:0;display:flex;flex-direction:column;gap:8px}}legend{{font-weight:700;font-size:17px;margin-bottom:6px}}
fieldset small{{color:#666;font-size:14px}}
.row{{display:flex;flex-wrap:wrap;gap:8px}}.row label{{flex-direction:row;align-items:center;gap:8px;background:#f4f2ee;border-radius:99px;padding:9px 14px;font-size:15px;cursor:pointer}}
.row input{{width:18px;height:18px;margin:0}}
.ok{{flex-direction:row;align-items:flex-start;gap:10px;font-size:14px;color:#444}}.ok input{{width:18px;height:18px;margin-top:2px}}
button{{background:var(--c1);color:#fff;border:0;font:inherit;font-weight:700;padding:16px;border-radius:99px;cursor:pointer;font-size:17px}}
.note{{background:#f1f3ff;border-radius:14px;padding:14px 16px;font-size:15px;line-height:1.5}}
.thanks{{text-align:center;padding:30px 6px}}.thanks b{{display:block;font-size:26px;margin-bottom:8px}}
.err{{color:#8a1f00;font-size:14px}}.fine{{text-align:center;font-size:12px;color:#888;margin:-40px 0 40px;padding:0 16px}}
</style></head><body>
<header class="hero"><small>WELCOME TO AYOSITELAB</small><h1>Tell us about {esc(biz)}</h1>
<p>Your posts should sound like you, not like a robot. Answer what you can: it takes about 5 minutes, and we only write what you tell us here.</p></header>
<div class="box"><div class="thanks" id="thanks" hidden><b>Thank you!</b>Carlo has your answers. Your first post, a short "Meet {esc(biz)}", will be in your content plan for your OK.</div>
<form id="f" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="{KEY}">
<input type="hidden" name="subject" value="Plan: About {esc(biz)} (interview)">
<input type="hidden" name="from_name" value="AyoSiteLab interview">
<input type="hidden" name="business" value="{esc(biz)}">
<input type="hidden" name="plan" value="{esc(I.get("plan_url", ""))}">
<input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
{fields}<fieldset><legend>{n+1}. How should your posts sound?</legend><div class="row">
<label><input type="radio" name="tone" value="Friendly and casual" checked>Friendly and casual</label>
<label><input type="radio" name="tone" value="Professional">Professional</label>
<label><input type="radio" name="tone" value="Fun and bold">Fun and bold</label></div></fieldset>
<fieldset><legend>{n+2}. Where do you want to post?</legend><small>Pick all that apply.</small><div class="row">
<label><input type="checkbox" name="platforms" value="Instagram" checked>Instagram</label>
<label><input type="checkbox" name="platforms" value="Facebook" checked>Facebook</label>
<label><input type="checkbox" name="platforms" value="TikTok">TikTok</label></div></fieldset>
<fieldset><legend>{n+3}. People in your photos</legend><div class="row">
<label><input type="radio" name="faces" value="Never show faces: blur them" checked>Never show faces: blur them</label>
<label><input type="radio" name="faces" value="Faces OK, only of people who agreed">Faces OK, only of people who agreed</label></div></fieldset>
<label><b>{n+4}. Anything else we should know?</b> <span class="opt">optional</span><textarea name="other"></textarea></label>
<p class="note">Got a logo, or a photo of you or your van for your first post? Just reply to Carlo's email and attach it.</p>
<label class="ok"><input required type="checkbox"><span>I've read the <a href="/privacy.html">privacy policy</a>. AyoSiteLab will use these answers only to write my posts and website.</span></label>
<button type="submit">Send my answers</button>
<span class="err" id="err" hidden>Something went wrong. Please reply to Carlo's email with your answers instead.</span>
</form></div>
<p class="fine">AyoSiteLab · <a href="https://ayositelab.com">ayositelab.com</a> · This page is private: only people with the link can see it.</p>
<script>
var f=document.getElementById('f');
f.addEventListener('submit',function(e){{e.preventDefault();var b=f.querySelector('button');b.disabled=true;b.textContent='Sending…';
var d=new FormData(f);var p=d.getAll('platforms');d.delete('platforms');d.append('platforms',p.join(', ')||'none chosen');
fetch(f.action,{{method:'POST',headers:{{'Accept':'application/json'}},body:d}}).then(function(r){{return r.json();}}).then(function(j){{if(!j.success)throw j;f.hidden=true;f.style.display='none';document.getElementById('thanks').hidden=false;window.scrollTo(0,0);}})
.catch(function(){{document.getElementById('err').hidden=false;b.disabled=false;b.textContent='Send my answers';}});}});
</script>
</body></html>'''
    open(os.path.join(out, "index.html"), "w").write(page)
    print(os.path.join(out, "index.html"))

if __name__ == "__main__":
    main(sys.argv[1])
