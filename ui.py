"""Visual layer: 'bio-digital' style — white-gray canvas, soft iridescent ring, black accents."""

FONT = "https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap"

RING_GRADIENT = ("conic-gradient(from 0deg, #9fd3ff, #b8f0c8, #fff1b8, #ffc9de, "
                 "#d6c5ff, #a8e6ff, #9fd3ff)")

CSS = f"""
<style>
@import url('{FONT}');

:root {{
  --ink: #111113;
  --ink-2: #6e6e76;
  --ink-3: #a3a3ab;
  --line: #e4e4e9;
  --card: rgba(255,255,255,0.78);
  --canvas: #f3f3f5;
  --ring: {RING_GRADIENT};
}}

html, body, [class*="css"], .stApp, .stMarkdown, button, input, textarea {{
  font-family: 'Outfit', 'Segoe UI', system-ui, -apple-system, sans-serif !important;
}}
.stApp {{
  background: radial-gradient(1200px 700px at 50% -10%, #ffffff 0%, var(--canvas) 55%, #ececf0 100%);
  color: var(--ink);
}}

/* Streamlit chrome */
header[data-testid="stHeader"] {{ background: transparent; }}
[data-testid="stAppDeployButton"], [data-testid="stDecoration"], footer, #MainMenu {{ display: none !important; }}
[data-testid="stMainBlockContainer"] {{ padding-top: 1.2rem; max-width: 1100px; }}

/* ---------- Hero ---------- */
.hero {{
  position: relative; overflow: hidden; border-radius: 28px; height: 460px;
  background: radial-gradient(circle at 50% 48%, #ffffff 0%, #f4f4f6 55%, #e8e8ec 100%);
  border: 1px solid var(--line);
  box-shadow: 0 30px 60px -40px rgba(17,17,19,.25);
}}
.hero.compact {{ height: 112px; border-radius: 22px; }}
.topbar {{
  position: absolute; top: 18px; left: 22px; right: 22px; z-index: 3;
  display: flex; align-items: center; gap: 10px;
}}
.brand {{ display: flex; align-items: center; gap: 9px; font-weight: 600; font-size: 15px; letter-spacing: -.01em; }}
.logo-ring {{ width: 18px; height: 18px; border-radius: 50%; background: var(--ring);
  -webkit-mask: radial-gradient(farthest-side, transparent 55%, #000 58%);
          mask: radial-gradient(farthest-side, transparent 55%, #000 58%);
  animation: spin 8s linear infinite; }}
.pill {{ display: inline-flex; align-items: center; gap: 7px; padding: 6px 13px; border-radius: 999px;
  font-size: 12px; color: var(--ink); border: 1px solid var(--line); background: rgba(255,255,255,.7); white-space: nowrap; }}
.pill.dark {{ background: var(--ink); color: #fff; border-color: var(--ink); }}
.pill .knob {{ width: 14px; height: 14px; border-radius: 50%; background: #fff; }}
.pill .dot {{ width: 7px; height: 7px; border-radius: 50%; background: #3ddc84; box-shadow: 0 0 0 4px rgba(61,220,132,.18);
  animation: pulse 2.4s ease-in-out infinite; }}
.nav {{ display: flex; gap: 6px; margin-left: 6px; }}
.spacer {{ flex: 1; }}

.ring-wrap {{ position: absolute; inset: 0; display: grid; place-items: center; pointer-events: none; }}
.ring {{ position: absolute; width: 360px; height: 360px; border-radius: 50%; background: var(--ring);
  -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 34px), #000 calc(100% - 33px));
          mask: radial-gradient(farthest-side, transparent calc(100% - 34px), #000 calc(100% - 33px));
  filter: blur(22px); opacity: .6; animation: spin 26s linear infinite, breathe 9s ease-in-out infinite; }}
.ring.halo {{ width: 430px; height: 430px; filter: blur(50px); opacity: .32; animation-duration: 40s, 11s; }}
.ring.edge {{ width: 352px; height: 352px; filter: blur(2px); opacity: .45;
  -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 2px));
          mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 2px));
  animation-direction: reverse; animation-duration: 18s, 9s; }}

.hero-title {{ position: absolute; inset: 0; display: grid; place-items: center; text-align: center; z-index: 2; }}
.hero-title h1 {{ font-size: 44px; font-weight: 600; letter-spacing: -.035em; margin: 0; color: var(--ink); line-height: 1.05; padding: 0; }}
.hero-title p {{ font-size: 40px; font-weight: 500; letter-spacing: -.035em; margin: 2px 0 0; color: var(--ink); line-height: 1.1; }}
.hero-title .muted {{ color: var(--ink-3); font-weight: 300; }}

.hero-foot {{ position: absolute; left: 22px; right: 22px; bottom: 20px; z-index: 3;
  display: flex; align-items: flex-end; justify-content: space-between; gap: 18px; }}
.caption {{ max-width: 330px; font-size: 13px; line-height: 1.35; color: var(--ink); }}
.caption small {{ display: block; color: var(--ink-3); font-size: 11px; margin-bottom: 6px; letter-spacing: .02em; }}
.chips {{ display: flex; gap: 6px; flex-wrap: wrap; justify-content: flex-end; }}
.divider {{ position: absolute; left: 50%; bottom: 20px; width: 1px; height: 38px; background: var(--line); z-index: 3; }}

/* compact header (during chat) */
.mini-ring {{ position: relative; width: 52px; height: 52px; flex: none; }}
.mini-ring::before, .mini-ring::after {{ content: ""; position: absolute; inset: 0; border-radius: 50%; background: var(--ring);
  -webkit-mask: radial-gradient(farthest-side, transparent 62%, #000 66%);
          mask: radial-gradient(farthest-side, transparent 62%, #000 66%); animation: spin 14s linear infinite; }}
.mini-ring::after {{ filter: blur(8px); opacity: .7; }}
.compact-inner {{ position: absolute; inset: 0; display: flex; align-items: center; gap: 18px; padding: 0 24px; z-index: 2; }}
.compact-inner h2 {{ font-size: 24px; font-weight: 600; letter-spacing: -.03em; margin: 0; padding: 0; color: var(--ink); }}
.compact-inner h2 .muted {{ color: var(--ink-3); font-weight: 300; }}
.hero.compact {{ height: 92px; }}

/* ---------- KPI cards ---------- */
.kpis {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 14px 0 6px; }}
.kpi {{ background: var(--card); backdrop-filter: blur(10px); border: 1px solid var(--line); border-radius: 20px; padding: 16px 18px; }}
.kpi b {{ display: block; font-size: 30px; font-weight: 600; letter-spacing: -.03em; color: var(--ink); line-height: 1.1; }}
.kpi span {{ font-size: 13px; color: var(--ink-2); line-height: 1.3; }}
.section-label {{ font-size: 12px; color: var(--ink-3); letter-spacing: .04em; text-transform: uppercase; margin: 18px 2px 8px; }}

/* ---------- Buttons (example questions, new chat) ---------- */
.stButton > button {{
  border-radius: 999px !important; border: 1px solid var(--line) !important; background: rgba(255,255,255,.75) !important;
  color: var(--ink) !important; font-size: 13.5px !important; padding: 8px 16px !important; text-align: left !important;
  box-shadow: none !important; transition: all .2s ease;
}}
.stButton > button:hover {{ background: var(--ink) !important; color: #fff !important; border-color: var(--ink) !important; }}

/* ---------- Chat messages ---------- */
[data-testid="stChatMessage"] {{
  background: var(--card); border: 1px solid var(--line); border-radius: 22px; padding: 16px 18px;
  box-shadow: 0 18px 40px -32px rgba(17,17,19,.35); margin-bottom: 10px; backdrop-filter: blur(8px);
}}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {{
  flex-direction: row-reverse; background: var(--ink); border-color: var(--ink); color: #fff;
  margin-left: auto; width: fit-content !important; max-width: 80%; border-radius: 22px 22px 6px 22px;
}}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) p {{ color: #fff; }}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {{ text-align: right; }}
[data-testid="stChatMessageAvatarUser"] {{ background: #fff !important; border-radius: 50% !important; position: relative; }}
[data-testid="stChatMessageAvatarUser"] > * {{ opacity: 0; }}
[data-testid="stChatMessageAvatarUser"]::before {{ content: ""; position: absolute; inset: 30%; border-radius: 50%; background: var(--ink); }}
[data-testid="stChatMessageAvatarAssistant"] {{ background: transparent !important; position: relative; }}
[data-testid="stChatMessageAvatarAssistant"] svg {{ opacity: 0; }}
[data-testid="stChatMessageAvatarAssistant"]::before {{
  content: ""; position: absolute; inset: 1px; border-radius: 50%; background: var(--ring);
  -webkit-mask: radial-gradient(farthest-side, transparent 52%, #000 56%);
          mask: radial-gradient(farthest-side, transparent 52%, #000 56%);
  animation: spin 10s linear infinite;
}}
[data-testid="stChatMessageContent"] a {{ color: var(--ink); text-decoration: underline; text-underline-offset: 3px; }}
.meta {{ font-size: 11.5px; color: var(--ink-3); margin-top: 6px; }}

/* status widget (agents at work) */
[data-testid="stExpander"] details {{ border-radius: 16px !important; border: 1px solid var(--line) !important; background: rgba(255,255,255,.6); }}

/* ---------- Chat input ---------- */
[data-testid="stBottom"] > div {{ background: transparent; }}
[data-testid="stBottomBlockContainer"] {{ max-width: 1100px; padding-bottom: 22px; }}
[data-testid="stChatInput"] {{
  border: 1px solid var(--line) !important; background: #fff !important;
  box-shadow: 0 20px 40px -28px rgba(17,17,19,.45) !important;
}}
[data-testid="stChatInput"], [data-testid="stChatInput"] > div {{ border-radius: 28px !important; overflow: hidden; }}
[data-testid="stChatInput"] > div {{ border-color: transparent !important; }}
[data-testid="stChatInput"] textarea {{ font-size: 15px !important; }}
[data-testid="stChatInputSubmitButton"] {{ background: var(--ink) !important; border-radius: 50% !important; }}
[data-testid="stChatInputSubmitButton"] svg {{ fill: #fff !important; color: #fff !important; }}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {{ background: rgba(255,255,255,.72); border-right: 1px solid var(--line); backdrop-filter: blur(12px); }}
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {{ font-weight: 600; letter-spacing: -.02em; }}

@keyframes spin {{ to {{ transform: rotate(360deg); }} }}
@keyframes breathe {{ 0%, 100% {{ scale: 1; }} 50% {{ scale: 1.04; }} }}
@keyframes pulse {{ 0%, 100% {{ box-shadow: 0 0 0 3px rgba(61,220,132,.20); }} 50% {{ box-shadow: 0 0 0 7px rgba(61,220,132,.05); }} }}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
@media (max-width: 760px) {{
  .nav, .divider {{ display: none; }} .hero {{ height: 400px; }} .ring {{ width: 300px; height: 300px; }}
  .ring.halo {{ width: 340px; height: 340px; }} .ring.edge {{ width: 294px; height: 294px; }}
  .hero-title h1 {{ font-size: 32px; }} .hero-title p {{ font-size: 28px; }} .kpis {{ grid-template-columns: 1fr; }}
  .caption {{ display: none; }}
}}
</style>
"""

