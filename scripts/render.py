"""Draws the animated SVGs in assets/. Run: python scripts/render.py"""
from pathlib import Path
from xml.sax.saxutils import escape as e

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'SF Mono',Menlo,monospace"
BG, PANEL, LINE, TXT, MUTED = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e"
GREEN, BLUE, PURPLE, RED = "#7ee787", "#58a6ff", "#bc8cff", "#ff7b72"


def svg(w, h, title, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{e(title)}">'
            f'<title>{e(title)}</title><style>text{{font-family:{SANS}}}.m{{font-family:{MONO}}}{style}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>' + body + '</svg>')


def hero():
    roles = ["React · TypeScript · FastAPI", "Computer Vision · YOLOv8 · OpenCV", "Home-lab · Raspberry Pi · Docker"]
    role_txt = "".join(f'<text class="m role r{i}" x="48" y="214" font-size="17" fill="{GREEN}">&gt; {e(r)}</text>' for i, r in enumerate(roles))
    grid = "".join(f'<path d="M{x} 0V320" stroke="{LINE}" stroke-opacity=".35"/>' for x in range(0, 900, 40)) + \
           "".join(f'<path d="M0 {y}H900" stroke="{LINE}" stroke-opacity=".35"/>' for y in range(0, 360, 40))
    # fake point cloud for the detection panel
    import random; random.seed(4)
    dots = "".join(f'<circle cx="{random.randint(560,800)}" cy="{random.randint(60,280)}" r="{random.choice([1,1,1.5,2])}" fill="{random.choice([BLUE,PURPLE,MUTED])}" opacity="{random.choice([.3,.5,.8])}"/>' for _ in range(140))
    def box(x, y, w, h, color, label, delay):
        p = 2 * (w + h)
        return (f'<g class="box" style="animation-delay:{delay}s">'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{color}" fill-opacity=".07" stroke="{color}" stroke-width="2" stroke-dasharray="900" stroke-dashoffset="900" class="draw" style="animation-delay:{delay}s"/>'
                f'<rect x="{x}" y="{y-20}" width="{len(label)*7.6+12}" height="18" rx="3" fill="{color}" class="lab" style="animation-delay:{delay+.9}s"/>'
                f'<text class="m lab" x="{x+6}" y="{y-7}" font-size="12" fill="{BG}" font-weight="700" style="animation-delay:{delay+.9}s">{label}</text></g>')
    style = f"""
.grid{{animation:pan 18s linear infinite}}@keyframes pan{{to{{transform:translate(-40px,-40px)}}}}
.orb{{animation:float 9s ease-in-out infinite alternate}}@keyframes float{{to{{transform:translate(30px,20px)}}}}
.name{{clip-path:inset(0 100% 0 0);animation:type 1.6s steps(14) .3s forwards}}@keyframes type{{to{{clip-path:inset(0 0 0 0)}}}}
.fade{{opacity:0;animation:in .8s ease 1.9s forwards}}@keyframes in{{to{{opacity:1}}}}
.role{{opacity:0;animation:role 9s infinite}}.r1{{animation-delay:3s}}.r2{{animation-delay:6s}}
@keyframes role{{0%{{opacity:0;transform:translateY(8px)}}4%,30%{{opacity:1;transform:none}}34%,100%{{opacity:0;transform:translateY(-8px)}}}}
.caret{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
.draw{{animation:draw 6s ease infinite}}@keyframes draw{{0%{{stroke-dashoffset:var(--p)}}15%,85%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:0;opacity:0}}}}
.lab{{opacity:0;animation:lab 6s infinite}}@keyframes lab{{0%,14%{{opacity:0}}18%,85%{{opacity:1}}100%{{opacity:0}}}}
.scan{{animation:scan 3s ease-in-out infinite alternate}}@keyframes scan{{from{{transform:translateY(0)}}to{{transform:translateY(220px)}}}}
.pulse{{animation:pulse 2s ease-in-out infinite}}@keyframes pulse{{50%{{opacity:.25}}}}
"""
    # the dash animation needs each rect's own perimeter: use keyframes from the attribute instead
    style = style.replace("stroke-dashoffset:var(--p)", "stroke-dashoffset:900")
    body = f"""
<defs>
<radialGradient id="o1"><stop offset="0" stop-color="{BLUE}" stop-opacity=".35"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<radialGradient id="o2"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".3"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
<linearGradient id="nm" x1="0" x2="1"><stop offset="0" stop-color="{TXT}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>
<linearGradient id="sc" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset="1" stop-color="{GREEN}" stop-opacity=".5"/></linearGradient>
<clipPath id="c"><rect width="840" height="320" rx="14"/></clipPath>
<clipPath id="p"><rect x="540" y="44" width="270" height="250" rx="10"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="840" height="320" fill="{BG}"/>
<g class="grid">{grid}</g>
<circle class="orb" cx="140" cy="60" r="220" fill="url(#o1)"/>
<circle class="orb" cx="700" cy="300" r="200" fill="url(#o2)" style="animation-delay:-4s"/>
<text class="m" x="48" y="78" font-size="14" fill="{MUTED}">~/vanhkhuc <tspan fill="{GREEN}">$</tspan> whoami</text>
<text class="name" x="46" y="132" font-size="46" font-weight="800" fill="url(#nm)">Khúc Việt Anh</text>
<text class="fade" x="48" y="170" font-size="18" fill="{TXT}">Full-stack Developer <tspan fill="{MUTED}">·</tspan> AI Student @ FPT University</text>
{role_txt}
<rect class="caret" x="48" y="234" width="10" height="3" fill="{GREEN}"/>
<g class="fade"><circle class="pulse" cx="54" cy="268" r="5" fill="{GREEN}"/><text x="68" y="273" font-size="14" fill="{MUTED}">Open to React / Full-stack internship</text></g>
<rect x="540" y="44" width="270" height="250" rx="10" fill="{PANEL}" fill-opacity=".85" stroke="{LINE}"/>
<g clip-path="url(#p)">{dots}
{box(575, 95, 92, 80, GREEN, "helmet 0.97", 0.4)}
{box(690, 170, 96, 46, BLUE, "plate 0.91", 1.2)}
{box(600, 205, 70, 62, PURPLE, "rider 0.88", 2.0)}
<rect class="scan" x="540" y="44" width="270" height="30" fill="url(#sc)"/>
</g>
<text class="m" x="552" y="285" font-size="11" fill="{MUTED}">yolov8n · 31 fps</text><circle class="pulse" cx="800" cy="281" r="4" fill="{RED}"/>
</g>"""
    return svg(840, 320, "Khúc Việt Anh: Full-stack Developer, AI Student at FPT University", body, style)


