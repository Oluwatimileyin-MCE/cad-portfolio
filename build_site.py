#!/usr/bin/env python3
"""Tim Designs site builder. Run from the repo root:  python build_site.py
Needs Pillow:  pip install pillow
Writes index.html, sitemap.xml, robots.txt, .nojekyll, assets/thumbs/*.webp, assets/og.jpg
and prepends a website block to README.md (once). Never touches projects/."""
import datetime, html, json, sys
from pathlib import Path
from PIL import Image

SITE = "https://oluwatimileyin-mce.github.io/cad-portfolio/"
REPO = "https://github.com/Oluwatimileyin-MCE/cad-portfolio"
RAW = "https://raw.githubusercontent.com/Oluwatimileyin-MCE/cad-portfolio/main/"
EMAIL = "oluwatimileyinoluleye@gmail.com"
LI = "https://www.linkedin.com/in/oluwatimileyinoluleye"

# (section, folder, title, benefit-led line, status or None, image path inside the project)
# Status text comes from the README table (6 projects) or the START-HERE "Status" line.
# None = no status text was available: the card says so and links to the README.
P = [
 ("elec","jetson-orin-nx-case","Jetson Orin NX case","Two-part case that seats the 69.6 x 45 mm Orin NX module on four standoffs. Ships with STEP, STL and DXF plans.","Design release, Rev A","docs/images/01_iso_front_right.png"),
 ("elec","esp32-protective-case","ESP32 protective case","Protective case for an ESP32 board, with exploded view, technical drawing and a print simulation.",None,"images/closed_iso_top_right.png"),
 ("elec","orange-pi-zero-3-enclosure","Orange Pi Zero 3 enclosure","Gasketed enclosure with LCD window, card reader and angled vents. Prints without supports.","Design complete; interference-checked, print files released","docs/images/01-assembly-iso.png"),
 ("elec","raspberry-pi-5-enclosure","Raspberry Pi 5 enclosure","Two-part case with access to every port, GPIO and microSD, checked against a Pi 5 reference model.","Complete design release, Rev A","images/case_iso_front_right.png"),
 ("cab","outdoor-telecom-cabinet-system","Outdoor telecom cabinet system","RAN equipment cabinet with external battery cabinet, direct-air cooling hoods, 23RU rack and 12 kW DC power.","Design complete; Rev A released","docs/images/01-closed-front-right.png"),
 ("cab","outdoor-telecom-cabinet-23ru","23RU outdoor telecom cabinet","Pole-mount cabinet with louvred door, rear filter housing and a four-sheet drawing set with BOM and tolerances.","Design complete; Rev A released","docs/images/01-closed-front-right.png"),
 ("cab","outdoor-telecom-cabinet-900","Outdoor telecom cabinet 900","900 x 900 x 2060 mm cabinet with 30U rack, battery compartment and air conditioner, modelled with an opening door.","Complete design release, Rev A","docs/images/01-isometric-front-left.png"),
 ("cab","street-cabinet-22u","22U street cabinet","Fibre street cabinet with pyramid canopy, lockable doors and 52 base cable entries.","Design complete; Rev A released","docs/images/01-closed-front-right.png"),
 ("con","clip-lock-container","Clip-lock food container","Gasketed container with four latch clips. Snap-fit stress and interference checked in CAD.","Design complete; interference and snap-fit validated","docs/images/01-assembly-iso.png"),
 ("con","takeaway-container-750","750 mL takeaway container","Stackable clear pack with snap-fit lid and plug seal, fit-tested digitally.","Digitally verified; physical prototype testing pending","docs/images/03-lid-seated-on-base.png"),
 ("con","baby-feeding-bottle-240ml","240 mL baby feeding bottle","Glass bottle with silicone sleeve, steel quick-turn collar and anti-colic nipple, as a five-part STEP assembly.",None,"docs/images/01-iso-front-right.png"),
 ("con","bamboo-roll-on-cologne","Bamboo roll-on cologne","Glass roll-on bottle with bamboo cap and pine display case, with a five-sheet drawing set.",None,"docs/images/01-case-closed-iso-front-right.png"),
 ("con","e-perfume-bottle","E signature perfume bottle","Egg-round glass bottle with gold pebble cap and hidden snap sleeve. Three A3 sheets with parting lines and tolerances.","Design complete; Rev A released","docs/renders/E_01_Clear_Glass.png"),
 ("con","one-litre-water-flask","One-litre water flask","Threaded flask with a tethered cap and silicone gasket. Fit and motion checked in CAD.","Complete design release, Rev B","docs/images/01-iso-front-right.png"),
 ("con","stainless-steel-dining-set","Stainless steel dining set","Stone-top table and four wire-frame chairs, with a three-sheet drawing set, BOM and fabrication notes.","Design complete; Rev A released","docs/images/01-iso-front-right.png"),
 ("cnc","connecting-rod-cnc","Connecting rod","GD&T drawing, manufacturing plan, 14 posted NC programs and a CAM simulation video.","Complete design release, Rev A","images/cad_01_iso_front_top_right.png"),
 ("cnc","crosshead-body-cnc","Crosshead body","GD&T drawing, three-setup manufacturing plan and machine simulation video.","Design release, Rev A","images/crosshead-body-iso-front-right.png"),
 ("cnc","stuffing-box","Stuffing box","Assembly, body, gland and bush drawings with BOM and manufacturing notes.",None,"drawings/png/SB-001_General_Assembly.png"),
 ("cnc","cable-strain-relief-mold","Cable strain-relief mould","Strain-relief boot and its injection mould, shown closed, open and on a connector.",None,"images/01-boot-iso-top-right.png"),
]
SEC = {
 "elec":("work","Electronics enclosures","3D-printable cases sized to the board, with the mounting, cut-outs and fasteners worked out."),
 "cab":("cabinets","Outdoor cabinets","Sheet-metal telecom, power and fibre cabinets with drawing sets and fabrication data."),
 "con":("consumer","Consumer products and packaging","Containers, bottles and household products drawn for moulding, blowing or fabrication."),
 "cnc":("cnc","CNC-machined parts","Parts with GD&T drawings, manufacturing plans and CAM programs."),
}
EXTRA = {  # extra views per project (all paths exist in the repo listing)
 "jetson-orin-nx-case":["docs/images/11_interior_iso.png","docs/images/05_underside_iso.png"],
 "esp32-protective-case":["images/exploded_iso_top_right.png","images/base_with_board_iso_top_right.png"],
 "orange-pi-zero-3-enclosure":["docs/images/02-exploded-view.png","docs/images/05-base-interior-iso.png"],
 "raspberry-pi-5-enclosure":["images/case_iso_exploded.png","images/case_iso_rear_left.png"],
 "outdoor-telecom-cabinet-system":["docs/images/07-open-front-right.png","docs/images/18-section-a-a-isometric.png"],
 "outdoor-telecom-cabinet-23ru":["docs/images/07-open-front-right.png","docs/images/03-closed-rear-right.png"],
 "outdoor-telecom-cabinet-900":["docs/images/10-door-open-isometric.png","docs/images/11-door-open-interior.png"],
 "street-cabinet-22u":["docs/images/07-open-front-right.png","docs/images/03-closed-rear-right.png"],
 "clip-lock-container":["docs/images/04-underside-iso.png","docs/images/03-front-view.png"],
 "takeaway-container-750":["docs/images/01-base.png","docs/images/02-lid-with-thumb-tab.png"],
 "baby-feeding-bottle-240ml":["docs/images/12-exploded-iso.png","docs/images/10-section-iso.png"],
 "bamboo-roll-on-cologne":["docs/images/06-bottle-in-base-iso-front-right.png","docs/images/10-section-full.png"],
 "e-perfume-bottle":["docs/renders/E_02_Frosted_Glass.png","docs/renders/E_03_Tinted_Amber_Glass.png"],
 "one-litre-water-flask":["docs/images/08-cap-unscrewed.png","docs/images/06-cap-and-strap-closeup.png"],
 "stainless-steel-dining-set":["docs/images/06-chair-iso-front.png","docs/images/09-table-iso.png"],
 "connecting-rod-cnc":["images/cad_02_iso_front_top_left.png","images/sim_01.jpg"],
 "crosshead-body-cnc":["images/crosshead-body-iso-rear.png","images/toolpath-op10-adaptive-roughing.png"],
 "stuffing-box":["drawings/png/SB-002_Body.png","drawings/png/SB-003_Gland.png"],
 "cable-strain-relief-mold":["images/11-mold-open-with-boot-in-cavity.png","images/07-boot-on-connector-and-cable.png"],
}
STRIP = []
e = html.escape
root = Path(".")
thumbs = root / "assets" / "thumbs"
thumbs.mkdir(parents=True, exist_ok=True)
missing = []

