"""Social preview cards (1280x640) for pinned repositories, in the profile's premium style.

Usage: python3 scripts/generate-social-previews.py social-previews
Then render each SVG to PNG (see SETUP.md) and upload it under the repo's
Settings → General → Social preview.
"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "social-previews")
OUT.mkdir(parents=True, exist_ok=True)

SANS = "'SF Pro Display','Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
TEXT = "'SF Pro Text','Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'SF Mono','JetBrains Mono',Menlo,Consolas,monospace"
ARAB = "'SF Arabic','Geeza Pro','Noto Kufi Arabic','Segoe UI',Tahoma,sans-serif"

ACC, INK, SUB, FAINT = "#8B93FF", "#F5F5F7", "#8E8E93", "#48484A"

# slug: (display name, arabic tag or "", kicker, tagline lines, stack)
REPOS = {
    "macdoctor": ("MacDoctor", "", "OPEN SOURCE · MACOS",
                  ["Understand what uses your disk —", "without breaking your dev environment."],
                  "Swift · SwiftUI · CLI · TUI"),
    "SkillRewind": ("SkillRewind", "", "OPEN SPEC · AI AGENTS",
                    ["Traceable, revocable and verifiable", "persistent learning for AI agents."],
                    "Python · Provenance · Agent memory"),
    "Adi": ("Adi", "", "AI SECURITY WORKBENCH",
            ["Reasons about a target, runs real tools,", "and validates findings with evidence."],
            "Python · TUI · Local LLMs · AppSec"),
    "Omani-Legal-AI-Assistant": ("Omani Legal AI", "المساعد القانوني العُماني", "LEGAL AI · ARABIC + ENGLISH",
                                 ["Ask, summarize and compare Omani law", "in Arabic or English — with PDF export."],
                                 "Python · RAG · Streamlit"),
    "ExamMode": ("ExamMode", "", "EDTECH · MULTILINGUAL",
                 ["Practice exams that show you what", "to fix before the real one."],
                 "TypeScript · React · Supabase · RTL"),
    "SmartMap": ("SmartMap", "عُنْوَنِي", "MAPS · MUSCAT, OMAN",
                 ["An interactive house-addressing map", "for Muscat, built on OpenStreetMap."],
                 "React · TypeScript · Leaflet"),
}


def card(slug, name, ar, kicker, lines, stack):
    W, H = 1280, 640
    tl = "".join(f'<tspan x="96" dy="{0 if i == 0 else 48}">{l}</tspan>' for i, l in enumerate(lines))
    size = 120 if len(name) <= 10 else 96
    ar_svg = (f'<text x="{W-96}" y="118" text-anchor="end" font-family="{ARAB}" font-size="26" fill="{FAINT}">{ar}</text>'
              if ar else "")
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="halo" cx="{W*0.78}" cy="-60" r="640" gradientUnits="userSpaceOnUse">
      <stop stop-color="{ACC}" stop-opacity=".26"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ink" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="{INK}"/><stop offset="1" stop-color="#A1A1A6"/>
    </linearGradient>
    <linearGradient id="hair" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#FFFFFF" stop-opacity=".16"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="#000000"/>
  <rect width="{W}" height="{H}" fill="url(#halo)"/>
  <circle cx="102" cy="110" r="6" fill="{ACC}"/>
  <text x="120" y="117" font-family="{MONO}" font-size="20" letter-spacing="4" fill="{SUB}">{kicker}</text>
  {ar_svg}
  <text x="90" y="{300 if size == 120 else 290}" font-family="{SANS}" font-size="{size}" font-weight="700" letter-spacing="-5" fill="url(#ink)">{name}<tspan fill="{ACC}">.</tspan></text>
  <text y="{382}" font-family="{TEXT}" font-size="36" font-weight="500" letter-spacing="-.4" fill="{SUB}">{tl}</text>
  <rect x="96" y="530" width="1088" height="1" fill="url(#hair)"/>
  <text x="96" y="578" font-family="{MONO}" font-size="20" letter-spacing="1.5" fill="{FAINT}">{stack.upper()}</text>
  <text x="{W-96}" y="578" text-anchor="end" font-family="{MONO}" font-size="20" letter-spacing="1" fill="{SUB}">github.com/alanqoudif</text>
</svg>
'''


for slug, args in REPOS.items():
    (OUT / f"{slug}.svg").write_text(card(slug, *args))
print("ok")