def section(num, title, sub):
    style = """.bar{transform-origin:left;transform:scaleX(0);animation:grow 1.2s cubic-bezier(.2,.8,.2,1) .2s forwards}@keyframes grow{to{transform:scaleX(1)}}
.dot{animation:run 4s linear infinite}@keyframes run{from{transform:translateX(0)}to{transform:translateX(560px)}}"""
    body = f"""<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}"/><stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></linearGradient></defs>
<rect x=".5" y=".5" width="839" height="55" rx="10" fill="{BG}" stroke="{LINE}"/>
<text class="m" x="18" y="30" font-size="15" fill="{GREEN}">{num}</text>
<text x="52" y="31" font-size="24" font-weight="700" fill="{TXT}">{e(title)}</text>
<text class="m" x="{52 + len(title)*13.5 + 14}" y="30" font-size="13" fill="{MUTED}">// {e(sub)}</text>
<rect class="bar" x="18" y="44" width="804" height="2" rx="1" fill="url(#g)"/>
<circle class="dot" cx="22" cy="45" r="3" fill="{GREEN}"/>"""
    return svg(840, 56, title, body, style)


def card(name, title, lines, tags, lang, color, featured):
    style = """.sh{animation:sh 4s linear infinite}@keyframes sh{from{transform:translateX(-420px)}to{transform:translateX(420px)}}
.pulse{animation:p 2s infinite}@keyframes p{50%{opacity:.2}}"""
    x, pills = 22, ""
    for t in tags:
        w = len(t) * 7.2 + 18
        pills += f'<rect x="{x}" y="128" width="{w}" height="22" rx="11" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".5"/><text class="m" x="{x + 9}" y="143" font-size="12" fill="{color}">{e(t)}</text>'
        x += w + 8
    desc = "".join(f'<text x="22" y="{84 + i*20}" font-size="14" fill="{MUTED}">{e(l)}</text>' for i, l in enumerate(lines))
    badge = f'<circle class="pulse" cx="{396-62}" cy="30" r="4" fill="{GREEN}"/><text class="m" x="{396-52}" y="34" font-size="11" fill="{GREEN}">active</text>' if featured else ""
    body = f"""<defs><linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="{color}" stop-opacity="0"/><stop offset=".5" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>
<clipPath id="k"><rect x="1" y="1" width="408" height="168" rx="12"/></clipPath></defs>
<rect x="1" y="1" width="408" height="168" rx="12" fill="{PANEL}" stroke="{LINE}"/>
<g clip-path="url(#k)"><rect class="sh" x="0" y="1" width="420" height="2" fill="url(#s)"/></g>
<text class="m" x="22" y="34" font-size="12" fill="{MUTED}">BanhKhuc04/{e(name)}</text>{badge}
<text x="22" y="60" font-size="20" font-weight="700" fill="{TXT}">{e(title)}</text>
{desc}{pills}"""
    return svg(410, 170, f"{title}: {' '.join(lines)}", body, style)


