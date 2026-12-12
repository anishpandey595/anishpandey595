"""Generate self-hosted, pure-CSS animated dark-terminal SVGs for anishpandey595."""

from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET


BG = "#0D1117"
CARD = "#161B22"
BORDER = "#30363D"
EMERALD = "#10B981"
EMERALD_SOFT = "#34D399"
AMBER = "#F59E0B"
TEXT = "#E6EDF3"
MUTED = "#8B949E"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def write_svg(path: Path, svg: str) -> None:
    """Write UTF-8 No-BOM SVG and validate strict XML parsing with zero <script> tags."""
    assert "<script" not in svg.lower(), f"<script> tag forbidden in {path.name}"
    ET.fromstring(svg)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(svg.encode("utf-8"))


def build_hero_terminal() -> str:
    title = escape("anish@new-delhi: ~/systems --live")
    name = escape("Anish Kumar Pandey")
    subtitle = escape("Local-First AI Systems  ·  Deterministic Automation  ·  Full-Stack Engineering")
    meta = escape("B.Sc. (Hons) CS @ Univ. of Delhi  |  Python · Flutter · Kotlin · TypeScript · C#")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="230" viewBox="0 0 900 230" role="img" aria-label="Anish Kumar Pandey Live Systems Terminal">
  <defs>
    <linearGradient id="termGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG}" />
      <stop offset="65%" stop-color="{CARD}" />
      <stop offset="100%" stop-color="#111923" />
    </linearGradient>
    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0" />
      <stop offset="50%" stop-color="{EMERALD}" stop-opacity="0.06" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </linearGradient>
    <clipPath id="termClip">
      <rect x="1" y="1" width="898" height="228" rx="10" />
    </clipPath>
    <style>
      .pulse {{
        animation: pulseGlow 2.2s ease-in-out infinite;
        transform-origin: center;
      }}
      .cursor {{
        animation: blinkCursor 1.05s steps(2, start) infinite;
      }}
      .scanline {{
        animation: scanSweep 6s linear infinite;
      }}
      @keyframes pulseGlow {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
      @keyframes blinkCursor {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes scanSweep {{
        0% {{ transform: translateY(-48px); }}
        100% {{ transform: translateY(240px); }}
      }}
    </style>
  </defs>

  <rect x="1" y="1" width="898" height="228" rx="10" fill="url(#termGrad)" stroke="{BORDER}" stroke-width="1.5" />

  <g clip-path="url(#termClip)">
    <rect x="1" y="1" width="898" height="38" fill="{CARD}" />
    <line x1="1" y1="39" x2="899" y2="39" stroke="{BORDER}" stroke-width="1" />
    <rect class="scanline" x="1" y="0" width="898" height="36" fill="url(#scanGrad)" />
  </g>

  <circle cx="24" cy="20" r="6" fill="#FF5F56" />
  <circle cx="44" cy="20" r="6" fill="#FFBD2E" />
  <circle cx="64" cy="20" r="6" fill="#27C93F" />

  <text x="450" y="24" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12.5" font-weight="500">{title}</text>

  <g>
    <rect x="794" y="10" width="88" height="20" rx="10" fill="#0B2922" stroke="{EMERALD}" stroke-opacity="0.45" stroke-width="1" />
    <circle class="pulse" cx="810" cy="20" r="4" fill="{EMERALD}" />
    <text x="822" y="24" fill="{EMERALD_SOFT}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.8">ONLINE</text>
  </g>

  <text x="34" y="76" font-family="{FONT_MONO}" font-size="14" font-weight="600">
    <tspan fill="{EMERALD}">$</tspan>
    <tspan fill="{TEXT}"> whoami </tspan>
    <tspan fill="{AMBER}">--shipped</tspan>
  </text>
  <rect class="cursor" x="196" y="63" width="9" height="16" rx="1.5" fill="{EMERALD}" />

  <text x="34" y="124" fill="{TEXT}" font-family="{FONT_SANS}" font-size="38" font-weight="800" letter-spacing="-0.6">{name}</text>

  <text x="34" y="158" fill="{EMERALD_SOFT}" font-family="{FONT_MONO}" font-size="14.5" font-weight="600">{subtitle}</text>

  <text x="34" y="194" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12.5">{meta}</text>
</svg>
'''


def build_telemetry_bar() -> str:
    cards = [
        ("1,720+", "AUTOMATED TESTS", "Flutter · Kotlin · pytest", EMERALD),
        ("10", "SHIPPED SYSTEMS", "AI · Mobile · CLI · Media", EMERALD_SOFT),
        ("2", "CUSTOM-DOMAIN APPS", "askjimmy.me ecosystem", AMBER),
        ("0", "SECRET / PII LEAKS", "Stripped & audit-gated", EMERALD),
    ]
    card_w = 213
    gap = 16
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="96" viewBox="0 0 900 96" role="img" aria-label="Engineering Telemetry KPIs">',
        f'  <style>',
        f'    .dot {{ animation: telPulse 2.4s ease-in-out infinite; }}',
        f'    @keyframes telPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}',
        f'  </style>',
    ]
    for i, (val, label, sub, accent) in enumerate(cards):
        x = i * (card_w + gap)
        delay = f"{i * 0.35:.2f}s"
        parts.append(
            f'  <g transform="translate({x}, 2)">\n'
            f'    <rect x="0" y="0" width="{card_w}" height="92" rx="8" fill="{CARD}" stroke="{BORDER}" stroke-width="1.25" />\n'
            f'    <rect x="0" y="0" width="{card_w}" height="3" rx="1.5" fill="{accent}" fill-opacity="0.85" />\n'
            f'    <circle class="dot" style="animation-delay:{delay}" cx="18" cy="24" r="4" fill="{accent}" />\n'
            f'    <text x="30" y="28" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.8">{escape(label)}</text>\n'
            f'    <text x="16" y="60" fill="{TEXT}" font-family="{FONT_MONO}" font-size="25" font-weight="800">{escape(val)}</text>\n'
            f'    <text x="16" y="79" fill="{MUTED}" font-family="{FONT_SANS}" font-size="11.5">{escape(sub)}</text>\n'
            f'  </g>'
        )
    parts.append("</svg>\n")
    return "\n".join(parts)


def build_footer_statusbar() -> str:
    segments = escape("ANISH KUMAR PANDEY  |  NEW DELHI (IST)  |  OPEN TO AI & AUTOMATION ROLES  |  askjimmy.me")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="56" viewBox="0 0 900 56" role="img" aria-label="Terminal Status Bar">
  <style>
    .syncDot {{ animation: syncBlink 2s ease-in-out infinite; }}
    @keyframes syncBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
  </style>
  <rect x="1" y="6" width="898" height="44" rx="8" fill="{CARD}" stroke="{BORDER}" stroke-width="1.25" />
  <rect x="8" y="13" width="82" height="30" rx="6" fill="{EMERALD}" />
  <text x="49" y="33" text-anchor="middle" fill="{BG}" font-family="{FONT_MONO}" font-size="12" font-weight="800" letter-spacing="1">NORMAL</text>

  <text x="110" y="33" fill="{TEXT}" font-family="{FONT_MONO}" font-size="12" font-weight="600">{segments}</text>

  <g>
    <circle class="syncDot" cx="842" cy="28" r="4" fill="{AMBER}" />
    <text x="854" y="32" fill="{AMBER}" font-family="{FONT_MONO}" font-size="11" font-weight="700">UTF-8</text>
  </g>
</svg>
'''


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    assets = root / "assets"
    write_svg(assets / "hero-terminal.svg", build_hero_terminal())
    write_svg(assets / "telemetry-bar.svg", build_telemetry_bar())
    write_svg(assets / "footer-statusbar.svg", build_footer_statusbar())
    print("Generated and XML-validated 3 SVGs in", assets)


if __name__ == "__main__":
    main()