def make_thumb(folder, rel, name):
    src = root / "projects" / folder / rel
    if not src.exists():
        missing.append(str(src)); return False
    im = Image.open(src)
    if im.mode not in ("RGB", "RGBA"): im = im.convert("RGBA")
    for suf, size, q in (("", 800, 80), ("-lg", 1600, 78), ("-s", 160, 70)):
        c = im.copy(); c.thumbnail((size, size)); c.save(thumbs / f"{name}{suf}.webp", "WEBP", quality=q, method=6)
    return True

def card(p):
    sec, f, title, desc, status, img = p
    names = []
    for i, rel in enumerate([img] + EXTRA.get(f, [])):
        n = f if i == 0 else f"{f}-{i+1}"
        if make_thumb(f, rel, n): names.append(n)
    if names:
        n = names[0]; STRIP.append((n, title))
        pic = (f'<button type="button" class="zoom" data-lg="assets/thumbs/{n}-lg.webp" aria-label="Enlarge {e(title)} render">'
               f'<img src="assets/thumbs/{n}.webp" data-raw="{RAW}assets/thumbs/{n}.webp" width="800" height="600" loading="lazy" '
               f'decoding="async" alt="{e(title)}: 3D render" onerror="imgFail(this)"></button>')
    else:
        pic = f'<div class="ph">{e(title)}</div>'
    tn = ""
    if len(names) > 1:
        tn = '<div class="tn">' + "".join(
            f'<button type="button" data-s="assets/thumbs/{x}.webp" data-lg="assets/thumbs/{x}-lg.webp" aria-label="Show view {k+1} of {e(title)}">'
            f'<img src="assets/thumbs/{x}-s.webp" alt="" width="64" height="48" loading="lazy"></button>' for k, x in enumerate(names)) + "</div>"
    st = (f'<p class="st"><b>Status:</b> {e(status)}</p>' if status else
          '<p class="st muted"><b>Status:</b> see the project README</p>')
    return (f'<article class="card"><div class="pic">{pic}</div>{tn}<div class="cb"><h3>{e(title)}</h3><p>{e(desc)}</p>{st}'
            f'<a class="lk" href="{REPO}/tree/main/projects/{f}">View drawings and files</a></div></article>')