HERO = """
<div class="hero">
  <div class="topbar">
    <div class="brand"><span class="logo-ring"></span>RebuildUA</div>
    <span class="pill dark"><span class="knob"></span>AI assistant</span>
    <div class="nav"><span class="pill">Strategy</span><span class="pill">Prozorro data</span><span class="pill">Tender match</span></div>
    <div class="spacer"></div>
    <span class="pill"><span class="dot"></span>Live Prozorro API</span>
  </div>
  <div class="ring-wrap"><div class="ring halo"></div><div class="ring"></div><div class="ring edge"></div></div>
  <div class="hero-title"><div>
    <h1>RebuildUA</h1>
    <p><span class="muted">reconstruction</span> made competitive</p>
  </div></div>
  <div class="divider"></div>
  <div class="hero-foot">
    <div class="caption"><small>AUK · SBA 532 · AI strategy for Ukraine</small>
      An AI assistant that helps small contractors find reconstruction tenders, and helps the state get real competition.</div>
    <div class="chips"><span class="pill">Multi-agent</span><span class="pill">Prozorro data</span><span class="pill">Aug–Nov 2026</span></div>
  </div>
</div>
"""

COMPACT = """
<div class="hero compact">
  <div class="compact-inner">
    <div class="mini-ring"></div>
    <h2>RebuildUA <span class="muted">· reconstruction made competitive</span></h2>
    <div class="spacer"></div>
    <span class="pill"><span class="dot"></span>Live Prozorro API</span>
  </div>
</div>
"""

KPIS = """
<div class="kpis">
  <div class="kpi"><b>92.8%</b><span>of housing reconstruction tenders had a single bidder</span></div>
  <div class="kpi"><b>1.2% → 8.0%</b><span>median savings: one bidder vs two or more</span></div>
  <div class="kpi"><b>608</b><span>tenders analysed, August–November 2026</span></div>
</div>
"""
