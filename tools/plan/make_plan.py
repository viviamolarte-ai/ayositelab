#!/usr/bin/env python3
"""AyoSiteLab - client content plan page.

Usage:  python3 tools/plan/make_plan.py plan.json

Builds <out_dir>/index.html: the client's own page with every post of the plan,
grouped as "Waiting for your OK", "Coming up" and "Already out", plus a month
calendar. The client can approve a post or ask for a change from the page
(Web3Forms -> info@ayositelab.com) or simply by replying to Carlo's email.

plan.json (all text shown to the client is in English):
{
  "business": "Sparkle Mobile Detailing",          # required
  "handle": "sparklemobiledetailing",              # optional
  "sector": "detailing",                           # same sectors as tools/preview (colour)
  "accent": "#1E6BFF",                             # optional
  "out_dir": "preview/<same folder as the preview>/plan",
  "preview_url": "https://ayositelab.com/preview/<folder>/",   # optional link back
  "example": false,                                # true = shows an "example plan" banner
  "posts": [
    {
      "id": "2026-12-16-a",                        # unique, used in the approval email
      "date": "2026-12-16", "time": "6:00 PM",     # time optional (client's local time)
      "platforms": ["instagram", "facebook", "tiktok"],
      "status": "to_approve",                      # to_approve | changes | scheduled | published | cancelled (hidden)
      "layout": "before_after",                    # before_after (2 photos) | single
      "photos": ["/path/before.jpg", "/path/after.jpg"],  # or "img/p3.jpg" = image already in out_dir/img
      "caption": "...", "hashtags": ["#a", "#b"],
      "links": {"instagram": "https://..."},       # published posts only, real links only
      "note": "Changed the first line as you asked" # optional, shown on the card
    }
  ]
}
Never invent facts in captions; dates are the real planned dates.
"""
import calendar, datetime as dt, html, json, os, re, sys
from PIL import Image, ImageOps

SECTOR_COLOURS = {"detailing": ("#1E6BFF", "#00C2FF"), "lawn": ("#1F9D55", "#A3D93B"),
    "cleaning": ("#0FA3A3", "#7BE0C8"), "windows": ("#1597E5", "#8FD3FF"), "handyman": ("#F08C00", "#FFD43B"),
    "painting": ("#7048E8", "#F783AC"), "pressure": ("#0B7285", "#3BC9DB"), "junk": ("#E8590C", "#FFA94D"),
    "fence": ("#8D5A2B", "#E9B872"), "other": ("#FF5B1F", "#FFB088")}
PLAT = {"instagram": ("Instagram", "ig"), "facebook": ("Facebook", "fb"), "tiktok": ("TikTok", "tt")}
STATUS = {"to_approve": ("Waiting for your OK", "s-wait"), "changes": ("We're making your changes", "s-chg"),
          "scheduled": ("Approved · scheduled", "s-sch"), "published": ("Published", "s-pub")}
WEB3FORMS_KEY = "d4461870-b3b4-4a02-b193-be1b1e977aff"  # same key as the site's contact form

def esc(s):
    return html.escape(str(s or ""), quote=True)

def img(src, dst, maxw=1080):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(dst, "JPEG", quality=80, progressive=True)
    return "img/" + os.path.basename(dst)

def nice_date(d):
    return d.strftime("%a %b ") + str(d.day)

