#!/usr/bin/env python3
import pathlib
ROOT=pathlib.Path(__file__).parent
CSS="""
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,Arial,sans-serif;background:#070812;color:#f5f3ff;line-height:1.6}
a{color:#8be9ff}header{padding:28px 6vw;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;border-bottom:1px solid #2a2a4a}
.brand{font-weight:900;letter-spacing:.04em}.hero{padding:64px 6vw;display:grid;grid-template-columns:1.2fr .8fr;gap:36px;align-items:center}
h1{font-size:clamp(2.4rem,6vw,5rem);line-height:.95;margin:.2em 0}h2{font-size:2rem}.tag{color:#ffd166;font-weight:800;text-transform:uppercase;letter-spacing:.14em}
.hero img{width:100%;border-radius:24px;border:1px solid #3b3b66}.grid{padding:20px 6vw 64px;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}
.card{background:#111128;border:1px solid #2d2d55;border-radius:20px;padding:22px}.card img{width:100%;border-radius:14px}
.btn{display:inline-block;background:#7c3aed;color:white;padding:12px 18px;border-radius:999px;text-decoration:none;font-weight:800;margin:6px 6px 6px 0}
.btn.alt{background:#151532;border:1px solid #44447a}footer{padding:28px 6vw;border-top:1px solid #2a2a4a;color:#b8b8d9}
@media(max-width:800px){.hero{grid-template-columns:1fr}}
"""
def page(folder,title,brand,tag,h1,intro,cards,hero="../shared/hero.jpg"):
    cards_html="".join(f'<article class="card">{c}</article>' for c in cards)
    html=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{intro}"><style>{CSS}</style></head><body>
<header><div class="brand">{brand}</div><nav><a href="../merch/">Merch</a> · <a href="../developer/">Developer</a> · <a href="../music/">Music</a> · <a href="../services/">Services</a></nav></header>
<main><section class="hero"><div><div class="tag">{tag}</div><h1>{h1}</h1><p>{intro}</p></div><img src="{hero}" alt="ANiMExANiME Universe mystery artwork, no face shown"></section>
<section class="grid">{cards_html}</section></main>
<footer>© ANiMExANiME Universe. Original artwork and projects. No face, no private email shown.</footer></body></html>"""
    p=ROOT/folder/"index.html";p.parent.mkdir(parents=True,exist_ok=True);p.write_text(html)

page("merch","ANiMExANiME Universe Merch","ANiMExANiME Universe","Merch — coming soon",
"Wear the Universe.","Original ANiMExANiME Universe and TSGG designs are being prepared for a free print-on-demand store. Nothing is for sale yet, and no payment or bank details are collected on this page.",
["<h2>Universe Tee</h2><p>Original mystery-hero design. Final product, sizes, and price will be shown only when the store is live.</p>",
"<h2>Universe Hoodie</h2><p>Clean ANiMExANiME Universe artwork — merch branding without TECH.</p>",
"<h2>TSGG Hoodie</h2><p>Touch Screen Gaming Gang community design, kept as its own community line.</p>",
"<h2>Launch note</h2><p>Free print-on-demand first, original designs only. Store link will replace this note after ANiME approves products, prices, and payout setup.</p>"])

repos=[("AI Sentiment Analyzer","animex-ai-sentiment-analyzer"),("AI Recommender","animex-ai-recommender"),("AI Chatbot","animex-ai-chatbot"),
("Password Strength Checker","animex-password-strength-checker"),("Pixel Quest Game","animex-pixel-quest-game"),
("Task Quest Planner","animex-task-quest-planner"),("Safe File Organizer","animex-safe-file-organizer")]
page("developer","ANiMExANiME Universe TECH — Developer","ANiMExANiME Universe TECH","Developer",
"Games, AI tools, and cybersecurity utilities.","Open, runnable projects by ANiME — built one real tool at a time. Source code and documentation live on GitHub.",
[f'<h2>{n}</h2><p>Original open-source project.</p><a class="btn" href="https://github.com/AnimexAnime/{r}">View on GitHub</a>' for n,r in repos]+
['<h2>All projects</h2><p>Follow new releases and updates.</p><a class="btn alt" href="https://github.com/AnimexAnime">GitHub profile</a>'])

albums=[("EDM / Dub / Bass","Bass Drop Anthem — sick drops and turn-ups.","https://suno.com/album/9be35689-65bd-4621-a22a-b412e4fc4a17","01-summer-edm-theme-thumbnail.jpg"),
("Rap","Run It Up — pure hip-hop, chant hook on repeat.","https://suno.com/album/ea4657e1-c3eb-4ccb-b145-d6bd3acb0603","03-og-rap-thumbnail.jpg"),
("Rock","Lightning In My Veins — arena rock.","https://suno.com/album/b9326ef6-143a-48fc-b3f7-31df61985bca","04-rock-thumbnail.jpg"),
("Jazz","Midnight Saxophone — smooth jazz and sax.","https://suno.com/album/db7cdee7-14f1-42f6-a4f2-3013b7a07d89","05-jazz-saxophone-thumbnail.jpg"),
("Pop","Stuck In My Head — addictive pop hooks.","https://suno.com/album/e403f97a-465b-4ab4-91a7-cbda95b3e541","02-summer-edm-pop-thumbnail.jpg")]
page("music","ANiMExANiME Universe Music","ANiMExANiME Universe Music","Music — each genre separate",
"Addictive songs. Separate worlds.","EDM/dub/bass, rap, rock, jazz, and pop — never mixed together. Listen on Suno now; YouTube uploads follow when download rights are sorted, free-first.",
[f'<img src="{img}" alt="{g} artwork"><h2>{g}</h2><p>{d}</p><a class="btn" href="{u}">Listen on Suno</a>' for g,d,u,img in albums]+
['<h2>YouTube</h2><p>ANiMExANiME Universe Music videos and community posts are coming to the channel.</p><a class="btn alt" href="https://www.youtube.com/@animexanimeYT">YouTube channel</a>'])

page("services","ANiMExANiME Universe TECH — Services","ANiMExANiME Universe TECH","Services",
"Network security. IT. AI.","ANiME provides network-security, IT-consulting, and AI-development help for small teams and creators — practical, plain-language, and privacy-first.",
["<h2>Network Security & Cyber Attacks</h2><p>Account hardening, safer sign-ins, device and network checks, and plain-language guidance after suspicious activity.</p>",
"<h2>IT Consulting</h2><p>Setup, troubleshooting, streaming/creator tech, and small-business systems — explained step by step.</p>",
"<h2>AI Development</h2><p>AI assistants, chatbots, recommenders, and workflow tools, prototyped fast and documented clearly.</p>",
"<h2>Proof of work</h2><p>See runnable AI, game, and cybersecurity projects before you reach out.</p><a class=\"btn\" href=\"https://github.com/AnimexAnime\">GitHub projects</a><p>Contact form coming with the live domain — no private email is shown here.</p>"])
print("built 4 sites")
