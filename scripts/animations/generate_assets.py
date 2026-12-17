#!/usr/bin/env python3
"""Generate GitHub-compatible animated SVG artwork and visuals for RayeesYousufGenAI."""

from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
ARTWORK_DIR = ROOT / "assets" / "artwork"
ANIM_DIR = ROOT / "assets" / "animations"

REDUCED_MOTION_STYLE = """
  <style>
    @media (prefers-reduced-motion: reduce) {
      * { animation: none !important; }
    }
    .pulse { animation: pulseAnim 2.6s ease-in-out infinite; }
    .float { animation: floatAnim 4s ease-in-out infinite; }
    .spin-slow { animation: spinSlow 24s linear infinite; transform-origin: center; }
    .spin-rev { animation: spinRev 18s linear infinite; transform-origin: center; }
    .dash-flow { stroke-dasharray: 8 6; animation: dashFlow 2.2s linear infinite; }
    .blink { animation: blinkAnim 1.1s steps(2, start) infinite; }
    @keyframes pulseAnim { 0%, 100% { opacity: 0.45; } 50% { opacity: 1; } }
    @keyframes floatAnim { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-4px); } }
    @keyframes spinSlow { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
    @keyframes spinRev { from { transform: rotate(360deg); } to { transform: rotate(0deg); } }
    @keyframes dashFlow { to { stroke-dashoffset: -28; } }
    @keyframes blinkAnim { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
  </style>
"""


