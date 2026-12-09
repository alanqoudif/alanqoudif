"""README banners (1600x440, dark + light) for pinned projects, matching the profile style.

Usage: python3 scripts/generate-project-banners.py <out-dir>
Writes <out-dir>/<repo>/banner-dark.svg and banner-light.svg.
"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "project-banners")

SANS = "'SF Pro Display','Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
TEXT = "'SF Pro Text','Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'SF Mono','JetBrains Mono',Menlo,Consolas,monospace"
ARAB = "'SF Arabic','Geeza Pro','Noto Kufi Arabic','Segoe UI',Tahoma,sans-serif"

T = {
    "dark": dict(bg="#000000", ink="#F5F5F7", fade="#A1A1A6", sub="#8E8E93", faint="#48484A",
                 edge="#FFFFFF", edge_hi=".16", edge_lo=".05", acc="#8B93FF", glow=".24"),
    "light": dict(bg="#FFFFFF", ink="#1D1D1F", fade="#86868B", sub="#6E6E73", faint="#AEAEB2",
                  edge="#000000", edge_hi=".09", edge_lo=".04", acc="#5E6AD2", glow=".10"),
}

# repo: (title, arabic, kicker, tagline, stack)
PROJECTS = {
    "macdoctor": ("MacDoctor", "", "OPEN SOURCE · MACOS",
                  "Understand your disk — without breaking your dev environment.", "Swift · SwiftUI · CLI · TUI"),
    "SkillRewind": ("SkillRewind", "", "OPEN SPEC · AI AGENTS",
                    "Traceable, revocable, verifiable learning for AI agents.", "Python · FastAPI · Provenance"),
    "Adi": ("Adi", "", "AI SECURITY WORKBENCH",
            "Reasons about a target, runs real tools, validates findings with evidence.", "Python · TUI · Local LLMs · AppSec"),
    "Omani-Legal-AI-Assistant": ("Omani Legal AI", "المساعد القانوني العُماني", "LEGAL AI · ARABIC + ENGLISH",
                                 "Ask, summarize and compare Omani law — with PDF export.", "Python · RAG · Streamlit"),
    "ExamMode": ("ExamMode", "", "EDTECH · MULTILINGUAL",
                 "Practice before the exam. Know where you stand.", "React · TypeScript · Supabase · RTL"),
    "SmartMap": ("SmartMap", "عُنْوَنِي", "MAPS · MUSCAT, OMAN",
                 "An interactive house-addressing map for Muscat, on OpenStreetMap.", "React · TypeScript · Leaflet"),
}


def banner(t, title, ar, kicker, tagline, stack):
    W, H = 1600, 440
    ar_svg = (f'<text x="{W-96}" y="104" text-anchor="end" font-family="{ARAB}" font-size="26" fill="{t["faint"]}">{ar}</text>'
              if ar else "")
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title} — {tagline}">
  <title>{title}</title>
  <style>.dot{{animation:d 3.2s ease-in-out infinite}}@keyframes d{{50%{{opacity:.35}}}}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>
  <defs>
    <radialGradient id="halo" cx="{W*0.8}" cy="-40" r="620" gradientUnits="userSpaceOnUse">
      <stop stop-color="{t["acc"]}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{t["acc"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ink" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{t["ink"]}"/><stop offset="1" stop-color="{t["fade"]}"/></linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="{t["edge"]}" stop-opacity="{t["edge_hi"]}"/><stop offset="1" stop-color="{t["edge"]}" stop-opacity="{t["edge_lo"]}"/>
    </linearGradient>
    <clipPath id="c"><rect width="{W}" height="{H}" rx="28"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="{t["bg"]}"/>
    <rect width="{W}" height="{H}" fill="url(#halo)"/>
    <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="27.5" stroke="url(#edge)"/>
    <circle class="dot" cx="102" cy="96" r="6" fill="{t["acc"]}"/>
    <text x="120" y="103" font-family="{MONO}" font-size="19" letter-spacing="4" fill="{t["sub"]}">{kicker}</text>
    {ar_svg}
    <text x="90" y="250" font-family="{SANS}" font-size="124" font-weight="700" letter-spacing="-5" fill="url(#ink)">{title}<tspan class="dot" fill="{t["acc"]}">.</tspan></text>
    <text x="96" y="312" font-family="{TEXT}" font-size="32" font-weight="500" letter-spacing="-.4" fill="{t["sub"]}">{tagline}</text>
    <text x="96" y="384" font-family="{MONO}" font-size="17" letter-spacing="1.5" fill="{t["faint"]}">{stack.upper()}</text>
    <text x="{W-96}" y="384" text-anchor="end" font-family="{MONO}" font-size="17" letter-spacing="1" fill="{t["sub"]}">by Faisal Al Anqoudi</text>
  </g>
</svg>
'''


for repo, args in PROJECTS.items():
    d = OUT / repo
    d.mkdir(parents=True, exist_ok=True)
    for mode, t in T.items():
        (d / f"banner-{mode}.svg").write_text(banner(t, *args))
print("ok")
