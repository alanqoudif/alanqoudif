"""Premium (Apple / Linear-style minimal) profile SVGs, dark + light."""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

SANS = "'SF Pro Display','Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
TEXT = "'SF Pro Text','Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'SF Mono','JetBrains Mono',Menlo,Consolas,monospace"
ARAB = "'SF Arabic','Geeza Pro','Noto Kufi Arabic','Segoe UI',Tahoma,sans-serif"

T = {
    "dark": dict(bg="#000000", card="#0B0B0D", card2="#111114", ink="#F5F5F7", ink2="#C7C7CC",
                 sub="#8E8E93", faint="#48484A", edge="#FFFFFF", edge_hi=".16", edge_lo=".05",
                 acc="#8B93FF", acc2="#C2C6FF", glow=".22", fadeto="#A1A1A6"),
    "light": dict(bg="#FFFFFF", card="#F5F5F7", card2="#FBFBFD", ink="#1D1D1F", ink2="#3A3A3C",
                  sub="#6E6E73", faint="#AEAEB2", edge="#000000", edge_hi=".08", edge_lo=".04",
                  acc="#5E6AD2", acc2="#8A93E8", glow=".10", fadeto="#86868B"),
}

REDUCE = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def defs(t, w, h):
    return f'''<linearGradient id="edge" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="{t["edge"]}" stop-opacity="{t["edge_hi"]}"/><stop offset="1" stop-color="{t["edge"]}" stop-opacity="{t["edge_lo"]}"/>
    </linearGradient>
    <linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="{t["card2"]}"/><stop offset="1" stop-color="{t["card"]}"/>
    </linearGradient>
    <linearGradient id="ink" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="{t["ink"]}"/><stop offset="1" stop-color="{t["fadeto"]}"/>
    </linearGradient>'''