def write_svg(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.fromstring(content)  # Validate well-formed XML
    path.write_text(content.strip() + "\n", encoding="utf-8")


def gen_hero_banner() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 280" width="100%" role="img" aria-label="Rayees Yousuf AI Engineering Header">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#091E3A"/>
      <stop offset="45%" stop-color="#0D1117"/>
      <stop offset="100%" stop-color="#1E1B4B"/>
    </linearGradient>
    <linearGradient id="neonLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  {REDUCED_MOTION_STYLE}
  <rect width="1200" height="280" rx="14" fill="url(#bgGrad)"/>
  <!-- Holographic circuitry grid -->
  <g stroke="#38BDF8" stroke-opacity="0.12" stroke-width="1">
    <path d="M0 60 H1200 M0 140 H1200 M0 220 H1200"/>
    <path d="M180 0 V280 M420 0 V280 M780 0 V280 M1020 0 V280"/>
  </g>
  <!-- Left & right neural circuits -->
  <g fill="none" stroke="#38BDF8" stroke-opacity="0.45" stroke-width="1.6">
    <path class="dash-flow" d="M40 80 L130 80 L170 120 L250 120"/>
    <path class="dash-flow" d="M50 200 L140 200 L190 155 L250 155"/>
    <path class="dash-flow" d="M1160 80 L1070 80 L1030 120 L950 120"/>
    <path class="dash-flow" d="M1150 200 L1060 200 L1010 155 L950 155"/>
  </g>
  <g fill="#38BDF8" filter="url(#glow)">
    <circle class="pulse" cx="40" cy="80" r="4"/>
    <circle class="pulse" cx="250" cy="120" r="4"/>
    <circle class="pulse" cx="50" cy="200" r="4"/>
    <circle class="pulse" cx="250" cy="155" r="4"/>
    <circle class="pulse" cx="1160" cy="80" r="4" fill="#8B5CF6"/>
    <circle class="pulse" cx="950" cy="120" r="4" fill="#8B5CF6"/>
    <circle class="pulse" cx="1150" cy="200" r="4" fill="#8B5CF6"/>
    <circle class="pulse" cx="950" cy="155" r="4" fill="#8B5CF6"/>
  </g>
  <!-- Animated particles -->
  <circle cx="310" cy="52" r="2.5" fill="#38BDF8" opacity="0.7">
    <animate attributeName="cy" values="52;38;52" dur="3.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="890" cy="225" r="2.5" fill="#8B5CF6" opacity="0.7">
    <animate attributeName="cy" values="225;210;225" dur="4s" repeatCount="indefinite"/>
  </circle>
  <!-- Center glowing typography -->
  <text x="600" y="122" text-anchor="middle" fill="#FFFFFF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="56" font-weight="800" letter-spacing="6" filter="url(#glow)">RAYEES YOUSUF</text>
  <rect x="260" y="142" width="680" height="2" fill="url(#neonLine)"/>
  <text x="600" y="176" text-anchor="middle" fill="#38BDF8" font-family="Fira Code, monospace" font-size="16" font-weight="600">Generative AI &amp; LLM Evaluation | Agentic AI | Software Engineering</text>
  <text x="600" y="204" text-anchor="middle" fill="#C4B5FD" font-family="Fira Code, monospace" font-size="15">Shopify OS 2.0 Architecture | Business Operations | 5+ Years Experience</text>
  <rect x="1" y="1" width="1198" height="278" rx="13" fill="none" stroke="#38BDF8" stroke-opacity="0.28" stroke-width="1.5"/>
</svg>"""


def gen_footer_wave() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 110" width="100%" role="img" aria-label="Footer Neon Wave">
  <defs>
    <linearGradient id="footGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#091E3A"/>
      <stop offset="50%" stop-color="#1E1B4B"/>
      <stop offset="100%" stop-color="#0D1117"/>
    </linearGradient>
    <linearGradient id="waveStroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="50%" stop-color="#8B5CF6"/>
      <stop offset="100%" stop-color="#F43F5E"/>
    </linearGradient>
  </defs>
  {REDUCED_MOTION_STYLE}
  <rect width="1200" height="110" rx="10" fill="url(#footGrad)"/>
  <path class="dash-flow" d="M0 55 Q300 15 600 55 T1200 55" fill="none" stroke="url(#waveStroke)" stroke-width="2.5"/>
  <path d="M0 72 Q300 102 600 72 T1200 72" fill="none" stroke="#38BDF8" stroke-opacity="0.28" stroke-width="1.5"/>
  <text x="600" y="94" text-anchor="middle" fill="#94A3B8" font-family="Fira Code, monospace" font-size="13">RAYEES YOUSUF • SRINAGAR, INDIA • GENERATIVE AI &amp; FULL-STACK ENGINEERING</text>
</svg>"""


def gen_neon_divider() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 16" width="100%" role="img" aria-label="Neon Divider">
  <defs>
    <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0D1117" stop-opacity="0"/>
      <stop offset="30%" stop-color="#38BDF8"/>
      <stop offset="70%" stop-color="#8B5CF6"/>
      <stop offset="100%" stop-color="#0D1117" stop-opacity="0"/>
    </linearGradient>
  </defs>
  {REDUCED_MOTION_STYLE}
  <rect x="0" y="7" width="1000" height="2" fill="url(#divGrad)"/>
  <circle cx="500" cy="8" r="4" fill="#38BDF8" class="pulse"/>
  <circle cx="0" cy="8" r="3" fill="#FFFFFF">
    <animate attributeName="cx" values="100;900;100" dur="5s" repeatCount="indefinite"/>
  </circle>
</svg>"""


def gen_neural_network() -> str:
    layers = [
        [(90, 65), (90, 125), (90, 185)],
        [(260, 45), (260, 98), (260, 152), (260, 205)],
        [(430, 65), (430, 125), (430, 185)],
        [(580, 95), (580, 155)],
    ]
    edges = []
    for i in range(len(layers) - 1):
        for x1, y1 in layers[i]:
            for x2, y2 in layers[i + 1]:
                edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#38BDF8" stroke-opacity="0.25" stroke-width="1.3"/>')
    nodes = []
    colors = ["#38BDF8", "#8B5CF6", "#38BDF8", "#F43F5E"]
    for li, layer in enumerate(layers):
        for x, y in layer:
            nodes.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#0D1117" stroke="{colors[li]}" stroke-width="2.5"/>')
            nodes.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{colors[li]}" class="pulse"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 250" width="100%" role="img" aria-label="Animated AI Neural Network">
  {REDUCED_MOTION_STYLE}
  <rect width="680" height="250" rx="12" fill="#0D1117" stroke="#1E293B" stroke-width="1.5"/>
  <text x="24" y="28" fill="#38BDF8" font-family="Fira Code, monospace" font-size="13" font-weight="700">AI NEURAL NETWORK // DATA FLOW</text>
  {''.join(edges)}
  <path id="flow1" d="M90 65 L260 98 L430 125 L580 95" fill="none" stroke="#38BDF8" stroke-opacity="0.6" stroke-width="1.8" class="dash-flow"/>
  <path id="flow2" d="M90 185 L260 152 L430 185 L580 155" fill="none" stroke="#8B5CF6" stroke-opacity="0.6" stroke-width="1.8" class="dash-flow"/>
  <circle r="4" fill="#FFFFFF">
    <animateMotion dur="2.8s" repeatCount="indefinite" path="M90 65 L260 98 L430 125 L580 95"/>
  </circle>
  <circle r="4" fill="#38BDF8">
    <animateMotion dur="3.2s" repeatCount="indefinite" path="M90 185 L260 152 L430 185 L580 155"/>
  </circle>
  {''.join(nodes)}
  <text x="90" y="232" text-anchor="middle" fill="#94A3B8" font-family="Fira Code, monospace" font-size="11">Prompts</text>
  <text x="260" y="232" text-anchor="middle" fill="#94A3B8" font-family="Fira Code, monospace" font-size="11">Reasoning</text>
  <text x="430" y="232" text-anchor="middle" fill="#94A3B8" font-family="Fira Code, monospace" font-size="11">Evaluation</text>
  <text x="580" y="232" text-anchor="middle" fill="#94A3B8" font-family="Fira Code, monospace" font-size="11">Output</text>
</svg>"""


def gen_digital_globe() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 250" width="100%" role="img" aria-label="Rotating 3D Digital Globe">
  {REDUCED_MOTION_STYLE}
  <rect width="360" height="250" rx="12" fill="#0D1117" stroke="#1E293B" stroke-width="1.5"/>
  <text x="20" y="28" fill="#8B5CF6" font-family="Fira Code, monospace" font-size="13" font-weight="700">GLOBAL REMOTE DELIVERY</text>
  <g transform="translate(180 132)">
    <circle r="76" fill="#091E3A" fill-opacity="0.55" stroke="#38BDF8" stroke-width="1.8"/>
    <ellipse rx="76" ry="26" fill="none" stroke="#38BDF8" stroke-opacity="0.45" stroke-width="1.2"/>
    <ellipse rx="76" ry="52" fill="none" stroke="#38BDF8" stroke-opacity="0.28" stroke-width="1.1"/>
    <ellipse rx="28" ry="76" fill="none" stroke="#8B5CF6" stroke-opacity="0.55" stroke-width="1.2">
      <animate attributeName="rx" values="28;68;28" dur="7s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse rx="56" ry="76" fill="none" stroke="#38BDF8" stroke-opacity="0.4" stroke-width="1.2">
      <animate attributeName="rx" values="56;14;56" dur="7s" repeatCount="indefinite"/>
    </ellipse>
    <circle cx="-38" cy="-22" r="4" fill="#38BDF8" class="pulse"/>
    <circle cx="42" cy="-10" r="4" fill="#F43F5E" class="pulse"/>
    <circle cx="12" cy="34" r="4" fill="#8B5CF6" class="pulse"/>
    <path d="M-38 -22 Q0 -55 42 -10" fill="none" stroke="#38BDF8" stroke-width="1.5" class="dash-flow"/>
    <path d="M42 -10 Q32 22 12 34" fill="none" stroke="#8B5CF6" stroke-width="1.5" class="dash-flow"/>
  </g>
  <text x="180" y="232" text-anchor="middle" fill="#94A3B8" font-family="Fira Code, monospace" font-size="11">US • UK • APAC • REMOTE AI &amp; SAAS</text>
</svg>"""


def gen_terminal_intro() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 230" width="100%" role="img" aria-label="Animated Terminal Introduction">
  {REDUCED_MOTION_STYLE}
  <rect width="680" height="230" rx="12" fill="#0D1117" stroke="#334155" stroke-width="1.5"/>
  <rect width="680" height="32" rx="12" fill="#161B22"/>
  <circle cx="20" cy="16" r="5.5" fill="#F43F5E"/>
  <circle cx="38" cy="16" r="5.5" fill="#FBBF24"/>
  <circle cx="56" cy="16" r="5.5" fill="#22C55E"/>
  <text x="340" y="20" text-anchor="middle" fill="#94A3B8" font-family="Fira Code, monospace" font-size="12">rayees@genai-studio: ~</text>
  <g font-family="Fira Code, monospace" font-size="13">
    <text x="24" y="62" fill="#38BDF8">$ whoami --profile</text>
    <text x="24" y="88" fill="#E2E8F0">Rayees Yousuf | Generative AI &amp; LLM Evaluation | 5+ Years Experience</text>
    <text x="24" y="116" fill="#38BDF8">$ cat expertise.json</text>
    <text x="24" y="142" fill="#A78BFA">  "ai": ["LLM Evaluation", "RLHF Concepts", "Prompting", "AI Safety", "Agents"],</text>
    <text x="24" y="166" fill="#34D399">  "eng": ["Python", "TypeScript", "Next.js", "Node.js", "Shopify OS 2.0", "n8n"],</text>
    <text x="24" y="190" fill="#FBBF24">  "ops": ["SaaS Delivery", "Data Migration &amp; QA", "Jira / Linear / SLAs"]</text>
    <text x="24" y="214" fill="#38BDF8">$ <tspan class="blink" fill="#FFFFFF">_</tspan></text>
  </g>
</svg>"""


def gen_tech_orbit() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 300" width="100%" role="img" aria-label="Technology Stack Orbit">
  {REDUCED_MOTION_STYLE}
  <rect width="420" height="300" rx="12" fill="#0D1117" stroke="#1E293B" stroke-width="1.5"/>
  <text x="210" y="26" text-anchor="middle" fill="#38BDF8" font-family="Fira Code, monospace" font-size="13" font-weight="700">TECH STACK ORBIT</text>
  <g transform="translate(210 160)">
    <circle r="105" fill="none" stroke="#38BDF8" stroke-opacity="0.25" stroke-dasharray="4 4"/>
    <circle r="68" fill="none" stroke="#8B5CF6" stroke-opacity="0.3" stroke-dasharray="4 4"/>
    <circle r="28" fill="#1E1B4B" stroke="#38BDF8" stroke-width="2"/>
    <text y="5" text-anchor="middle" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="11" font-weight="700">AI CORE</text>
    <g class="spin-slow">
      <circle cx="105" cy="0" r="14" fill="#0F172A" stroke="#38BDF8" stroke-width="1.5"/>
      <text x="105" y="4" text-anchor="middle" fill="#38BDF8" font-family="Fira Code, monospace" font-size="9">PY</text>
      <circle cx="-105" cy="0" r="14" fill="#0F172A" stroke="#38BDF8" stroke-width="1.5"/>
      <text x="-105" y="4" text-anchor="middle" fill="#38BDF8" font-family="Fira Code, monospace" font-size="9">TS</text>
      <circle cx="0" cy="-105" r="14" fill="#0F172A" stroke="#8B5CF6" stroke-width="1.5"/>
      <text x="0" y="-101" text-anchor="middle" fill="#C4B5FD" font-family="Fira Code, monospace" font-size="9">LLM</text>
      <circle cx="0" cy="105" r="14" fill="#0F172A" stroke="#96BF48" stroke-width="1.5"/>
      <text x="0" y="109" text-anchor="middle" fill="#96BF48" font-family="Fira Code, monospace" font-size="8">SHOP</text>
    </g>
    <g class="spin-rev">
      <circle cx="48" cy="-48" r="12" fill="#0F172A" stroke="#F43F5E" stroke-width="1.5"/>
      <text x="48" y="-45" text-anchor="middle" fill="#FDA4AF" font-family="Fira Code, monospace" font-size="8">n8n</text>
      <circle cx="-48" cy="48" r="12" fill="#0F172A" stroke="#22C55E" stroke-width="1.5"/>
      <text x="-48" y="51" text-anchor="middle" fill="#86EFAC" font-family="Fira Code, monospace" font-size="8">NODE</text>
      <circle cx="-48" cy="-48" r="12" fill="#0F172A" stroke="#38BDF8" stroke-width="1.5"/>
      <text x="-48" y="-45" text-anchor="middle" fill="#BAE6FD" font-family="Fira Code, monospace" font-size="8">SQL</text>
      <circle cx="48" cy="48" r="12" fill="#0F172A" stroke="#8B5CF6" stroke-width="1.5"/>
      <text x="48" y="51" text-anchor="middle" fill="#DDD6FE" font-family="Fira Code, monospace" font-size="8">RAG</text>
    </g>
  </g>
</svg>"""


def gen_multi_agent_arch() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 210" width="100%" role="img" aria-label="Animated Multi-Agent AI Architecture">
  {REDUCED_MOTION_STYLE}
  <rect width="820" height="210" rx="12" fill="#0D1117" stroke="#1E293B" stroke-width="1.5"/>
  <text x="24" y="28" fill="#38BDF8" font-family="Fira Code, monospace" font-size="13" font-weight="700">MULTI-AGENT AI ORCHESTRATION &amp; HUMAN-IN-THE-LOOP</text>
  <!-- Connectors -->
  <path d="M170 108 H250 M410 72 H490 M410 144 H490 M640 108 H710" fill="none" stroke="#38BDF8" stroke-width="2" class="dash-flow"/>
  <path d="M250 108 L290 72 M250 108 L290 144 M450 72 L490 108 M450 144 L490 108" fill="none" stroke="#8B5CF6" stroke-width="1.8" class="dash-flow"/>
  <!-- Nodes -->
  <rect x="30" y="78" width="140" height="60" rx="10" fill="#161B22" stroke="#38BDF8" stroke-width="1.8"/>
  <text x="100" y="105" text-anchor="middle" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="12" font-weight="700">Orchestrator</text>
  <text x="100" y="123" text-anchor="middle" fill="#38BDF8" font-family="Fira Code, monospace" font-size="10">Task Routing</text>

  <rect x="290" y="45" width="160" height="52" rx="10" fill="#161B22" stroke="#8B5CF6" stroke-width="1.8"/>
  <text x="370" y="69" text-anchor="middle" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="12" font-weight="700">Planner Agent</text>
  <text x="370" y="85" text-anchor="middle" fill="#C4B5FD" font-family="Fira Code, monospace" font-size="10">RAG &amp; Tooling</text>

  <rect x="290" y="118" width="160" height="52" rx="10" fill="#161B22" stroke="#8B5CF6" stroke-width="1.8"/>
  <text x="370" y="142" text-anchor="middle" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="12" font-weight="700">Executor Agent</text>
  <text x="370" y="158" text-anchor="middle" fill="#C4B5FD" font-family="Fira Code, monospace" font-size="10">Code &amp; Workflows</text>

  <rect x="490" y="78" width="150" height="60" rx="10" fill="#161B22" stroke="#F43F5E" stroke-width="1.8"/>
  <text x="565" y="105" text-anchor="middle" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="12" font-weight="700">Evaluator</text>
  <text x="565" y="123" text-anchor="middle" fill="#FDA4AF" font-family="Fira Code, monospace" font-size="10">Rubric &amp; Safety</text>

  <rect x="680" y="78" width="115" height="60" rx="10" fill="#064E3B" stroke="#34D399" stroke-width="1.8"/>
  <text x="737" y="105" text-anchor="middle" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="11" font-weight="700">Human</text>
  <text x="737" y="123" text-anchor="middle" fill="#6EE7B7" font-family="Fira Code, monospace" font-size="10">Review</text>

  <circle r="4" fill="#38BDF8">
    <animateMotion dur="3.4s" repeatCount="indefinite" path="M170 108 L290 72 L450 72 L490 108 L680 108"/>
  </circle>
</svg>"""


def gen_expertise_radar() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 300" width="100%" role="img" aria-label="Animated Expertise Radar">
  {REDUCED_MOTION_STYLE}
  <rect width="420" height="300" rx="12" fill="#0D1117" stroke="#1E293B" stroke-width="1.5"/>
  <text x="210" y="26" text-anchor="middle" fill="#8B5CF6" font-family="Fira Code, monospace" font-size="13" font-weight="700">CV-SUPPORTED EXPERTISE RADAR</text>
  <g transform="translate(210 162)">
    <polygon points="0,-85 74,-42 74,42 0,85 -74,42 -74,-42" fill="none" stroke="#334155" stroke-width="1.2"/>
    <polygon points="0,-55 48,-27 48,27 0,55 -48,27 -48,-27" fill="none" stroke="#334155" stroke-width="1"/>
    <line x1="0" y1="0" x2="0" y2="-85" stroke="#334155"/>
    <line x1="0" y1="0" x2="74" y2="-42" stroke="#334155"/>
    <line x1="0" y1="0" x2="74" y2="42" stroke="#334155"/>
    <line x1="0" y1="0" x2="0" y2="85" stroke="#334155"/>
    <line x1="0" y1="0" x2="-74" y2="42" stroke="#334155"/>
    <line x1="0" y1="0" x2="-74" y2="-42" stroke="#334155"/>
    <polygon points="0,-72 64,-36 62,36 0,72 -62,36 -64,-36" fill="#38BDF8" fill-opacity="0.18" stroke="#38BDF8" stroke-width="2" class="pulse"/>
    <line x1="0" y1="0" x2="0" y2="-85" stroke="#8B5CF6" stroke-width="2" class="spin-slow"/>
    <text x="0" y="-96" text-anchor="middle" fill="#E2E8F0" font-family="Fira Code, monospace" font-size="10">LLM Eval &amp; Safety</text>
    <text x="84" y="-44" text-anchor="start" fill="#E2E8F0" font-family="Fira Code, monospace" font-size="10">Agentic AI</text>
    <text x="84" y="48" text-anchor="start" fill="#E2E8F0" font-family="Fira Code, monospace" font-size="10">Full-Stack</text>
    <text x="0" y="106" text-anchor="middle" fill="#E2E8F0" font-family="Fira Code, monospace" font-size="10">Shopify OS 2.0</text>
    <text x="-84" y="48" text-anchor="end" fill="#E2E8F0" font-family="Fira Code, monospace" font-size="10">Data &amp; QA</text>
    <text x="-84" y="-44" text-anchor="end" fill="#E2E8F0" font-family="Fira Code, monospace" font-size="10">Operations</text>
  </g>
</svg>"""


def gen_featured_showcase() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 140" width="100%" role="img" aria-label="Animated Featured Projects Showcase">
  {REDUCED_MOTION_STYLE}
  <rect width="820" height="140" rx="12" fill="#0D1117" stroke="#1E293B" stroke-width="1.5"/>
  <text x="24" y="26" fill="#38BDF8" font-family="Fira Code, monospace" font-size="13" font-weight="700">VERIFIED GITHUB REPOSITORY SPOTLIGHT</text>
  <g transform="translate(24 42)">
    <rect width="180" height="78" rx="8" fill="#161B22" stroke="#38BDF8" stroke-width="1.4" class="float"/>
    <text x="12" y="24" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="11" font-weight="700">OpenAgent Studio</text>
    <text x="12" y="44" fill="#94A3B8" font-family="Fira Code, monospace" font-size="10">BYOK AI Workflows</text>
    <text x="12" y="62" fill="#38BDF8" font-family="Fira Code, monospace" font-size="10">Node.js • Postgres</text>
  </g>
  <g transform="translate(220 42)">
    <rect width="185" height="78" rx="8" fill="#161B22" stroke="#8B5CF6" stroke-width="1.4" class="float"/>
    <text x="12" y="24" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="11" font-weight="700">Interview Scoring</text>
    <text x="12" y="44" fill="#94A3B8" font-family="Fira Code, monospace" font-size="10">1-5 Rubric &amp; Quotes</text>
    <text x="12" y="62" fill="#C4B5FD" font-family="Fira Code, monospace" font-size="10">React • MongoDB</text>
  </g>
  <g transform="translate(421 42)">
    <rect width="180" height="78" rx="8" fill="#161B22" stroke="#34D399" stroke-width="1.4" class="float"/>
    <text x="12" y="24" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="11" font-weight="700">Awesome AI Agents</text>
    <text x="12" y="44" fill="#94A3B8" font-family="Fira Code, monospace" font-size="10">Local Ollama Catalog</text>
    <text x="12" y="62" fill="#6EE7B7" font-family="Fira Code, monospace" font-size="10">Python • 10k Branch</text>
  </g>
  <g transform="translate(617 42)">
    <rect width="178" height="78" rx="8" fill="#161B22" stroke="#F43F5E" stroke-width="1.4" class="float"/>
    <text x="12" y="24" fill="#FFFFFF" font-family="Fira Code, monospace" font-size="11" font-weight="700">Hallucination Engine</text>
    <text x="12" y="44" fill="#94A3B8" font-family="Fira Code, monospace" font-size="10">Claim Groundedness</text>
    <text x="12" y="62" fill="#FDA4AF" font-family="Fira Code, monospace" font-size="10">Python • AI Safety</text>
  </g>
</svg>"""


def gen_matrix_rain() -> str:
    cols = []
    tokens = ["0", "1", "A", "I", "L", "M", "9", "F", "X", "7", "E", "V"]
    for idx in range(18):
        x = 28 + idx * 54
        dur = 3.0 + (idx % 5) * 0.7
        ch = tokens[idx % len(tokens)]
        cols.append(
            f'<text x="{x}" y="14" fill="#38BDF8" fill-opacity="0.35" font-family="Fira Code, monospace" font-size="12">'
            f'{ch}<animate attributeName="y" values="10;62;10" dur="{dur:.1f}s" repeatCount="indefinite"/></text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 64" width="100%" role="img" aria-label="Subtle Matrix Digital Rain">
  {REDUCED_MOTION_STYLE}
  <rect width="1000" height="64" rx="8" fill="#0D1117"/>
  {''.join(cols)}
  <text x="500" y="37" text-anchor="middle" fill="#94A3B8" font-family="Fira Code, monospace" font-size="12" letter-spacing="3">SYNTHESIS • EVALUATION • AUTOMATION • DELIVERY</text>
</svg>"""


def gen_ai_mascot() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 230" width="100%" role="img" aria-label="Custom AI Robot Mascot">
  {REDUCED_MOTION_STYLE}
  <rect width="260" height="230" rx="12" fill="#0D1117" stroke="#1E293B" stroke-width="1.5"/>
  <g transform="translate(130 118)" class="float">
    <!-- Antenna -->
    <line x1="0" y1="-58" x2="0" y2="-76" stroke="#38BDF8" stroke-width="3"/>
    <circle cx="0" cy="-80" r="6" fill="#F43F5E" class="pulse"/>
    <!-- Head -->
    <rect x="-46" y="-58" width="92" height="58" rx="14" fill="#161B22" stroke="#38BDF8" stroke-width="2.2"/>
    <!-- Visor & animated eyes -->
    <rect x="-34" y="-44" width="68" height="28" rx="8" fill="#091E3A"/>
    <circle cx="-16" cy="-30" r="6" fill="#38BDF8" class="pulse"/>
    <circle cx="16" cy="-30" r="6" fill="#38BDF8" class="pulse"/>
    <!-- Body -->
    <rect x="-38" y="6" width="76" height="52" rx="10" fill="#161B22" stroke="#8B5CF6" stroke-width="2"/>
    <!-- Processing indicator bars -->
    <rect x="-22" y="22" width="10" height="18" rx="2" fill="#38BDF8" class="pulse"/>
    <rect x="-5" y="18" width="10" height="22" rx="2" fill="#8B5CF6" class="pulse"/>
    <rect x="12" y="24" width="10" height="16" rx="2" fill="#34D399" class="pulse"/>
  </g>
  <text x="130" y="212" text-anchor="middle" fill="#94A3B8" font-family="Fira Code, monospace" font-size="11">GENAI CO-PILOT // READY</text>
</svg>"""


def gen_certifications_showcase() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 120" width="100%" role="img" aria-label="Animated Certifications Showcase">
  {REDUCED_MOTION_STYLE}
  <rect width="820" height="120" rx="12" fill="#0D1117" stroke="#1E293B" stroke-width="1.5"/>
  <text x="24" y="26" fill="#8B5CF6" font-family="Fira Code, monospace" font-size="13" font-weight="700">CERTIFICATIONS &amp; PROFESSIONAL LEARNING HIGHLIGHTS</text>
  <g font-family="Fira Code, monospace" font-size="11" font-weight="600">
    <rect x="24" y="42" width="180" height="56" rx="8" fill="#161B22" stroke="#38BDF8" stroke-width="1.3"/>
    <text x="36" y="65" fill="#FFFFFF">Scaler · Full-Stack AI</text>
    <text x="36" y="84" fill="#38BDF8">Feb 2025</text>

    <rect x="220" y="42" width="185" height="56" rx="8" fill="#161B22" stroke="#8B5CF6" stroke-width="1.3"/>
    <text x="232" y="65" fill="#FFFFFF">Prompt &amp; AI Safety</text>
    <text x="232" y="84" fill="#C4B5FD">IMTF · Feb 2025</text>

    <rect x="421" y="42" width="180" height="56" rx="8" fill="#161B22" stroke="#F43F5E" stroke-width="1.3"/>
    <text x="433" y="65" fill="#FFFFFF">AWS Solutions Arch.</text>
    <text x="433" y="84" fill="#FDA4AF">AWS · OWASP Top 10</text>

    <rect x="617" y="42" width="178" height="56" rx="8" fill="#161B22" stroke="#34D399" stroke-width="1.3"/>
    <text x="629" y="65" fill="#FFFFFF">Data &amp; Finance Sims</text>
    <text x="629" y="84" fill="#6EE7B7">Accenture · JPM · HSBC</text>
  </g>
</svg>"""


def main() -> None:
    write_svg(ARTWORK_DIR / "hero-banner.svg", gen_hero_banner())
    write_svg(ARTWORK_DIR / "footer-wave.svg", gen_footer_wave())
    write_svg(ANIM_DIR / "neon-divider.svg", gen_neon_divider())
    write_svg(ANIM_DIR / "neural-network.svg", gen_neural_network())
    write_svg(ANIM_DIR / "digital-globe.svg", gen_digital_globe())
    write_svg(ANIM_DIR / "terminal-intro.svg", gen_terminal_intro())
    write_svg(ANIM_DIR / "tech-orbit.svg", gen_tech_orbit())
    write_svg(ANIM_DIR / "multi-agent-arch.svg", gen_multi_agent_arch())
    write_svg(ANIM_DIR / "expertise-radar.svg", gen_expertise_radar())
    write_svg(ANIM_DIR / "featured-showcase.svg", gen_featured_showcase())
    write_svg(ANIM_DIR / "matrix-rain.svg", gen_matrix_rain())
    write_svg(ANIM_DIR / "ai-mascot.svg", gen_ai_mascot())
    write_svg(ANIM_DIR / "certifications-showcase.svg", gen_certifications_showcase())
    print("Generated and validated all 13 SVG assets.")


if __name__ == "__main__":
    main()
