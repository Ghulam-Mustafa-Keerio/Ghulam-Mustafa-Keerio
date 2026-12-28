#!/usr/bin/env python3
"""Builds every animated SVG in assets/. No third-party packages or widget services.
Edit the text below, then run: python build.py
With GH_TOKEN set (the GitHub Action does this) it also draws live stats."""
import datetime, json, os, random, urllib.request
from html import escape

USER = "Ghulam-Mustafa-Keerio"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
CYAN, VIOLET, PINK, GREEN, TEXT, MUTED = "#22d3ee", "#a78bfa", "#f472b6", "#4ade80", "#e6edf3", "#8b949e"
SANS = "'Segoe UI',Ubuntu,Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"


def t(x, y, s, size=14, fill=TEXT, extra="", font=SANS):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'


def save(name, w, h, body, label):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
<defs>
<linearGradient id="g" x1="0" x2="1" y1="0" y2="1">
<stop offset="0" stop-color="{CYAN}"><animate attributeName="stop-color" values="{CYAN};{VIOLET};{PINK};{CYAN}" dur="9s" repeatCount="indefinite"/></stop>
<stop offset="1" stop-color="{PINK}"><animate attributeName="stop-color" values="{PINK};{CYAN};{VIOLET};{PINK}" dur="9s" repeatCount="indefinite"/></stop>
</linearGradient>
<linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#161032"/></linearGradient>
</defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="url(#bg)" stroke="url(#g)" stroke-width="1.5"/>
{body}
</svg>'''
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


def hero():
    random.seed(7)
    b = []
    # neural network with signals travelling along the links
    layers = [[(600, y) for y in (60, 120, 180, 240)], [(680, y) for y in (90, 150, 210)],
              [(760, y) for y in (60, 120, 180, 240)], [(830, 150)]]
    n = 0
    for a, c in zip(layers, layers[1:]):
        for x1, y1 in a:
            for x2, y2 in c:
                b.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#30365a" fill="none"/>')
                if n % 3 == 0:
                    b.append(f'<circle r="2.5" fill="{CYAN}"><animateMotion dur="{1.6+random.random()*2:.1f}s" repeatCount="indefinite" path="M{x1} {y1}L{x2} {y2}"/></circle>')
                n += 1
    for layer in layers:
        for x, y in layer:
            b.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#161032" stroke="url(#g)" stroke-width="2"><animate attributeName="r" values="6;9;6" dur="{2+random.random()*2:.1f}s" repeatCount="indefinite"/></circle>')
    for _ in range(35):
        b.append(f'<circle cx="{random.randint(20,560)}" cy="{random.randint(20,280)}" r="1.3" fill="{TEXT}" opacity="0"><animate attributeName="opacity" values="0;.8;0" dur="{random.uniform(2,6):.1f}s" begin="{random.uniform(0,4):.1f}s" repeatCount="indefinite"/></circle>')
    b.append(t(44, 80, "Assalam-o-Alaikum, I'm", 20, MUTED))
    b.append(t(42, 140, "Ghulam Mustafa", 56, "url(#g)", 'font-weight="800"'))
    roles = ["AI Engineer", "Data Science Graduate", "Generative AI Developer", "Data Analyst", "Data Annotator (English + Urdu)"]
    total = len(roles) * 3.5
    for i, r in enumerate(roles):
        s, width = i / len(roles), len(r) * 13.3
        k = [0, s, s + .07, s + .175, s + .195, 1]
        v = [0, 0, width, width, 0, 0]
        if i == 0:
            k, v = k[1:], v[1:]
        b.append(f'<clipPath id="c{i}"><rect x="44" y="160" height="40" width="0"><animate attributeName="width" values="{";".join(f"{x:.0f}" for x in v)}" keyTimes="{";".join(f"{x:.3f}" for x in k)}" dur="{total}s" repeatCount="indefinite"/></rect></clipPath>')
        attr = f'textLength="{width:.0f}" lengthAdjust="spacingAndGlyphs"'
        b.append(f'<g clip-path="url(#c{i})">{t(44, 188, r, 22, CYAN, attr, MONO)}</g>')
    b.append(t(44, 232, "QUEST Nawabshah  •  Open to work in Karachi", 16, MUTED))
    b.append(f'<circle cx="50" cy="258" r="6" fill="{GREEN}"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    b.append(t(64, 263, "Available for Data, AI and IT roles", 14, GREEN))
    save("hero.svg", 880, 300, "".join(b), "Ghulam Mustafa, data science graduate open to work in Karachi")


def terminal():
    lines = [("$ whoami", GREEN), ("Ghulam Mustafa | BSc Data Science (2022-2026)", TEXT),
             ("$ cat experience.log", GREEN), ("2026  Data Annotator      @ Uplift", TEXT),
             ("2025  Data Science & AI   @ Zidio Development (intern)", TEXT),
             ("2024  Data Analyst        @ YoungDev (intern)", TEXT),
             ("$ echo $NOW", GREEN), ("Building AI that speaks my language (Sindhi)", PINK)]
    b = [f'<circle cx="{24+i*20}" cy="24" r="6" fill="{c}"/>' for i, c in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"])]
    dur = 16
    for i, (s, c) in enumerate(lines):
        y, start = 68 + i * 30, (.5 + i * 1.3) / dur
        w = len(s) * 9
        b.append(f'<clipPath id="l{i}"><rect x="28" y="{y-18}" height="26" width="0"><animate attributeName="width" values="0;0;{w};{w};0" keyTimes="0;{start:.3f};{start+.05:.3f};.97;1" dur="{dur}s" repeatCount="indefinite"/></rect></clipPath>')
        attr = f'textLength="{w}" xml:space="preserve"'
        b.append(f'<g clip-path="url(#l{i})">{t(28, y, s, 15, c, attr, MONO)}</g>')
    b.append(f'<rect x="28" y="292" width="10" height="18" fill="{CYAN}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    save("terminal.svg", 880, 330, "".join(b), "Terminal: education and experience")


def skills():
    rows = [["Python", "Pandas", "NumPy", "Scikit-learn", "TensorFlow", "PyTorch", "NLTK", "Jupyter", "Flask", "FastAPI", "SQL", "Docker"],
            ["TypeScript", "React", "Next.js", "Express", "WebSockets", "Gemini API", "Data Annotation", "Transcription", "Data Analysis", "Windows Troubleshooting"]]
    b = [t(28, 34, "TECH STACK & SKILLS", 14, MUTED, 'letter-spacing="3"')]
    b.append('<clipPath id="v"><rect x="10" y="44" width="860" height="110"/></clipPath><g clip-path="url(#v)">')
    for r, row in enumerate(rows):
        x, chips = 0, []
        for i, s in enumerate(row):
            w = len(s) * 9 + 34
            col = [CYAN, VIOLET, PINK][i % 3]
            chips.append(f'<rect x="{x}" y="0" width="{w}" height="38" rx="19" fill="#0d1117" stroke="{col}"/>' + t(x + w / 2, 24, s, 14, TEXT, 'text-anchor="middle"'))
            x += w + 14
        strip, frm, to = "".join(chips), (0, -x) if r == 0 else (-x, 0), None
        a, z = frm
        b.append(f'<g transform="translate(0 {52+r*52})"><g><animateTransform attributeName="transform" type="translate" from="{a} 0" to="{z} 0" dur="{34+r*6}s" repeatCount="indefinite"/>{strip}<g transform="translate({x} 0)">{strip}</g></g></g>')
    b.append("</g>")
    save("skills.svg", 880, 165, "".join(b), "Skills: " + ", ".join(rows[0] + rows[1]))


PROJECTS = [
    ("data-analyst", "Autonomous AI Data Analyst", ["Data profiling, model training and", "optional LLM reasoning"], "Python • FastAPI • Streamlit"),
    ("sindhi-school", "Sindhi School of AI", ["AI tutor that teaches", "technology in Sindhi"], "React • TypeScript • Gemini"),
    ("virtual-friend", "Sindhi Virtual Friend", ["Real-time voice and video companion", "for natural Sindhi conversation"], "React • TypeScript • Gemini Live"),
    ("fake-news", "Fake News Detection", ["NLP system that classifies news", "and explains its prediction"], "Python • scikit-learn • Flask"),
    ("speech-emotion", "Speech Emotion Recognition", ["Detects 7 emotions from speech", "using the RAVDESS dataset"], "Python • PyTorch • CNN"),
    ("segmentation", "Customer Segmentation", ["Clusters Istanbul shoppers to", "find useful customer groups"], "Python • Clustering • EDA"),
    ("plagiarism", "Writing Assistant", ["Looks up sources and does", "academic paraphrasing"], "Node.js • Express • Gemini"),
    ("portfolio", "AI Portfolio", ["My selected work in AI, ML,", "data science and software"], "Next.js • Tailwind • Vercel"),
]


def projects():
    for i, (slug, name, desc, tech) in enumerate(PROJECTS):
        col = [CYAN, VIOLET, PINK][i % 3]
        per = 2 * (430 + 160)
        b = [f'<rect x="1" y="1" width="428" height="158" rx="16" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="90 {per-90}"><animate attributeName="stroke-dashoffset" from="{per}" to="0" dur="5s" repeatCount="indefinite"/></rect>',
             t(24, 42, name, 21, col, 'font-weight="700"'), t(24, 76, desc[0], 14), t(24, 98, desc[1], 14),
             t(24, 134, tech, 12, MUTED, font=MONO), t(396, 40, "↗", 22, col)]
        save(f"card-{slug}.svg", 430, 160, "".join(b), f"{name}: {' '.join(desc)}")


def fetch():
    q = '''query($u:String!){user(login:$u){followers{totalCount}
    repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{stargazerCount
    languages(first:10){edges{size node{name color}}}}}
    contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}'''
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q, "variables": {"u": USER}}).encode(),
                                 {"Authorization": "bearer " + os.environ["GH_TOKEN"]})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        raise RuntimeError(data["errors"])
    return data["data"]["user"]


def stats(u):
    b = [t(28, 36, "LIVE GITHUB ACTIVITY", 14, MUTED, 'letter-spacing="3"')]
    if u is None:
        b.append(t(440, 150, "Run the “Update profile” action once to load live stats", 18, CYAN, 'text-anchor="middle"'))
        return save("stats.svg", 880, 290, "".join(b), "GitHub stats not loaded yet")
    repos = u["repositories"]
    cal = u["contributionsCollection"]["contributionCalendar"]
    items = [(cal["totalContributions"], "contributions (1 year)"), (repos["totalCount"], "public repos"),
             (sum(n["stargazerCount"] for n in repos["nodes"]), "stars"), (u["followers"]["totalCount"], "followers")]
    for i, (v, label) in enumerate(items):
        x = 120 + i * 213
        b.append(t(x, 88, f"{v:,}", 34, "url(#g)", 'font-weight="800" text-anchor="middle"'))
        b.append(t(x, 110, label, 13, MUTED, 'text-anchor="middle"'))
    weeks = cal["weeks"][-53:]
    top = max([d["contributionCount"] for w in weeks for d in w["contributionDays"]] + [1])
    for i, w in enumerate(weeks):
        for j, d in enumerate(w["contributionDays"]):
            c = d["contributionCount"]
            fill = "#21262d" if not c else ["#155e75", "#0891b2", CYAN, PINK][min(3, int(c / top * 4))]
            b.append(f'<rect x="{42+i*15}" y="{128+j*13}" width="11" height="11" rx="2" fill="{fill}"><animate attributeName="opacity" values="1;.3;1" dur="4s" begin="{i*.07:.2f}s" repeatCount="indefinite"/></rect>')
    langs = {}
    for n in repos["nodes"]:
        for e in n["languages"]["edges"]:
            name = e["node"]["name"]
            if name != "Jupyter Notebook":  # notebook outputs inflate byte counts
                size, col = langs.get(name, (0, e["node"]["color"] or VIOLET))
                langs[name] = (size + e["size"], col)
    best = sorted(langs.items(), key=lambda kv: -kv[1][0])[:5]
    total = sum(v[0] for _, v in best) or 1
    x = 42
    for i, (name, (size, col)) in enumerate(best):
        w = size / total * 796
        b.append(f'<rect x="{x:.1f}" y="232" width="{w:.1f}" height="10" fill="{col}"/>')
        x += w
        b.append(f'<circle cx="{48+i*160}" cy="264" r="5" fill="{col}"/>' + t(60 + i * 160, 269, f"{name} {size/total*100:.0f}%", 13))
    b.append(t(852, 36, "updated " + datetime.date.today().isoformat(), 11, MUTED, 'text-anchor="end"'))
    save("stats.svg", 880, 290, "".join(b), "Live GitHub stats")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    hero(); terminal(); skills(); projects()
    stats(fetch() if os.environ.get("GH_TOKEN") else None)
    print("Built", len(os.listdir(OUT)), "SVG files")