def section(key):
    sid, h, sub = SEC[key]
    cards = "".join(card(p) for p in P if p[0] == key)
    return f'<section id="{sid}" class="sec fade"><div class="wrap"><h2>{h}</h2><p class="sub">{sub}</p><div class="grid">{cards}</div></div></section>'

CSS = open(Path(__file__).with_name("site.css")).read() if Path(__file__).with_name("site.css").exists() else ""
HEAD = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Tim Designs | PCB enclosure and sheet-metal cabinet design</title>
<meta name="description" content="Enclosure design, PCB enclosures, 3D-printable enclosures, sheet-metal cabinets and product design. STEP, STL and dimensioned drawings. Remote from Nigeria for hardware startups worldwide.">
<link rel="canonical" href="__SITE__"><meta name="theme-color" content="#0a1628">
<meta property="og:type" content="website"><meta property="og:title" content="Tim Designs: enclosures that fit your PCB and survive manufacturing">
<meta property="og:description" content="PCB enclosures, outdoor cabinets and manufacturable product design, delivered with STEP files, drawings and a specification.">
<meta property="og:url" content="__SITE__"><meta property="og:image" content="__SITE__assets/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%230a1628'/%3E%3Cpath d='M6 12l10-6 10 6v10l-10 6-10-6z' fill='none' stroke='%2322d3ee' stroke-width='2'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,800;112,900&family=IBM+Plex+Sans:wght@400;600&display=swap" rel="stylesheet">
<script defer data-domain="oluwatimileyin-mce.github.io" src="https://plausible.io/js/script.js"></script>
<script type="application/ld+json">__LD__</script><style>__CSS__</style></head><body>'''

ld = {"@context":"https://schema.org","@type":"ProfessionalService","name":"Tim Designs","url":SITE,"email":EMAIL,
 "description":"Enclosure, sheet-metal cabinet and product design for hardware teams, delivered remotely from Nigeria.",
 "image":SITE+"assets/og.jpg","areaServed":"Worldwide","address":{"@type":"PostalAddress","addressCountry":"NG"},
 "founder":{"@type":"Person","name":"Oluwatimileyin Oluleye","sameAs":[LI]},"sameAs":[LI,REPO],
 "knowsAbout":["Enclosure design","PCB enclosures","Sheet-metal cabinets","Product design","CNC machining drawings"]}

HERO = '''<header class="top"><div class="wrap bar"><a class="logo" href="#top">Tim Designs</a><nav aria-label="Main"><a href="#services">Services</a><a href="#work">Work</a><a href="#process">Process</a><a href="#faq">FAQ</a></nav><a class="btn" href="#quote">Get a quote</a></div></header>
<main id="top"><section class="hero"><div class="wrap hg"><div><h1>Enclosures that fit your PCB and survive manufacturing</h1>
<p class="lead">I turn PCBs and prototypes into manufacturable housings, delivered with STEP files, dimensioned drawings and a specification. Mechanical engineer based in Nigeria, working remotely with hardware teams worldwide.</p>
<p><a class="btn" href="#quote">Request a quote</a> <a class="btn ghost" href="#work">See the work</a></p></div>
<svg id="iso" viewBox="0 0 340 260" role="img" aria-label="Isometric enclosure drawing with the lid lifting off"><g class="ln">
<path pathLength="1" d="M99 175L160 210L255 155"/><path pathLength="1" d="M160 210V150M255 155V95M99 175V115"/>
<g class="lid"><path pathLength="1" d="M99 115L160 150L255 95L194 60Z"/><path pathLength="1" d="M99 103L160 138L255 83L194 48Z"/><path pathLength="1" d="M99 115V103M160 150V138M255 95V83M194 60V48"/></g>
<path class="dim" pathLength="1" d="M92 190L153 225M92 183v14M153 218v14"/><path class="dim" pathLength="1" d="M168 218L263 163M168 211v14M263 156v14"/><path class="dim" pathLength="1" d="M285 155V95M279 155h12M279 95h12"/></g>
<text x="86" y="224" class="dt">D</text><text x="222" y="204" class="dt">W</text><text x="296" y="129" class="dt">H</text></svg></div></section>'''

def facts():
    f = [("Quote in 48 hours","From a clear brief"),(f"{len(P)} projects","In the portfolio below"),("STEP + STL + PDF","Files in every pack"),("Remote, worldwide","Based in Nigeria")]
    return '<section class="facts"><div class="wrap fg">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in f) + "</div></section>"

WHY = '''<section class="sec fade"><div class="wrap"><h2>Why hardware teams hire me</h2><div class="grid3">
<div class="box"><h3>It fits first time</h3><p>I model from your board's mechanical drawing and check clearances and interference in CAD before anything is printed or cut.</p></div>
<div class="box"><h3>It can be made</h3><p>Wall thickness, draft, fasteners and tolerances are chosen for your process: 3D printing, sheet metal, moulding or machining.</p></div>
<div class="box"><h3>You get the full file pack</h3><p>STEP and STL models, dimensioned PDF drawings and a specification, ready to send to a printer or fabricator.</p></div></div></div></section>
<section id="services" class="sec fade alt"><div class="wrap"><h2>Services</h2><div class="grid4">
<div class="box"><h3>Electronics enclosures</h3><p>3D-printable cases for ESP32, Jetson Orin NX, Orange Pi, Raspberry Pi 5 and similar boards.</p></div>
<div class="box"><h3>Outdoor sheet-metal cabinets</h3><p>Telecom, power and fibre cabinets with general-arrangement drawings and fabrication data.</p></div>
<div class="box"><h3>Consumer products and packaging</h3><p>Containers, bottles and household products, drawn for production.</p></div>
<div class="box"><h3>CNC-machined parts</h3><p>GD&amp;T drawings, manufacturing plans and CAM toolpaths.</p></div></div></div></section>'''

PROC = '''<section id="process" class="sec fade alt"><div class="wrap"><h2>How a project runs</h2><ol class="steps">
<li><b>Brief</b>Send your board or prototype files and what the part must do.</li><li><b>Quote</b>A fixed scope and timeline, within 48 hours of a clear brief.</li>
<li><b>Concept</b>A first 3D model for you to check against the real hardware.</li><li><b>Revisions</b>We adjust until the fit and function are right.</li>
<li><b>Delivery</b>STEP, STL, dimensioned PDF drawings and the specification.</li></ol></div></section>
<section id="faq" class="sec fade"><div class="wrap two"><div><h2>What I need from you</h2><ul class="need"><li>The board's STEP file or mechanical drawing, or the exact model name</li><li>Connector, button and LED positions that must be reachable</li><li>How it will be made: 3D printing, sheet metal, moulding or machining</li><li>Quantity, deadline and where it will be used (indoor, outdoor, vehicle)</li></ul></div>
<div><h2>FAQ</h2>
<details><summary>How fast is a quote?</summary><p>I aim to quote within 48 hours of receiving a clear brief.</p></details>
<details><summary>Which files do I receive?</summary><p>STEP and STL models, dimensioned PDF drawings and a specification. Native Fusion files can be agreed per project.</p></details>
<details><summary>Have these designs been physically tested?</summary><p>Each project card states its status in plain words. Where it says physical testing is pending, it has not been done.</p></details>
<details><summary>Where are you based and how do we work?</summary><p>I am based in Nigeria and work remotely, communicating by email and shared files, with international clients.</p></details>
<details><summary>Can I use the portfolio designs?</summary><p>They are samples. Contact me to commission or license them.</p></details></div></div></section>'''

FORM = '''<section id="quote" class="sec fade alt"><div class="wrap two"><div><h2>Get a quote</h2><p class="sub">Tell me about the board or product. I reply within 24 hours.</p></div>
<form id="qf" novalidate><input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<label>Name<input name="name" required autocomplete="name"></label><label>Email<input name="email" type="email" required autocomplete="email"></label>
<label>Product or board<input name="product" required></label>
<label>Type of need<select name="need"><option>Electronics enclosure</option><option>Outdoor cabinet</option><option>Consumer product or packaging</option><option>CNC-machined part</option><option>Not sure</option></select></label>
<label>Quantity<input name="quantity"></label><label>Deadline<input name="deadline"></label>
<label class="full">Details<textarea name="details" rows="5" required></textarea></label>
<button class="btn" type="submit">Send request</button><p id="msg" role="status" aria-live="polite"></p><p class="full note">Prefer email? <a href="mailto:__EMAIL__">__EMAIL__</a></p><p class="full note">Your details are used only to reply to your request and are not sold or shared. This site counts visits with cookie-free analytics (Plausible).</p></form></div></section></main>
<footer><div class="wrap"><div class="tb"><div><span>Drawn by</span>Oluwatimileyin Oluleye</div><div><span>Brand</span>Tim Designs</div><div><span>Location</span>Nigeria, working remotely worldwide</div><div><span>Contact</span><a href="mailto:__EMAIL__">__EMAIL__</a></div></div><p>Portfolio designs are samples. Contact me to commission or license them.</p><p><a href="__LI__">LinkedIn</a> · <a href="__REPO__">GitHub repository</a></p></div></footer>
<div class="mbar"><a class="btn" href="#quote">Request a quote</a></div>'''

JS = '''<dialog id="lb" aria-label="Enlarged render"><button type="button" aria-label="Close">&times;</button><img alt=""></dialog>
<script>
const APPS_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbxIkM29InJ8k20k1Y9oyS_OeSlvb3lCEM8wFuXDkl9daJrF2O6xvSr5M8ndMJTaEPt1/exec"; // TODO: paste your Google Apps Script web app URL here
const TO = "__EMAIL__";
function imgFail(i){if(!i.dataset.t){i.dataset.t=1;i.src=i.dataset.raw}else{const d=document.createElement("div");d.className="ph";d.textContent=i.alt;i.replaceWith(d)}}
const iso=document.getElementById("iso"),rm=matchMedia("(prefers-reduced-motion: reduce)").matches;
if(!rm)addEventListener("scroll",()=>iso.style.setProperty("--lift",Math.min(scrollY/350,1)),{passive:true});
else iso.classList.add("still");
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}}),{threshold:.08});
document.querySelectorAll(".fade").forEach(n=>rm?n.classList.add("in"):io.observe(n));
const f=document.getElementById("qf"),m=document.getElementById("msg");
function mail(d){const b=Object.entries(d).filter(([k])=>k!="website").map(([k,v])=>k+": "+v).join("\\n");
location.href="mailto:"+TO+"?subject="+encodeURIComponent("Quote request: "+d.product)+"&body="+encodeURIComponent(b)}
async function send(d){
if(APPS_SCRIPT_URL){await fetch(APPS_SCRIPT_URL,{method:"POST",mode:"no-cors",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify(d)});return}
const r=await fetch("https://formsubmit.co/ajax/"+TO,{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify({...d,_subject:"Tim Designs quote: "+d.product,_replyto:d.email,_template:"table",_captcha:"false"})});
const j=await r.json();if(!r.ok||String(j.success)!=="true")throw new Error("send failed")}
const lb=document.getElementById("lb"),li=lb.querySelector("img");
document.addEventListener("click",ev=>{const t=ev.target.closest("button");if(!t)return;
if(t.classList.contains("zoom")){li.src=t.dataset.lg;li.alt=t.querySelector("img").alt;lb.showModal();return}
if(t.dataset.s){const z=t.closest(".card").querySelector(".zoom");z.querySelector("img").src=t.dataset.s;z.dataset.lg=t.dataset.lg}});
lb.addEventListener("click",()=>lb.close());
f.addEventListener("submit",async ev=>{ev.preventDefault();if(!f.checkValidity()){f.reportValidity();return}
const d=Object.fromEntries(new FormData(f));if(d.website){m.textContent="Thanks, I will reply within 24 hours.";return}
m.textContent="Sending...";
try{await send(d);
m.textContent="Thanks, I will reply within 24 hours.";f.reset()}
catch(x){m.textContent="Sorry, that did not send. Opening your email app instead.";mail(d)}});
</script></body></html>'''

secs = [section(k) for k in ("elec", "cab", "con", "cnc")]
tiles = "".join(f'<img src="assets/thumbs/{n}.webp" alt="{e(t)} render" width="240" height="180" loading="lazy" onerror="this.remove()">' for n, t in STRIP)
tiles2 = tiles.replace('alt="', 'data-x="').replace("<img ", '<img alt="" aria-hidden="true" ')
STRIPH = f'<section class="strip" aria-label="Render gallery"><div class="track">{tiles}{tiles2}</div></section>'
body = HEAD + HERO + STRIPH + facts() + WHY + "".join(secs) + PROC + FORM + JS
for k, v in {"__SITE__":SITE,"__LD__":json.dumps(ld),"__CSS__":CSS,"__EMAIL__":EMAIL,"__LI__":LI,"__REPO__":REPO}.items():
    body = body.replace(k, v)
# open-graph image from the best render
og = thumbs / "outdoor-telecom-cabinet-system.webp"
if og.exists():
    bg = Image.new("RGB", (1200, 630), "#0a1628")
    im = Image.open(og).convert("RGBA"); im.thumbnail((1000, 560))
    panel = Image.new("RGB", (im.width + 40, im.height + 40), "#eef3f8")
    panel.paste(im, (20, 20), im)
    bg.paste(panel, ((1200 - panel.width) // 2, (630 - panel.height) // 2))
    bg.save(root / "assets" / "og.jpg", quality=85)

(root / "index.html").write_text(body, encoding="utf-8")
(root / ".nojekyll").write_text("")
(root / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
(root / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc><lastmod>{datetime.date.today()}</lastmod></url></urlset>\n')

rd = root / "README.md"
block = (f"<!-- tim-designs-site -->\n# Tim Designs: enclosures that fit your PCB and survive manufacturing\n\n"
         f"**Live website: {SITE}**\n\nPCB enclosures, outdoor cabinets and manufacturable product design, delivered with STEP files, "
         f"dimensioned drawings and a specification. Based in Nigeria, working remotely. Portfolio designs are samples; "
         f"contact me to commission or license them.\n<!-- /tim-designs-site -->\n\n")
if rd.exists() and "tim-designs-site" not in rd.read_text(encoding="utf-8"):
    rd.write_text(block + rd.read_text(encoding="utf-8"), encoding="utf-8")

print(f"Built {len(P)} cards. Missing images: {len(missing)} (0 is the goal).")
for m in missing: print("MISSING IMAGE:", m)