def hero(t):
    W, H = 1600, 640
    cx = W / 2
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Faisal Al Anqoudi — Co-Founder &amp; Builder, Nuqta Technologies">
  <title>Faisal Al Anqoudi — فيصل العنقودي</title>
  <style>
    .dot{{animation:dot 3.2s ease-in-out infinite}}
    @keyframes dot{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
    .glow{{animation:glow 9s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
    @keyframes glow{{0%,100%{{opacity:.75;transform:scale(1)}}50%{{opacity:1;transform:scale(1.08)}}}}
    {REDUCE}
  </style>
  <defs>
    {defs(t, W, H)}
    <radialGradient id="halo" cx="{cx}" cy="-40" r="620" gradientUnits="userSpaceOnUse">
      <stop stop-color="{t["acc"]}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{t["acc"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="{t["acc2"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["acc2"]}"/><stop offset="1" stop-color="{t["acc2"]}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hair" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="{t["edge"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["edge"]}" stop-opacity="{t["edge_hi"]}"/><stop offset="1" stop-color="{t["edge"]}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="c"><rect width="{W}" height="{H}" rx="32"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" rx="32" fill="{t["bg"]}"/>
    <ellipse class="glow" cx="{cx}" cy="0" rx="620" ry="380" fill="url(#halo)"/>
    <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="31.5" stroke="url(#edge)"/>
    <!-- light beam travelling the top edge -->
    <rect y="0" width="360" height="1.5" fill="url(#beam)">
      <animate attributeName="x" values="-360;{W};{W}" keyTimes="0;.55;1" dur="9s" repeatCount="indefinite"/>
    </rect>

    <!-- pill -->
    <g>
      <rect x="{cx-240}" y="140" width="480" height="44" rx="22" fill="{t["card"]}" stroke="url(#edge)"/>
      <circle class="dot" cx="{cx-212}" cy="162" r="4.5" fill="{t["acc"]}"/>
      <text x="{cx+6}" y="168" text-anchor="middle" font-family="{TEXT}" font-size="17" font-weight="500" fill="{t["ink2"]}">Co-Founder &amp; Builder, Nuqta Technologies</text>
    </g>

    <text x="{cx}" y="318" text-anchor="middle" font-family="{SANS}" font-size="124" font-weight="700" letter-spacing="-5" fill="url(#ink)">Faisal Al Anqoudi<tspan class="dot" fill="{t["acc"]}">.</tspan></text>
    <text x="{cx}" y="392" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="500" letter-spacing="-.6" fill="{t["sub"]}">Building AI that finishes the work.</text>
    <text x="{cx}" y="452" text-anchor="middle" font-family="{ARAB}" font-size="24" font-weight="500" fill="{t["faint"]}">فيصل العنقودي · مسقط، عُمان</text>

    <rect x="{cx-500}" y="530" width="1000" height="1" fill="url(#hair)"/>
    <text x="{cx}" y="584" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="3.5" fill="{t["faint"]}">ARABIC-FIRST AGENTIC AI   ·   ENTERPRISE AUTOMATION   ·   OPEN-MODEL INFRASTRUCTURE</text>
  </g>
</svg>
'''


# (col, row, span, label, title, arabic, lines)
BENTO = [
    (0, 0, 2, "FLAGSHIP", "Mibyan", "مبيان",
     ["An Arabic-first multi-agent platform that moves from",
      "conversation to execution — research, files, decks,",
      "websites and connected workflows, end to end."]),
    (2, 0, 1, "PROPOSALS", "Mibyan Tender", "المناقصات",
     ["Finds the right tenders, learns your",
      "company, and writes submission-ready",
      "proposals."]),
    (0, 1, 2, "ORGANIZATIONS", "Mibyan for Organizations", "المؤسسات",
     ["An agentic operating layer: persistent AI agents that work",
      "with roles, memory, tools, permissions, budgets and",
      "human approvals — an adaptive AI team for every company."]),
    (2, 1, 1, "INFRASTRUCTURE", "Open-model serving", "البنية التحتية",
     ["Arabic AI inference on open models:",
      "GPUs, long context, FP8 / NVFP4 and",
      "OpenAI-compatible APIs."]),
]


def bento(t):
    W, GAP, RH, TOP = 1600, 20, 330, 92
    col = (W - 2 * GAP) / 3
    H = TOP + 2 * RH + GAP
    cards = []
    for c, r, span, label, title, ar, lines in BENTO:
        x = c * (col + GAP)
        y = TOP + r * (RH + GAP)
        w = span * col + (span - 1) * GAP
        tl = "".join(f'<tspan x="{x+48:.0f}" dy="{0 if i == 0 else 36}">{l}</tspan>' for i, l in enumerate(lines))
        cards.append(f'''
  <g>
    <rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{RH}" rx="28" fill="url(#fill)"/>
    <rect x="{x+.5:.1f}" y="{y+.5}" width="{w-1:.0f}" height="{RH-1}" rx="27.5" stroke="url(#edge)"/>
    <text x="{x+48:.0f}" y="{y+68}" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t["acc"]}">{label}</text>
    <text x="{x+w-48:.0f}" y="{y+70}" text-anchor="end" font-family="{ARAB}" font-size="20" fill="{t["faint"]}">{ar}</text>
    <text x="{x+48:.0f}" y="{y+150}" font-family="{SANS}" font-size="{50 if span == 2 else 40}" font-weight="700" letter-spacing="-1.6" fill="{t["ink"]}">{title}</text>
    <text y="{y+212}" font-family="{TEXT}" font-size="24" fill="{t["sub"]}">{tl}</text>
  </g>''')
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Now building: Mibyan, Mibyan Tender, Mibyan for Organizations, open-model serving">
  <title>Now building — Nuqta Technologies</title>
  <defs>{defs(t, W, H)}</defs>
  <text x="0" y="40" font-family="{SANS}" font-size="38" font-weight="700" letter-spacing="-1.2" fill="{t["ink"]}">Now building. <tspan font-weight="500" fill="{t["faint"]}">The Mibyan platform, by Nuqta.</tspan></text>
  {''.join(cards)}
</svg>
'''


REPOS = {
    "macdoctor": ("MacDoctor", ["Local-first macOS storage intelligence and safe",
                                "cleanup that never breaks your dev environment."], "Swift · SwiftUI · CLI"),
    "skillrewind": ("SkillRewind", ["A spec and infrastructure for traceable, revocable",
                                    "and verifiable persistent learning in AI agents."], "Python · Agents · Memory"),
    "legal-ai": ("Omani Legal AI", ["Bilingual retrieval, summaries and comparison",
                                    "across Omani legal documents, with PDF output."], "Python · RAG · Arabic NLP"),
    "exammode": ("ExamMode", ["Multilingual practice exams — test yourself, review",
                              "mistakes and track progress before the real one."], "TypeScript · React · Supabase"),
    "adi": ("Adi", ["AI security workbench for the terminal — reasons",
                    "about a target and validates findings with evidence."], "Python · TUI · Local LLMs"),
    "smartmap": ("SmartMap", ["Interactive house-addressing map for Muscat,",
                              "Oman — built on OpenStreetMap and Leaflet."], "React · TypeScript · Leaflet"),
}


def repo(t, name, lines, stack):
    W, H = 780, 250
    tl = "".join(f'<tspan x="40" dy="{0 if i == 0 else 34}">{l}</tspan>' for i, l in enumerate(lines))
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{name}">
  <title>{name}</title>
  <defs>{defs(t, W, H)}</defs>
  <rect x="4" y="4" width="{W-8}" height="{H-8}" rx="24" fill="url(#fill)"/>
  <rect x="4.5" y="4.5" width="{W-9}" height="{H-9}" rx="23.5" stroke="url(#edge)"/>
  <text x="40" y="76" font-family="{SANS}" font-size="36" font-weight="700" letter-spacing="-1.2" fill="{t["ink"]}">{name}</text>
  <text x="{W-40}" y="74" text-anchor="end" font-family="{TEXT}" font-size="26" fill="{t["acc"]}">↗</text>
  <text y="128" font-family="{TEXT}" font-size="23" fill="{t["sub"]}">{tl}</text>
  <text x="40" y="214" font-family="{MONO}" font-size="16" letter-spacing="1.5" fill="{t["faint"]}">{stack.upper()}</text>
</svg>
'''


STACK = [
    ("AI systems", "Multi-agent orchestration · RAG · tool use · memory · evals · sandboxes"),
    ("Model serving", "Open models · vLLM · FP8 / NVFP4 · cloud GPUs · OpenAI-compatible APIs"),
    ("Product", "TypeScript · React · Next.js · Expo · Swift · Tailwind"),
    ("Platform", "Node.js · Python · Supabase · PostgreSQL · Docker · Linux · CI/CD"),
    ("Security", "Auth · isolation · threat modeling · privacy · production controls"),
]


def stack(t):
    W, TOP, RH = 1600, 92, 72
    H = TOP + len(STACK) * RH + 150
    rows = []
    for i, (k, v) in enumerate(STACK):
        y = TOP + i * RH
        rows.append(f'''<rect x="0" y="{y}" width="{W}" height="1" fill="{t["edge"]}" fill-opacity="{t["edge_hi"]}"/>
  <text x="0" y="{y+41}" font-family="{TEXT}" font-size="24" font-weight="600" fill="{t["ink"]}">{k}</text>
  <text x="300" y="{y+42}" font-family="{TEXT}" font-size="24" fill="{t["sub"]}">{v}</text>''')
    yb = TOP + len(STACK) * RH
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Toolkit and principles">
  <title>Toolkit</title>
  <text x="0" y="40" font-family="{SANS}" font-size="38" font-weight="700" letter-spacing="-1.2" fill="{t["ink"]}">Toolkit. <tspan font-weight="500" fill="{t["faint"]}">From model to product to production.</tspan></text>
  {''.join(rows)}
  <rect x="0" y="{yb}" width="{W}" height="1" fill="{t["edge"]}" fill-opacity="{t["edge_hi"]}"/>
  <text x="{W/2}" y="{yb+100}" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="600" letter-spacing="-.6" fill="{t["ink"]}">Build what should exist. <tspan fill="{t["sub"]}">Ship what can be used.</tspan> <tspan fill="{t["faint"]}">Improve what reality exposes.</tspan></text>
</svg>
'''


def stats(t, d):
    W, TOP, CH, PAD = 1600, 92, 480, 48
    H = TOP + CH + 8
    tiles = [
        ("CONTRIBUTIONS", f'{d["contributions"]:,}', "in the last 12 months"),
        ("ACTIVE DAYS", f'{d["active_days"]}', "of the last 365 shipped something"),
        ("MERGED PRS", f'{d["merged_prs"]:,}', "pull requests, all time"),
        ("PUBLIC REPOS", f'{d["public_repos"]}', f'open source since {d["since"]}'),
    ]
    colw = (W - 2 * PAD) / 4
    out = []
    for i, (label, value, cap) in enumerate(tiles):
        x = PAD + i * colw
        if i:
            out.append(f'<rect x="{x - 24:.0f}" y="{TOP+44}" width="1" height="150" fill="{t["edge"]}" fill-opacity="{t["edge_hi"]}"/>')
        out.append(f'''<text x="{x:.0f}" y="{TOP+76}" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t["acc"]}">{label}</text>
  <text x="{x:.0f}" y="{TOP+150}" font-family="{SANS}" font-size="64" font-weight="700" letter-spacing="-2.4" fill="url(#ink)">{value}</text>
  <text x="{x:.0f}" y="{TOP+190}" font-family="{TEXT}" font-size="20" fill="{t["sub"]}">{cap}</text>''')
    # weekly activity bars
    weeks = d["weekly"]
    top_, base, cw = max(weeks) or 1, TOP + 360, W - 2 * PAD
    bw = cw / len(weeks)
    out.append(f'<text x="{PAD}" y="{TOP+238}" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{t["faint"]}">WEEKLY ACTIVITY · 12 MONTHS</text>')
    for i, v in enumerate(weeks):
        h = max(3, 96 * v / top_)
        op = 0.25 + 0.75 * (v / top_)
        out.append(f'<rect class="bar" style="animation-delay:{i*14}ms" x="{PAD + i*bw + 2:.1f}" y="{base - h:.1f}" width="{bw - 4:.1f}" height="{h:.1f}" rx="2.5" fill="{t["acc"]}" fill-opacity="{op:.2f}"/>')
    out.append(f'<rect x="{PAD}" y="{base + 6}" width="{cw:.0f}" height="1" fill="{t["edge"]}" fill-opacity="{t["edge_hi"]}"/>')
    # achievements
    ay, x = TOP + 420, PAD
    out.append(f'<text x="{x}" y="{ay+6}" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{t["faint"]}">ACHIEVEMENTS</text>')
    x += 168
    for a in d["achievements"]:
        label = a["name"] + (f" ×{a['tier']}" if a["tier"] > 1 else "")
        w = 34 + len(label) * 9.4
        out.append(f'''<rect x="{x:.0f}" y="{ay-20}" width="{w:.0f}" height="36" rx="18" fill="{t["edge"]}" fill-opacity="{t["edge_lo"]}" stroke="{t["edge"]}" stroke-opacity="{t["edge_hi"]}"/>
  <text x="{x + w/2:.0f}" y="{ay+5}" text-anchor="middle" font-family="{TEXT}" font-size="17" font-weight="500" fill="{t["ink2"]}">{label}</text>''')
        x += w + 12
    upd = __import__("datetime").date.fromisoformat(d["updated"]).strftime("%-d %b %Y").upper()
    out.append(f'<text x="{W-PAD}" y="{ay+6}" text-anchor="end" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{t["faint"]}">UPDATED {upd}</text>')
    aria = (f'GitHub stats: {d["contributions"]:,} contributions in the last 12 months, {d["active_days"]} active days, '
            f'{d["merged_prs"]:,} merged pull requests, {d["public_repos"]} public repositories')
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}">
  <title>By the numbers</title>
  <defs>{defs(t, W, H)}</defs>
  <style>.bar{{transform-box:fill-box;transform-origin:bottom;animation:grow .9s cubic-bezier(.2,.8,.2,1) both}}@keyframes grow{{from{{transform:scaleY(0)}}}}{REDUCE}</style>
  <text x="0" y="40" font-family="{SANS}" font-size="38" font-weight="700" letter-spacing="-1.2" fill="{t["ink"]}">By the numbers. <tspan font-weight="500" fill="{t["faint"]}">Activity on GitHub.</tspan></text>
  <rect x="0" y="{TOP}" width="{W}" height="{CH}" rx="28" fill="url(#fill)"/>
  <rect x=".5" y="{TOP+.5}" width="{W-1}" height="{CH-1}" rx="27.5" stroke="url(#edge)"/>
  {"\n  ".join(out)}
</svg>
'''


for mode, t in T.items():
    (OUT / f"hero-{mode}.svg").write_text(hero(t))
    (OUT / f"building-{mode}.svg").write_text(bento(t))
    (OUT / f"toolkit-{mode}.svg").write_text(stack(t))
    for slug, (name, lines, st) in REPOS.items():
        (OUT / f"repo-{slug}-{mode}.svg").write_text(repo(t, name, lines, st))
    if (OUT / "stats.json").exists():
        (OUT / f"stats-{mode}.svg").write_text(stats(t, json.loads((OUT / "stats.json").read_text())))
print("ok")
