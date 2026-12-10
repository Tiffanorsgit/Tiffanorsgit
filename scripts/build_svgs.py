"""Generate theme-aware, transparent animated SVGs for the GitHub profile README."""
import sys, os

OUT = sys.argv[1]
THEMES = {
    "dark":  dict(fg="#e6edf3", mut="#7d8590", faint="#30363d", acc="#ffa51f", ok="#3fb950"),
    "light": dict(fg="#1f2328", mut="#656d76", faint="#d0d7de", acc="#e07b00", ok="#1a7f37"),
}
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Consolas,'Liberation Mono',Menlo,monospace"
BASE = f".sans{{font-family:{SANS}}}.mono{{font-family:{MONO}}}"


def header(c):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 270" width="1200" height="270" role="img" aria-label="Tiffano R S. Closes deals face to face. Builds the machines that find them.">
<style>{BASE}
.name{{fill:{c["fg"]};fill-opacity:0;stroke:{c["acc"]};stroke-width:1.4;stroke-dasharray:900;stroke-dashoffset:900;
  animation:draw 2.6s cubic-bezier(.6,0,.2,1) forwards,fill .9s ease 2.1s forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
@keyframes fill{{to{{fill-opacity:1;stroke-opacity:0}}}}
.up{{opacity:0;animation:up .8s cubic-bezier(.2,.7,.2,1) forwards}}
@keyframes up{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}
.t1{{animation-delay:.2s}}.t2{{animation-delay:2.5s}}.t3{{animation-delay:3.1s}}
.rule{{stroke-dasharray:1080;stroke-dashoffset:1080;animation:draw 1.6s cubic-bezier(.6,0,.2,1) 3.2s forwards}}
.caret{{animation:blink 1.1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.run{{animation:run 7s cubic-bezier(.5,0,.5,1) 4.8s infinite}}
@keyframes run{{0%{{transform:translateX(0)}}50%{{transform:translateX(1060px)}}100%{{transform:translateX(0)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.name{{fill-opacity:1;stroke-opacity:0}}.up{{opacity:1}}.rule{{stroke-dashoffset:0}}}}
</style>
<text class="mono up t1" x="60" y="52" font-size="14" letter-spacing="3" fill="{c["mut"]}">GTM ENGINEER  /  TAMIL NADU, INDIA  /  SELLING INTO IN ⇄ UAE</text>
<text class="sans name" x="56" y="150" font-size="96" font-weight="800" letter-spacing="-3">Tiffano R S</text>
<g class="up t2">
  <text class="sans" x="60" y="200" font-size="25" fill="{c["mut"]}">Closes deals face to face.
    <tspan fill="{c["fg"]}" font-weight="600">Builds the machines that find them.</tspan><tspan class="caret" fill="{c["acc"]}" font-weight="400"> ▍</tspan></text>
</g>
<line class="rule" x1="60" y1="240" x2="1140" y2="240" stroke="{c["faint"]}" stroke-width="1.5"/>
<g class="up t3"><circle class="run" cx="70" cy="240" r="4" fill="{c["acc"]}"/></g>
</svg>'''


def odometer_col(x, y, digit, delay, c, size=64):
    h = size * 1.15
    digits = "".join(f'<text x="0" y="{(i + 1) * h - size * .3:.1f}" text-anchor="middle">{i % 10}</text>' for i in range(20))
    target = 10 + digit  # roll past one full turn
    return (f'<svg x="{x - size * .34:.1f}" y="{y - h + size * .3:.1f}" width="{size * .68:.1f}" height="{h:.1f}" overflow="hidden">'
            f'<g transform="translate({size * .34:.1f} 0)"><g class="roll" style="--to:-{target * h:.1f}px;animation-delay:{delay}s">{digits}</g></g></svg>')


def stats(c):
    items = [  # value, suffix, label, source
        ("75", "%", "deals closed in person", "consultative selling · iFix"),
        ("10", "+", "eCommerce stores shipped", "Shopify &amp; Wix · freelance"),
        ("15", "+", "brands advised on growth", "cold email · Meta &amp; Google ads"),
        ("150", "+", "students onboarded", "induction committee · Sai University"),
    ]
    size, colw, out = 64, 270, []
    for i, (val, suf, lab, src) in enumerate(items):
        cx = 60 + i * colw
        dw = size * .6
        for j, d in enumerate(val):
            out.append(odometer_col(cx + dw / 2 + j * dw, 110, int(d), round(.15 * i + .12 * j, 2), c, size))
        sx = cx + len(val) * dw - 3
        out.append(f'<text class="sans suf" x="{sx:.1f}" y="110" font-size="{size * .6:.0f}" font-weight="700" fill="{c["acc"]}" style="animation-delay:{1.4 + .15 * i:.2f}s">{suf}</text>')
        out.append(f'<text class="sans" x="{cx}" y="148" font-size="17" font-weight="600" fill="{c["fg"]}">{lab}</text>')
        out.append(f'<text class="mono" x="{cx}" y="172" font-size="12.5" fill="{c["mut"]}">{src}</text>')
        if i:
            out.append(f'<line x1="{cx - 24}" y1="52" x2="{cx - 24}" y2="176" stroke="{c["faint"]}"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 200" width="1200" height="200" role="img" aria-label="75% of in-person deals closed, 10+ eCommerce stores shipped, 15+ brands advised, 150+ students onboarded.">
<style>{BASE}
.roll{{font:700 {size}px {SANS};font-variant-numeric:tabular-nums;fill:{c["fg"]};animation:roll 2s cubic-bezier(.16,.84,.24,1) forwards}}
@keyframes roll{{to{{transform:translateY(var(--to))}}}}
.suf{{opacity:0;animation:pop .5s ease forwards}}
@keyframes pop{{from{{opacity:0;transform:translateY(-8px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{.roll{{animation-duration:.01s}}.suf{{opacity:1;animation:none}}}}
</style>
{"".join(out)}
</svg>'''


def timeline(c):
    stops = [
        ("2023", "Elith Diet", "marketing strategist"),
        ("2024", "Better Eats", "lead generation"),
        ("2024", "Tricta Technologies", "software dev intern"),
        ("2024 →", "Freelance", "10+ Shopify &amp; Wix stores"),
        ("2025", "Mahindra Camper Van", "digital marketing · IITM"),
        ("2025", "iFix", "sales · Tamil Nadu &amp; UAE"),
        ("2026", "Banibros Technology", "GTM engineer intern"),
    ]
    x0, step, y, cyc = 120, 160, 150, 16
    last = len(stops) - 1
    css, out = [], []
    for i, (yr, org, role) in enumerate(stops):
        x = x0 + i * step
        t = 4 + 46 * (60 + step * i) / (60 + step * last)  # % of cycle when the line reaches this stop
        css.append(f".s{i}{{animation:s{i} {cyc}s infinite}}@keyframes s{i}{{0%,{t:.1f}%{{opacity:0;transform:translateY({'-' if i % 2 == 0 else ''}8px)}}{t + 3:.1f}%,88%{{opacity:1;transform:none}}96%,100%{{opacity:0}}}}")
        css.append(f".d{i}{{transform-box:fill-box;transform-origin:center;animation:d{i} {cyc}s infinite}}@keyframes d{i}{{0%,{t:.1f}%{{transform:scale(0)}}{t + 2:.1f}%{{transform:scale(1.4)}}{t + 4:.1f}%,88%{{transform:scale(1)}}96%,100%{{transform:scale(0)}}}}")
        top = i % 2 == 0
        ty = [y - 78, y - 56, y - 36] if top else [y + 42, y + 64, y + 84]
        col = c["acc"] if i == last else c["fg"]
        out.append(f'<circle class="d{i}" cx="{x}" cy="{y}" r="{7 if i == last else 5}" fill="{c["acc"] if i == last else c["fg"]}"/>')
        out.append(f'<line class="s{i}" x1="{x}" y1="{y - 12 if top else y + 12}" x2="{x}" y2="{ty[2] + 10 if top else ty[0] - 18}" stroke="{c["faint"]}"/>')
        out.append(f'<g class="s{i}" text-anchor="middle">'
                   f'<text class="mono" x="{x}" y="{ty[0]}" font-size="12" letter-spacing="1.5" fill="{c["acc"]}">{yr}</text>'
                   f'<text class="sans" x="{x}" y="{ty[1]}" font-size="15.5" font-weight="700" fill="{col}">{org}</text>'
                   f'<text class="sans" x="{x}" y="{ty[2]}" font-size="13" fill="{c["mut"]}">{role}</text></g>')
    out.append(f'<g class="s{last}"><circle class="halo" cx="{x0 + last * step}" cy="{y}" r="7" fill="none" stroke="{c["acc"]}" stroke-width="2"/></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 52 1200 196" width="1200" height="196" role="img" aria-label="Career path: Elith Diet 2023, Better Eats 2024, Tricta Technologies 2024, freelance web development from 2024, Mahindra Camper Van 2025, iFix 2025, Banibros Technology 2026 as GTM engineer intern.">
<style>{BASE}
.line{{stroke-dasharray:1080;stroke-dashoffset:1080;animation:line {cyc}s infinite}}
@keyframes line{{0%,4%{{stroke-dashoffset:1080;opacity:1}}50%,88%{{stroke-dashoffset:60;opacity:1}}96%,100%{{stroke-dashoffset:60;opacity:0}}}}
{"".join(css)}
.halo{{transform-box:fill-box;transform-origin:center;animation:halo 2s ease-out infinite}}
@keyframes halo{{from{{transform:scale(1);opacity:.7}}to{{transform:scale(2.6);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.line{{stroke-dashoffset:60}}}}
</style>
<line x1="{x0 - 60}" y1="{y}" x2="{x0 + last * step + 60}" y2="{y}" stroke="{c["faint"]}" stroke-dasharray="2 6"/>
<line class="line" x1="{x0 - 60}" y1="{y}" x2="{x0 + last * step + 60}" y2="{y}" stroke="{c["acc"]}" stroke-width="2"/>
{"".join(out)}
</svg>'''


def pipeline(c):
    stages = [("Source", "Apollo"), ("Enrich", "Clay · Zapier"), ("Sequence", "Instantly"), ("Track", "HubSpot"), ("Close", "discovery call")]
    logs = ["pulled from a 42-account ICP list", "verified email, size, tech stack", "personalised 3-step sequence live",
            "replied · deal created in HubSpot", "✓ meeting booked"]
    x0, step, y, cyc = 120, 240, 90, 10
    marks = [0, 17.5, 35, 52.5, 70]
    css, out = [], []
    for i, ((name, tool), p) in enumerate(zip(stages, marks)):
        x = x0 + i * step
        on = c["ok"] if i == 4 else c["acc"]
        css.append(f".n{i}{{animation:n{i} {cyc}s infinite}}@keyframes n{i}{{0%,{max(p - .5, 0)}%{{fill:{c['faint']}}}{p + 1.5}%,90%{{fill:{on}}}96%,100%{{fill:{c['faint']}}}}}")
        nxt = marks[i + 1] if i < 4 else 92
        css.append(f".l{i}{{opacity:0;animation:l{i} {cyc}s infinite}}@keyframes l{i}{{0%,{p}%{{opacity:0}}{p + 1.5}%,{nxt - 1.5}%{{opacity:1}}{nxt}%,100%{{opacity:0}}}}")
        out.append(f'<circle class="n{i}" cx="{x}" cy="{y}" r="7"/>')
        out.append(f'<text class="sans" x="{x}" y="{y + 40}" text-anchor="middle" font-size="17" font-weight="700" fill="{c["fg"]}">{name}</text>')
        out.append(f'<text class="mono" x="{x}" y="{y + 62}" text-anchor="middle" font-size="12.5" fill="{c["mut"]}">{tool}</text>')
        out.append(f'<text class="mono l{i}" x="1140" y="44" text-anchor="end" font-size="13" fill="{on}">{"" if i == 4 else "→ "}{logs[i]}</text>')
    span = 4 * step
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 190" width="1200" height="190" role="img" aria-label="How I run outbound: Source with Apollo, Enrich with Clay and Zapier, Sequence with Instantly, Track in HubSpot, Close on a discovery call.">
<style>{BASE}
.fill{{stroke-dasharray:{span};stroke-dashoffset:{span};animation:fill {cyc}s linear infinite}}
@keyframes fill{{0%{{stroke-dashoffset:{span};opacity:1}}70%,90%{{stroke-dashoffset:0;opacity:1}}96%,100%{{stroke-dashoffset:0;opacity:0}}}}
.dot{{animation:mv {cyc}s linear infinite}}
@keyframes mv{{0%{{transform:translateX(0);opacity:1}}70%,90%{{transform:translateX({span}px);opacity:1}}95%,100%{{transform:translateX({span}px);opacity:0}}}}
{"".join(css)}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.fill{{stroke-dashoffset:0}}.l4{{opacity:1}}}}
</style>
<text class="mono" x="60" y="44" font-size="13" letter-spacing="3" fill="{c["mut"]}">HOW I RUN OUTBOUND</text>
<line x1="{x0}" y1="{y}" x2="{x0 + span}" y2="{y}" stroke="{c["faint"]}" stroke-width="2"/>
<line class="fill" x1="{x0}" y1="{y}" x2="{x0 + span}" y2="{y}" stroke="{c["acc"]}" stroke-width="2"/>
{"".join(out)}
<g class="dot"><circle cx="{x0}" cy="{y}" r="11" fill="none" stroke="{c["acc"]}" stroke-width="2"/></g>
</svg>'''


os.makedirs(OUT, exist_ok=True)
for theme, c in THEMES.items():
    for name, fn in [("header", header), ("stats", stats), ("timeline", timeline), ("pipeline", pipeline)]:
        with open(os.path.join(OUT, f"{name}-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(fn(c))
print("ok")