def main(path):
    P = json.load(open(path))
    biz, out = P["business"], P["out_dir"]
    handle = P.get("handle") or re.sub(r"[^a-z0-9]", "", biz.lower())[:28]
    c1, c2 = SECTOR_COLOURS.get(P.get("sector", "other"), SECTOR_COLOURS["other"])
    c1 = P.get("accent") or c1
    initials = "".join(w[0] for w in re.findall(r"[A-Za-z0-9]+", biz)[:2]).upper() or "AY"
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    cache, posts = {}, []
    for p in P["posts"]:
        if p.get("status") == "cancelled":
            continue
        files = []
        for src in p["photos"]:
            if src.startswith("img/") and os.path.exists(os.path.join(out, src)):
                files.append(src)  # already published with the page: reuse it
                continue
            if src not in cache:
                n = len(os.listdir(os.path.join(out, "img"))) + 1
                while os.path.exists(os.path.join(out, "img", f"p{n}.jpg")):
                    n += 1
                cache[src] = img(src, os.path.join(out, "img", f"p{n}.jpg"))
            files.append(cache[src])
        q = dict(p, files=files, d=dt.date.fromisoformat(p["date"]))
        posts.append(q)
    today = dt.date.fromisoformat(P["today"]) if P.get("today") else dt.date.today()

    def card(p):
        label, cls = STATUS[p["status"]]
        chips = "".join(f'<span class="pchip {PLAT[k][1]}">{PLAT[k][0]}</span>' for k in p["platforms"] if k in PLAT)
        if p.get("layout") == "before_after" and len(p["files"]) >= 2:
            media = (f'<div class="ba"><div><img src="{p["files"][0]}" alt="Before" loading="lazy"><span class="tag">BEFORE</span></div>'
                     f'<div><img src="{p["files"][1]}" alt="After" loading="lazy"><span class="tag on">AFTER</span></div></div>')
        else:
            media = f'<div class="one"><img src="{p["files"][0]}" alt="" loading="lazy"></div>'
        tags = " ".join(esc(t) for t in p.get("hashtags", [])[:5])
        links = "".join(f'<a class="open" href="{esc(u)}">Open on {PLAT[k][0]} ↗</a>'
                        for k, u in (p.get("links") or {}).items() if k in PLAT and u)
        note = f'<p class="note">💬 {esc(p["note"])}</p>' if p.get("note") else ""
        when = nice_date(p["d"]) + (f' · {esc(p["time"])}' if p.get("time") else "")
        act = ""
        if p["status"] == "to_approve":
            act = (f'<div class="acts"><button class="ok" data-id="{esc(p["id"])}" data-when="{esc(when)}">Looks good ✅</button>'
                   f'<button class="chg" data-id="{esc(p["id"])}" data-when="{esc(when)}">Change something</button></div>')
        return f'''<article class="card" id="post-{esc(p["id"])}">
<div class="top"><span class="date">{when}</span><span class="st {cls}">{label}</span></div>
<div class="chips">{chips}</div>
<div class="phead"><span class="av">{initials}</span><b>{esc(handle)}</b></div>
{media}
<p class="cap">{esc(p.get("caption"))} <span class="ht">{tags}</span></p>{note}{links}{act}</article>'''

    wait = sorted([p for p in posts if p["status"] in ("to_approve", "changes")], key=lambda p: p["d"])
    coming = sorted([p for p in posts if p["status"] == "scheduled"], key=lambda p: p["d"])
    done = sorted([p for p in posts if p["status"] == "published"], key=lambda p: p["d"], reverse=True)

    def section(title, sub, items, empty):
        body = "".join(card(p) for p in items) or f'<p class="empty">{empty}</p>'
        return f'<section class="sec"><h2>{title} <small>{len(items)}</small></h2><p class="sub">{sub}</p><div class="cards">{body}</div></section>'

    # month calendars: every month that has a post, plus the current month
    months = sorted({(p["d"].year, p["d"].month) for p in posts} | {(today.year, today.month)})
    bydate = {}
    for p in posts:
        bydate.setdefault(p["d"], []).append(p)
    cals = ""
    for y, m in months:
        cells = "".join(f"<b>{d}</b>" for d in ("Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"))
        for week in calendar.Calendar().monthdatescalendar(y, m):
            for d in week:
                if d.month != m:
                    cells += "<span></span>"; continue
                ps = bydate.get(d, [])
                dots = "".join(f'<i class="{STATUS[p["status"]][1]}"></i>' for p in ps)
                inner = f'{d.day}<em>{dots}</em>'
                cls = "has" if ps else ""
                cls += " today" if d == today else ""
                if ps:
                    cells += f'<a class="{cls}" href="#post-{esc(ps[0]["id"])}">{inner}</a>'
                else:
                    cells += f'<span class="{cls}">{inner}</span>'
        cals += f'<div class="cal"><h3>{calendar.month_name[m]} {y}</h3><div class="grid">{cells}</div></div>'

    back = f'<a href="{esc(P["preview_url"])}">your first preview</a> · ' if P.get("preview_url") else ""
    banner = '<p class="demo">Example plan: sample dates and posts, to show how your page will work.</p>' if P.get("example") else ""
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{esc(biz)} – your content plan</title>
<style>
@font-face{{font-family:Geist;font-weight:400;src:url(/assets/fonts/geist-latin-400-normal.woff2) format('woff2')}}
@font-face{{font-family:Geist;font-weight:600;src:url(/assets/fonts/geist-latin-600-normal.woff2) format('woff2')}}
@font-face{{font-family:Geist;font-weight:700;src:url(/assets/fonts/geist-latin-700-normal.woff2) format('woff2')}}
:root{{--c1:{c1};--c2:{c2}}}*{{box-sizing:border-box}}
body{{margin:0;font-family:Geist,system-ui,sans-serif;color:#15161a;background:#f4f2ee}}
.hero{{background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;padding:44px 18px 36px;text-align:center}}
.hero small{{display:inline-block;background:rgba(255,255,255,.2);padding:6px 14px;border-radius:99px;font-weight:600;font-size:13px;letter-spacing:.04em}}
.hero h1{{font-size:clamp(30px,5.5vw,54px);letter-spacing:-.04em;line-height:1.04;margin:14px auto 10px;max-width:860px}}
.hero p{{font-size:18px;max-width:640px;margin:0 auto;opacity:.95}}
.demo{{background:#fff3bf;color:#5c4400;text-align:center;margin:0;padding:10px 16px;font-size:14px;font-weight:600}}
.count{{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:20px}}.count a{{background:#fff;color:#15161a;text-decoration:none;border-radius:14px;padding:10px 16px;font-weight:600;font-size:14px}}.count b{{font-size:20px;margin-right:6px}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 16px}}
.cals{{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;margin:28px 0 0}}
.cal{{background:#fff;border-radius:18px;padding:16px;width:330px;max-width:100%}}.cal h3{{margin:0 0 10px;font-size:17px}}
.cal .grid{{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center;font-size:13px}}
.cal .grid b{{color:#888;font-weight:600;font-size:11px}}.cal .grid span,.cal .grid a{{padding:6px 0;border-radius:8px;color:#15161a;text-decoration:none;min-height:38px}}
.cal .grid a{{background:#f1f3ff;font-weight:700}}.cal em{{display:flex;justify-content:center;gap:2px;margin-top:2px;min-height:6px}}.cal em i{{width:6px;height:6px;border-radius:50%}}
.cal .today{{outline:2px solid var(--c1)}}
.legend{{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;font-size:13px;color:#555;margin:12px 0 0}}.legend i{{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px}}
.s-wait{{background:#f59f00}}.s-chg{{background:#ae3ec9}}.s-sch{{background:#1c7ed6}}.s-pub{{background:#2f9e44}}
.sec{{margin:52px 0 0}}.sec h2{{font-size:clamp(24px,3.6vw,34px);letter-spacing:-.03em;margin:0}}.sec h2 small{{font-size:.6em;color:#888;font-weight:600}}.sub{{color:#555;margin:6px 0 18px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}}
.card{{background:#fff;border-radius:20px;padding:14px;box-shadow:0 10px 26px rgba(0,0,0,.06);scroll-margin-top:16px}}
.top{{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}}.date{{font-weight:700;font-size:16px}}
.st{{color:#fff;font-size:12px;font-weight:700;padding:4px 10px;border-radius:99px}}
.chips{{display:flex;gap:6px;margin:10px 0}}.pchip{{font-size:12px;font-weight:700;color:#fff;padding:4px 10px;border-radius:99px}}
.pchip.ig{{background:linear-gradient(45deg,#f9a825,#e1306c 50%,#833ab4)}}.pchip.fb{{background:#1877f2}}.pchip.tt{{background:#000;box-shadow:inset 2px 0 0 #25f4ee,inset -2px 0 0 #fe2c55}}
.phead{{display:flex;align-items:center;gap:8px;margin:0 0 8px;font-size:14px}}.av{{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;color:#fff;font-size:11px;font-weight:700;background:linear-gradient(135deg,var(--c1),var(--c2))}}
.ba{{display:flex;aspect-ratio:1;border-radius:12px;overflow:hidden}}.ba div{{flex:1;position:relative}}.ba div+div{{border-left:3px solid #fff}}
.ba img,.one img{{width:100%;height:100%;object-fit:cover;display:block}}.one{{aspect-ratio:4/5;border-radius:12px;overflow:hidden}}
.tag{{position:absolute;left:8px;bottom:8px;background:rgba(0,0,0,.65);color:#fff;font-size:10px;font-weight:700;letter-spacing:.08em;padding:4px 7px;border-radius:6px}}.tag.on{{background:var(--c1)}}
.cap{{font-size:14px;line-height:1.45;margin:10px 2px}}.ht{{color:var(--c1)}}
.note{{background:#f8f0fc;border-radius:10px;padding:8px 10px;font-size:13px;margin:6px 0}}
.open{{display:inline-block;margin:4px 8px 0 0;font-size:14px;font-weight:600;color:var(--c1)}}
.acts{{display:flex;gap:8px;margin-top:10px}}.acts button{{flex:1;font:inherit;font-weight:700;font-size:14px;padding:11px;border-radius:99px;cursor:pointer;border:2px solid var(--c1)}}
.acts .ok{{background:var(--c1);color:#fff}}.acts .chg{{background:#fff;color:var(--c1)}}
.empty{{background:#fff;border-radius:16px;padding:18px;color:#666;margin:0}}
dialog{{border:0;border-radius:20px;padding:22px;width:min(520px,92vw)}}dialog::backdrop{{background:rgba(0,0,0,.45)}}
dialog form{{display:flex;flex-direction:column;gap:12px}}dialog label{{display:flex;flex-direction:column;gap:6px;font-weight:600}}
dialog textarea{{font:inherit;min-height:110px;padding:12px;border:1.5px solid #15161a;border-radius:12px}}
dialog .row{{display:flex;gap:8px}}dialog .row button{{flex:1;font:inherit;font-weight:700;padding:12px;border-radius:99px;cursor:pointer;border:2px solid var(--c1)}}
dialog .send{{background:var(--c1);color:#fff}}dialog .cancel{{background:#fff;color:var(--c1)}}
.foot{{margin:60px 0 0;padding:40px 18px;text-align:center;background:#15161a;color:#fff}}.foot a{{color:#fff}}.foot p{{margin:6px auto;max-width:640px}}.fine{{font-size:12px;opacity:.6}}
</style></head><body>
{banner}<header class="hero"><small>YOUR CONTENT PLAN</small><h1>{esc(biz)}: every post, in one place</h1>
<p>Here you see what's waiting for your OK, what's coming up and what's already out. Approve a post here, or just reply "ok" to Carlo's email.</p>
<div class="count"><a href="#wait"><b>{len(wait)}</b>waiting for your OK</a><a href="#coming"><b>{len(coming)}</b>coming up</a><a href="#done"><b>{len(done)}</b>already out</a></div></header>
<main class="wrap">
<div class="cals">{cals}</div>
<div class="legend"><span><i class="s-wait"></i>Waiting for your OK</span><span><i class="s-chg"></i>Being changed</span><span><i class="s-sch"></i>Scheduled</span><span><i class="s-pub"></i>Published</span></div>
<div id="wait">{section("Waiting for your OK", "Nothing goes out until you say so.", wait, "All caught up: nothing to approve right now.")}</div>
<div id="coming">{section("Coming up", "Approved and scheduled. Want to change one? Reply to Carlo's email.", coming, "Nothing scheduled yet. Send us a couple of job photos and we'll plan the next posts.")}</div>
<div id="done">{section("Already out", "Everything we've published for you, newest first.", done, "Your first posts will show up here once they're out.")}</div>
</main>
<dialog id="dlg"><form id="pform" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
<input type="hidden" name="subject" id="psubj" value="">
<input type="hidden" name="from_name" value="AyoSiteLab content plan">
<input type="hidden" name="business" value="{esc(biz)}">
<input type="hidden" name="plan" value="https://ayositelab.com/{esc(out.strip('/'))}/">
<input type="hidden" name="post_id" id="pid"><input type="hidden" name="decision" id="pdec">
<input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
<h3 id="ptitle" style="margin:0"></h3>
<label id="pmsgl">What should we change?<textarea name="message" id="pmsg"></textarea></label>
<div class="row"><button type="button" class="cancel" id="pcancel">Cancel</button><button type="submit" class="send" id="psend">Send</button></div>
<p id="pdone" hidden style="margin:0;font-weight:600">Thanks! Carlo got your message.</p><p id="perr" hidden style="margin:0;color:#8a1f00">Something went wrong. Please reply to Carlo's email instead.</p>
</form></dialog>
<footer class="foot"><p>Questions? Reply to any of Carlo's emails.</p><p class="fine">{back}Prepared by AyoSiteLab (<a href="https://ayositelab.com">ayositelab.com</a>). This page is private: only people with the link can see it.</p></footer>
<script>
var dlg=document.getElementById('dlg'),f=document.getElementById('pform');
function open_(b,ok){{document.getElementById('pid').value=b.dataset.id;document.getElementById('pdec').value=ok?'APPROVED':'CHANGE REQUESTED';
document.getElementById('psubj').value='Plan: {esc(biz)} – '+b.dataset.when+' – '+(ok?'APPROVED':'change requested');
document.getElementById('ptitle').textContent=(ok?'Approve the post of ':'Change the post of ')+b.dataset.when+'?';
document.getElementById('pmsgl').style.display=ok?'none':'flex';var m=document.getElementById('pmsg');m.required=!ok;m.value=ok?'Looks good, please publish.':'';
document.getElementById('psend').textContent=ok?'Yes, approve':'Send';document.getElementById('pdone').hidden=true;document.getElementById('perr').hidden=true;document.getElementById('psend').disabled=false;dlg.showModal();}}
document.querySelectorAll('.acts .ok').forEach(function(b){{b.onclick=function(){{open_(b,true);}};}});
document.querySelectorAll('.acts .chg').forEach(function(b){{b.onclick=function(){{open_(b,false);}};}});
document.getElementById('pcancel').onclick=function(){{dlg.close();}};
f.addEventListener('submit',function(e){{e.preventDefault();var s=document.getElementById('psend');s.disabled=true;s.textContent='Sending…';
fetch(f.action,{{method:'POST',headers:{{'Accept':'application/json'}},body:new FormData(f)}}).then(function(r){{return r.json();}}).then(function(j){{if(!j.success)throw j;document.getElementById('pdone').hidden=false;s.textContent='Sent';
var c=document.getElementById('post-'+document.getElementById('pid').value);if(c){{var a=c.querySelector('.acts');if(a)a.outerHTML='<p class="note">✔ Sent to Carlo: '+document.getElementById('pdec').value.toLowerCase()+'</p>';}}setTimeout(function(){{dlg.close();}},1400);}})
.catch(function(){{document.getElementById('perr').hidden=false;s.disabled=false;s.textContent='Send';}});}});
</script>
</body></html>'''
    open(os.path.join(out, "index.html"), "w").write(page)
    print(os.path.join(out, "index.html"))

if __name__ == "__main__":
    main(sys.argv[1])