def terminal():
    rows = [
        ("$", "whoami", None),
        ("", "khuc-viet-anh  ·  full-stack dev  ·  FPT University (AI)", MUTED),
        ("$", "cat focus.txt", None),
        ("", "shipping web apps with React + FastAPI", MUTED),
        ("", "computer vision: detection, tracking, 3D annotation QA", MUTED),
        ("", "a 24/7 home-lab assistant on two Raspberry Pis", MUTED),
        ("$", "sudo hire-me", None),
        ("", "[ok] open to React / Full-stack internship", GREEN),
        ("", "mail  vanhkhuc2k5@gmail.com", BLUE),
    ]
    out, t = "", 0.4
    css = ""
    for i, (p, txt, col) in enumerate(rows):
        y = 70 + i * 24
        if p:  # typed command
            n = len(txt)
            css += f".t{i}{{clip-path:inset(0 100% 0 0);animation:ty {n*0.05:.2f}s steps({n}) {t:.2f}s forwards}}"
            out += f'<text class="m" x="24" y="{y}" font-size="14" fill="{GREEN}" opacity="0" style="animation:o .01s {t:.2f}s forwards">$</text><text class="m t{i}" x="42" y="{y}" font-size="14" fill="{TXT}">{e(txt)}</text>'
            t += n * 0.05 + 0.35
        else:
            out += f'<text class="m" x="42" y="{y}" font-size="14" fill="{col}" opacity="0" style="animation:o .3s {t:.2f}s forwards">{e(txt)}</text>'
            t += 0.25
    y = 70 + len(rows) * 24
    out += f'<text class="m" x="24" y="{y}" font-size="14" fill="{GREEN}" opacity="0" style="animation:o .01s {t:.2f}s forwards">$</text><rect class="cur" x="42" y="{y-13}" width="9" height="16" fill="{TXT}" opacity="0" style="animation:o .01s {t:.2f}s forwards,b 1s steps(1) {t:.2f}s infinite"/>'
    style = css + "@keyframes ty{to{clip-path:inset(0 0 0 0)}}@keyframes o{to{opacity:1}}@keyframes b{50%{opacity:0}}"
    h = y + 30
    body = f"""<rect x="1" y="1" width="838" height="{h-2}" rx="12" fill="{BG}" stroke="{LINE}"/>
<path d="M1 13a12 12 0 0 1 12-12h814a12 12 0 0 1 12 12v23H1z" fill="{PANEL}"/>
<circle cx="24" cy="19" r="6" fill="#ff5f57"/><circle cx="44" cy="19" r="6" fill="#febc2e"/><circle cx="64" cy="19" r="6" fill="#28c840"/>
<text class="m" x="420" y="23" font-size="12" fill="{MUTED}" text-anchor="middle">vanhkhuc@home-lab: ~</text>{out}"""
    return svg(840, h, "Terminal: whoami, focus and sudo hire-me", body, style)


CARDS = [
    ("school-gate-monitor", "School Gate Monitor", ["Nhận diện mũ bảo hiểm + biển số xe máy", "realtime tại cổng trường."], ["YOLOv8", "FastAPI", "React", "Tailwind"], "Python", GREEN, True),
    ("P-029-v2", "PointSnap 3D v2", ["QA tool cho annotation 3D bounding box", "trên point cloud, đối chiếu ảnh camera."], ["Python", "FastAPI", "PyTorch", "Docker"], "Python", BLUE, True),
    ("vega", "VEGAS", ["Trợ lý cá nhân 24/7 trên 2 Raspberry Pi:", "giọng nói, MQTT, camera, dashboard FUI."], ["TypeScript", "Three.js", "MQTT", "Docker"], "TypeScript", PURPLE, True),
    ("vk-dub-studio", "KAPPAK Media Studio", ["Auto-dubbing, tải video, quản lý media.", "Desktop app PySide6 + React UI."], ["faster-whisper", "FastAPI", "React"], "Python", RED, False),
]
SECTIONS = [("01", "About", "who I am"), ("02", "Tech Stack", "what I ship with"), ("03", "Projects", "things I built"),
            ("04", "Activity", "commits & streak"), ("05", "Contact", "say hello")]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    files = {"hero.svg": hero(), "terminal.svg": terminal()}
    files |= {f"sec-{n}.svg": section(n, t, s) for n, t, s in SECTIONS}
    files |= {f"card-{c[0]}.svg": card(*c) for c in CARDS}
    for name, s in files.items():
        (OUT / name).write_text(s, encoding="utf-8")
    # self-check: every file is well-formed XML
    import xml.dom.minidom
    for name in files: xml.dom.minidom.parse(str(OUT / name))
    print("ok", len(files), "files")
