import streamlit as st
from pathlib import Path
import html
from urllib.parse import quote

# ============================================================
# PERSONAL PORTFOLIO CONFIGURATION
# Update the contact details and social links in this section.
# ============================================================
NAME = "Rishu Raja"
ROLE = "Aspiring Data Analyst | Machine Learning Enthusiast | AI Developer"
LOCATION = "Bokaro Steel City, Jharkhand, India"
EMAIL = "rishuraja87096@gmail.com"
PHONE = "7846874562"
LINKEDIN_URL = "https://www.linkedin.com/in/rishu-raja-b82608326/"
GITHUB_URL = ""    # Add your actual GitHub profile URL before publishing
LEETCODE_URL = ""  # Optional
RESUME_PATH = Path("assets/resume.pdf")
PROFILE_PATH = Path("assets/profile.jpg")

st.set_page_config(
    page_title=f"{NAME} | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --------------------------- Theme Configuration ---------------------------
THEMES = {
    "dark": {
        "font_heading": "'Space Grotesk', sans-serif",
        "font_body": "'DM Sans', sans-serif",
        "body_size": "1rem",
        "body_weight": "400",
        "line_height": "1.75",
        "hero_title_size": "clamp(2.15rem, 6vw, 5rem)",
        "hero_role_size": "clamp(1.1rem, 2.4vw, 1.45rem)",
        "hero_copy_size": "clamp(0.96rem, 1.5vw, 1.08rem)",
        "section_title_size": "2.1rem",
        "card_title_size": "1.2rem",
        "card_copy_size": "0.93rem",
        "heading_tracking": "-0.055em",
        "section_tracking": "-0.04em",
        "bg": "#080b14",
        "bg_glow_1": "rgba(105,76,210,.18)",
        "bg_glow_2": "rgba(42,135,210,.13)",
        "sidebar_bg": "#0d1320",
        "panel_bg": "linear-gradient(145deg, rgba(19,28,46,.96), rgba(13,19,32,.96))",
        "panel_shadow": "0 12px 36px rgba(0,0,0,.18)",
        "card_bg": "linear-gradient(145deg, rgba(19,28,46,.98), rgba(13,19,32,.98))",
        "metric_bg": "rgba(19,28,46,.8)",
        "text": "#f3f6ff",
        "text_soft": "#dbe5f8",
        "muted": "#a4aec2",
        "muted_2": "#8491a9",
        "accent": "#9b7bff",
        "accent_kicker": "#a994ff",
        "blue": "#56b5ff",
        "link_hover": "#b59bff",
        "eyebrow_text": "#c7b8ff",
        "eyebrow_bg": "rgba(155,123,255,.09)",
        "eyebrow_border": "rgba(155,123,255,.38)",
        "hero_gradient": "linear-gradient(95deg, #b59bff 5%, #62c4ff 90%)",
        "tag_text": "#cbd7ed",
        "tag_bg": "rgba(95,133,190,.14)",
        "tag_border": "rgba(125,160,210,.18)",
        "chip_bg": "#151f32",
        "chip_text": "#dce5f6",
        "line": "rgba(255,255,255,.09)",
        "timeline_line": "rgba(155,123,255,.6)",
        "form_bg": "rgba(19,28,46,.72)",
        "input_bg": "#0d1422",
        "input_text": "#f3f6ff",
        "input_border": "rgba(255,255,255,.12)",
        "input_placeholder": "#7d8aa3",
        "avatar_bg": "radial-gradient(circle at 30% 25%,rgba(155,123,255,.35),transparent 42%),linear-gradient(145deg,#18233b,#0d1320)",
        "avatar_border": "rgba(155,123,255,.45)",
        "avatar_shadow": "0 25px 70px rgba(0,0,0,.3)",
        "avatar_gradient": "linear-gradient(120deg,#c2aaff,#65c8ff)",
        "btn_bg": "linear-gradient(110deg, #7658df, #397fc5)",
        "btn_border": "rgba(155,123,255,.55)",
        "btn_hover_border": "#b8a5ff",
        "code_bg": "rgba(155,123,255,.14)",
        "code_text": "#d6c8ff",
        "toggle_track": "#7658df",
        "toggle_border": "#9b7bff",
        "toggle_thumb": "#ffffff",
        "dialog_bg": "#0f1628",
        "dialog_shadow": "0 28px 80px rgba(0,0,0,.6)",
        "card_hover_shadow": "0 18px 42px rgba(155,123,255,.16)",
        "results_box_bg": "rgba(155,123,255,.07)",
        "caption_color": "#7dd3fc",
    },
    "light": {
        "font_heading": "'Outfit', sans-serif",
        "font_body": "'Plus Jakarta Sans', sans-serif",
        "body_size": "0.98rem",
        "body_weight": "500",
        "line_height": "1.7",
        "hero_title_size": "clamp(2.05rem, 5.5vw, 4.65rem)",
        "hero_role_size": "clamp(1.05rem, 2.2vw, 1.35rem)",
        "hero_copy_size": "clamp(0.95rem, 1.4vw, 1.03rem)",
        "section_title_size": "1.95rem",
        "card_title_size": "1.16rem",
        "card_copy_size": "0.92rem",
        "heading_tracking": "-0.035em",
        "section_tracking": "-0.025em",
        "bg": "#f6f8fc",
        "bg_glow_1": "rgba(109,74,255,.09)",
        "bg_glow_2": "rgba(37,99,235,.08)",
        "sidebar_bg": "#eef2f9",
        "panel_bg": "linear-gradient(145deg, rgba(255,255,255,.98), rgba(246,249,255,.96))",
        "panel_shadow": "0 10px 30px rgba(15,23,42,.06)",
        "card_bg": "linear-gradient(145deg, rgba(255,255,255,.99), rgba(246,249,255,.98))",
        "metric_bg": "rgba(255,255,255,.92)",
        "text": "#0b1220",
        "text_soft": "#1e293b",
        "muted": "#334155",
        "muted_2": "#475569",
        "accent": "#6d4aff",
        "accent_kicker": "#5b3fd9",
        "blue": "#2563eb",
        "link_hover": "#5b21b6",
        "eyebrow_text": "#5b3fd9",
        "eyebrow_bg": "rgba(109,74,255,.08)",
        "eyebrow_border": "rgba(109,74,255,.28)",
        "hero_gradient": "linear-gradient(95deg, #6d3df5 5%, #0284c7 90%)",
        "tag_text": "#1e3a8a",
        "tag_bg": "rgba(37,99,235,.08)",
        "tag_border": "rgba(37,99,235,.18)",
        "chip_bg": "#eef2ff",
        "chip_text": "#1e293b",
        "line": "rgba(15,23,42,.10)",
        "timeline_line": "rgba(109,74,255,.55)",
        "form_bg": "rgba(255,255,255,.92)",
        "input_bg": "#ffffff",
        "input_text": "#0f172a",
        "input_border": "rgba(15,23,42,.18)",
        "input_placeholder": "#94a3b8",
        "avatar_bg": "radial-gradient(circle at 30% 25%,rgba(109,74,255,.16),transparent 46%),linear-gradient(145deg,#eef2ff,#e2e8f0)",
        "avatar_border": "rgba(109,74,255,.30)",
        "avatar_shadow": "0 20px 55px rgba(15,23,42,.10)",
        "avatar_gradient": "linear-gradient(120deg,#6d3df5,#0284c7)",
        "btn_bg": "linear-gradient(110deg, #6d4aff, #2563eb)",
        "btn_border": "rgba(109,74,255,.45)",
        "btn_hover_border": "#4f46e5",
        "code_bg": "rgba(109,74,255,.11)",
        "code_text": "#4c1d95",
        "toggle_track": "#64748b",
        "toggle_border": "#334155",
        "toggle_thumb": "#ffffff",
        "dialog_bg": "#ffffff",
        "dialog_shadow": "0 24px 70px rgba(15,23,42,.18)",
        "card_hover_shadow": "0 16px 38px rgba(109,74,255,.14)",
        "results_box_bg": "rgba(109,74,255,.06)",
        "caption_color": "#1d4ed8",
    },
}

# --------------------------- Navigation & Mode Toggle ---------------------------
nav_left, nav_right = st.columns([4.6, 1.3], vertical_alignment="center")
with nav_right:
    is_dark = st.toggle("🌙 Dark Mode", value=True, key="theme_mode_toggle")
theme = THEMES["dark" if is_dark else "light"]

with nav_left:
    st.markdown(f"""
    <div class="top-nav">
      <div class="brand-mark">
        RR<span style="color:{theme['accent']};">.</span>
      </div>
      <div class="nav-links">
        <a href="#about">About</a><a href="#skills">Skills</a><a href="#projects">Projects</a>
        <a href="#experience">Experience</a><a href="#education">Education</a><a href="#contact">Contact</a>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="nav-divider"></div>', unsafe_allow_html=True)

# --------------------------- Styling ---------------------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Outfit:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {{
    --bg: {theme['bg']};
    --text: {theme['text']};
    --text-soft: {theme['text_soft']};
    --muted: {theme['muted']};
    --muted-2: {theme['muted_2']};
    --accent: {theme['accent']};
    --accent-kicker: {theme['accent_kicker']};
    --blue: {theme['blue']};
    --line: {theme['line']};
    --font-heading: {theme['font_heading']};
    --font-body: {theme['font_body']};
}}
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {{
    scroll-behavior: smooth !important;
}}
#about, #skills, #projects, #experience, #certifications, #education, #contact {{
    scroll-margin-top: 2.2rem;
}}
.stApp {{
    background:
      radial-gradient(ellipse at 15% 0%, {theme['bg_glow_1']}, transparent 34%),
      radial-gradient(ellipse at 90% 18%, {theme['bg_glow_2']}, transparent 30%),
      var(--bg) !important;
    color: var(--text);
    font-family: var(--font-body);
    font-size: {theme['body_size']};
    font-weight: {theme['body_weight']};
    transition: background 0.25s ease, color 0.25s ease;
}}
[data-testid="stAppViewContainer"], [data-testid="stMain"] {{
    background: transparent !important;
    overflow-x: hidden !important;
}}
.block-container {{ max-width: 1180px; padding-top: 3.4rem; padding-bottom: 4rem; padding-left: 1.5rem; padding-right: 1.5rem; }}
[data-testid="stHeader"] {{
    background: transparent !important;
    pointer-events: none !important;
}}
[data-testid="stToolbar"] {{
    right: 1rem;
    pointer-events: auto !important;
}}
[data-testid="stToolbar"] button, [data-testid="stToolbar"] svg {{
    color: var(--text) !important;
    fill: currentColor !important;
}}
h1,h2,h3,h4 {{ font-family: var(--font-heading) !important; color: var(--text) !important; }}
p, li, label {{ color: var(--muted); font-family: var(--font-body); line-height: {theme['line_height']}; }}
:where([data-testid="stMarkdownContainer"]) p, :where([data-testid="stMarkdownContainer"]) li {{
    color: var(--muted);
}}
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4,
[data-testid="stMarkdownContainer"] strong,
[data-testid="stMarkdownContainer"] b {{
    color: var(--text) !important;
}}
[data-testid="stAlert"] p {{ color: var(--text) !important; }}
a {{ color: var(--blue) !important; text-decoration: none; font-weight: 500; }}
a:hover {{ color: {theme['link_hover']} !important; }}
.stMarkdown code, code {{
    background: {theme['code_bg']} !important;
    color: {theme['code_text']} !important;
    padding: 2px 6px;
    border-radius: 6px;
    font-size: 0.85em;
}}
hr {{ border-color: var(--line) !important; }}
section[data-testid="stSidebar"] {{ background: {theme['sidebar_bg']}; }}
div[data-testid="stCheckbox"], div[data-testid="stToggle"] {{
    position: relative;
    z-index: 10;
    display: flex;
    justify-content: flex-end;
}}
div[data-testid="stCheckbox"] label[data-baseweb="checkbox"],
div[data-testid="stToggle"] label[data-baseweb="checkbox"] {{
    background: {theme['metric_bg']} !important;
    border: 1px solid var(--line) !important;
    border-radius: 999px !important;
    padding: 6px 14px !important;
    box-shadow: {theme['panel_shadow']};
}}
html body .stApp div[data-testid="stCheckbox"] label[data-baseweb="checkbox"] > div:not(:has(p)),
html body .stApp div[data-testid="stToggle"] label[data-baseweb="checkbox"] > div:not(:has(p)),
html body .stApp label[data-baseweb="checkbox"] > div:not(:has(p)) {{
    background: {theme['toggle_track']} !important;
    background-color: {theme['toggle_track']} !important;
    border: 1.5px solid {theme['toggle_border']} !important;
    box-shadow: inset 0 1px 2px rgba(0,0,0,.22) !important;
}}
html body .stApp div[data-testid="stCheckbox"] label[data-baseweb="checkbox"] > div:not(:has(p)) > *,
html body .stApp div[data-testid="stToggle"] label[data-baseweb="checkbox"] > div:not(:has(p)) > *,
html body .stApp label[data-baseweb="checkbox"] > div:not(:has(p)) > * {{
    background: {theme['toggle_thumb']} !important;
    background-color: {theme['toggle_thumb']} !important;
    box-shadow: 0 1px 4px rgba(15,23,42,.42) !important;
}}
html body .stApp label[data-baseweb="checkbox"] > div:has(p) {{
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}}
div[data-testid="stCheckbox"] label p, div[data-testid="stToggle"] label p {{
    color: var(--text) !important;
    font-family: var(--font-body) !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
}}
div[data-testid="stCaptionContainer"] p {{ color: var(--muted-2) !important; }}
.top-nav {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
    flex-wrap: wrap;
    padding: .25rem 0;
}}
.brand-mark {{
    font-family: var(--font-heading);
    font-weight: 700;
    font-size: 1.2rem;
    color: var(--text);
    animation: fadeUp .45s cubic-bezier(.16,1,.3,1) both;
}}
.nav-links {{
    display: flex;
    gap: .55rem;
    flex-wrap: wrap;
    font-size: .88rem;
}}
.nav-links a {{
    position: relative;
    display: inline-block;
    padding: 5px 11px;
    border-radius: 999px;
    transition: color .24s ease, background .24s ease, transform .24s cubic-bezier(.16,1,.3,1);
    animation: fadeUp .5s cubic-bezier(.16,1,.3,1) both;
}}
.nav-links a:nth-child(1) {{ animation-delay: .04s; }}
.nav-links a:nth-child(2) {{ animation-delay: .08s; }}
.nav-links a:nth-child(3) {{ animation-delay: .12s; }}
.nav-links a:nth-child(4) {{ animation-delay: .16s; }}
.nav-links a:nth-child(5) {{ animation-delay: .20s; }}
.nav-links a:nth-child(6) {{ animation-delay: .24s; }}
.nav-links a::after {{
    content: "";
    position: absolute;
    left: 11px;
    right: 11px;
    bottom: 2px;
    height: 2px;
    border-radius: 999px;
    background: {theme['hero_gradient']};
    transform: scaleX(0);
    transform-origin: center;
    transition: transform .26s cubic-bezier(.16,1,.3,1);
}}
.nav-links a:hover {{
    transform: translateY(-2px);
    background: {theme['eyebrow_bg']};
}}
.nav-links a:hover::after {{
    transform: scaleX(1);
}}
.nav-divider {{
    border-bottom: 1px solid var(--line);
    margin: .35rem 0 .85rem 0;
}}
div.stButton > button, div.stDownloadButton > button, div[data-testid="stFormSubmitButton"] > button, div[data-testid="stLinkButton"] a {{
    border: 1px solid {theme['btn_border']};
    border-radius: 12px;
    background: {theme['btn_bg']};
    color: #ffffff !important;
    font-family: var(--font-body);
    font-weight: 700;
    padding: .62rem 1.15rem;
    transition: .2s ease;
}}
div.stButton > button:hover, div.stDownloadButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover, div[data-testid="stLinkButton"] a:hover {{
    border-color: {theme['btn_hover_border']}; transform: translateY(-2px);
    color: #ffffff !important;
}}
div.stButton > button p, div.stDownloadButton > button p, div[data-testid="stFormSubmitButton"] > button p, div[data-testid="stLinkButton"] a p {{
    color: #ffffff !important;
    white-space: nowrap !important;
}}
div.stDownloadButton > button {{
    white-space: nowrap !important;
}}
@keyframes fadeUp {{
    from {{ opacity: 0; transform: translateY(24px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}
@keyframes floatSlow {{
    0%, 100% {{ transform: translateY(0px); }}
    50% {{ transform: translateY(-10px); }}
}}
@keyframes gradientFlow {{
    0% {{ background-position: 0% 50%; }}
    50% {{ background-position: 100% 50%; }}
    100% {{ background-position: 0% 50%; }}
}}
@keyframes pulseDot {{
    0% {{ box-shadow: 0 0 0 0 rgba(155,123,255,.75); transform: scale(1); }}
    70% {{ box-shadow: 0 0 0 8px rgba(155,123,255,0); transform: scale(1.1); }}
    100% {{ box-shadow: 0 0 0 0 rgba(155,123,255,0); transform: scale(1); }}
}}
@keyframes dialogPopIn {{
    from {{ opacity: 0; transform: scale(0.92) translateY(18px); }}
    to {{ opacity: 1; transform: scale(1) translateY(0); }}
}}
@keyframes scrollReveal {{
    from {{ opacity: 0.45; transform: translateY(18px) scale(0.99); }}
    to {{ opacity: 1; transform: translateY(0) scale(1); }}
}}
.hero {{
    padding: 2.6rem 0 2rem 0;
}}
.eyebrow {{
    display: inline-flex; align-items: center; gap: 8px;
    padding: 7px 14px; border-radius: 999px;
    border: 1px solid {theme['eyebrow_border']}; color: {theme['eyebrow_text']};
    background: {theme['eyebrow_bg']}; font-size: .82rem; font-weight: 600; letter-spacing: .04em;
    animation: fadeUp .55s cubic-bezier(.16,1,.3,1) both;
}}
.status-dot {{
    width: 8px; height: 8px; border-radius: 50%;
    background: {theme['accent']};
    display: inline-block;
    animation: pulseDot 2s infinite;
}}
.hero-title {{
    font-family: var(--font-heading); font-size: {theme['hero_title_size']};
    font-weight: 700; line-height: 1.05; letter-spacing: {theme['heading_tracking']};
    color: var(--text); margin: 1.1rem 0 .8rem 0;
    animation: fadeUp .65s .08s cubic-bezier(.16,1,.3,1) both;
}}
.gradient-text {{
    background: {theme['hero_gradient']};
    background-size: 240% auto;
    -webkit-background-clip: text; background-clip: text; color: transparent;
    animation: gradientFlow 4.5s ease infinite;
}}
.hero-role {{
    font-family: var(--font-heading);
    font-size: {theme['hero_role_size']};
    color: var(--text-soft);
    font-weight: 600;
    animation: fadeUp .65s .12s cubic-bezier(.16,1,.3,1) both;
}}
.hero-copy {{
    max-width: 720px; color: var(--muted); font-size: {theme['hero_copy_size']};
    line-height: 1.78; animation: fadeUp .7s .18s cubic-bezier(.16,1,.3,1) both;
}}
.hero-location {{ color: var(--muted-2); font-size: .9rem; animation: fadeUp .7s .22s cubic-bezier(.16,1,.3,1) both; }}
a.cta-link-btn,
a.cta-link-btn:link,
a.cta-link-btn:visited,
a.cta-link-btn:hover,
a.cta-link-btn:active {{
    display: inline-block;
    width: 100%;
    text-align: center;
    box-sizing: border-box;
    background: {theme['btn_bg']};
    border: 1px solid {theme['btn_border']};
    color: #ffffff !important;
    padding: 11px 17px;
    border-radius: 12px;
    font-weight: 700;
    font-size: .92rem;
    white-space: nowrap;
    text-decoration: none !important;
    transition: .2s ease;
}}
a.cta-link-btn:hover {{
    border-color: {theme['btn_hover_border']};
    transform: translateY(-2px);
}}
.section-kicker {{ color: var(--accent-kicker); font-size: .78rem; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; }}
.section-title {{
    font-family: var(--font-heading);
    color: var(--text);
    font-size: {theme['section_title_size']};
    font-weight: 700;
    letter-spacing: {theme['section_tracking']};
    margin: .3rem 0 1.25rem 0;
}}
.panel {{
    background: {theme['panel_bg']};
    border: 1px solid var(--line); border-radius: 20px; padding: 1.35rem;
    height: 100%; box-shadow: {theme['panel_shadow']};
    transition: transform .25s ease, border-color .25s ease;
}}
.panel:hover {{ transform: translateY(-2px); border-color: rgba(155,123,255,.32); }}
.panel-lead {{ color: var(--text-soft); line-height: 1.85; }}
.panel-emphasis {{ color: var(--text); font-weight: 700; }}
[data-testid="stHorizontalBlock"]:has([class*="st-key-project_card_wrap_"]),
[data-testid="stHorizontalBlock"]:has([class*="st-key-cert_card_wrap_"]) {{
    align-items: stretch !important;
}}
[data-testid="stColumn"]:has([class*="st-key-project_card_wrap_"]),
[data-testid="stColumn"]:has([class*="st-key-cert_card_wrap_"]) {{
    display: flex !important;
    flex-direction: column !important;
}}
[data-testid="stColumn"]:has([class*="st-key-project_card_wrap_"]) > div,
[class*="st-key-project_card_wrap_"],
[class*="st-key-project_card_wrap_"] > div[data-testid="stVerticalBlock"],
[class*="st-key-project_card_wrap_"] [data-testid="stMarkdown"],
[class*="st-key-project_card_wrap_"] [data-testid="stMarkdownContainer"],
[data-testid="stColumn"]:has([class*="st-key-cert_card_wrap_"]) > div,
[class*="st-key-cert_card_wrap_"],
[class*="st-key-cert_card_wrap_"] > div[data-testid="stVerticalBlock"],
[class*="st-key-cert_card_wrap_"] [data-testid="stMarkdown"],
[class*="st-key-cert_card_wrap_"] [data-testid="stMarkdownContainer"] {{
    height: 100% !important;
    width: 100% !important;
    display: flex !important;
    flex-direction: column !important;
    flex: 1 1 auto !important;
}}
[class*="st-key-project_card_wrap_"],
[class*="st-key-cert_card_wrap_"] {{
    position: relative !important;
    animation: fadeUp .6s cubic-bezier(.16,1,.3,1) both;
}}
[class*="st-key-project_card_wrap_"] [data-testid="stVerticalBlock"],
[class*="st-key-cert_card_wrap_"] [data-testid="stVerticalBlock"] {{
    position: relative !important;
}}
[class*="st-key-open_project_"],
[class*="st-key-open_cert_"] {{
    position: absolute !important;
    inset: 0 !important;
    z-index: 5 !important;
    opacity: 0 !important;
    margin: 0 !important;
    width: 100% !important;
    height: 100% !important;
}}
[class*="st-key-open_project_"] > div,
[class*="st-key-open_project_"] [data-testid="stButton"],
[class*="st-key-open_project_"] button,
[class*="st-key-open_cert_"] > div,
[class*="st-key-open_cert_"] [data-testid="stButton"],
[class*="st-key-open_cert_"] button {{
    width: 100% !important;
    height: 100% !important;
    min-height: 100% !important;
    cursor: pointer !important;
    padding: 0 !important;
    margin: 0 !important;
}}
.project-card,
.cert-card {{
    position: relative;
    overflow: hidden;
    background: {theme['card_bg']};
    border: 1px solid var(--line); border-radius: 18px; padding: 1.4rem;
    min-height: 365px; height: 100%;
    transition: transform .28s cubic-bezier(.16,1,.3,1), border-color .28s ease, box-shadow .28s ease;
    display: flex; flex-direction: column; justify-content: space-between;
    box-shadow: {theme['panel_shadow']};
    box-sizing: border-box;
    cursor: pointer;
}}
.cert-card {{
    min-height: 295px;
}}
.cert-card .project-title {{
    min-height: 2.65em;
}}
.cert-card .project-desc {{
    margin-bottom: .9rem;
}}
.project-card::before,
.cert-card::before {{
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: {theme['hero_gradient']};
    transform: scaleX(0);
    transform-origin: left;
    transition: transform .32s cubic-bezier(.16,1,.3,1);
}}
[class*="st-key-project_card_wrap_"]:hover .project-card::before,
.project-card:hover::before,
[class*="st-key-cert_card_wrap_"]:hover .cert-card::before,
.cert-card:hover::before {{
    transform: scaleX(1);
}}
[class*="st-key-project_card_wrap_"]:hover .project-card,
.project-card:hover,
[class*="st-key-cert_card_wrap_"]:hover .cert-card,
.cert-card:hover {{
    border-color: {theme['accent']};
    transform: translateY(-7px);
    box-shadow: {theme['card_hover_shadow']};
}}
.project-type {{ color: var(--accent-kicker); font-size: .75rem; text-transform: uppercase; letter-spacing: .12em; font-weight: 700; line-height: 1.3; }}
.project-title {{
    font-family: var(--font-heading);
    color: var(--text);
    font-weight: 700;
    font-size: {theme['card_title_size']};
    line-height: 1.32;
    margin: .55rem 0 .65rem 0;
}}
.project-desc {{
    color: var(--muted);
    line-height: 1.62;
    font-size: {theme['card_copy_size']};
    margin: 0 0 1rem 0;
}}
.project-tags {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
}}
.project-open-hint {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: .95rem;
    padding-top: .75rem;
    border-top: 1px solid var(--line);
    color: var(--accent-kicker);
    font-size: .8rem;
    font-weight: 700;
    letter-spacing: .02em;
}}
.project-open-arrow {{
    display: inline-block;
    transition: transform .22s ease;
}}
[class*="st-key-project_card_wrap_"]:hover .project-open-arrow,
[class*="st-key-cert_card_wrap_"]:hover .project-open-arrow {{
    transform: translateX(4px);
}}
.tag {{
    display: inline-block; font-size: .75rem; color: {theme['tag_text']};
    background: {theme['tag_bg']}; border: 1px solid {theme['tag_border']};
    padding: 5px 9px; border-radius: 999px; font-weight: 600; line-height: 1.2;
}}
.skill-group-label {{ color: var(--text); font-weight: 700; margin: .8rem 0 .25rem; }}
.skill-chip {{
    display: inline-block; margin: 5px 5px 5px 0; padding: 8px 12px;
    border-radius: 10px; background: {theme['chip_bg']}; border: 1px solid var(--line);
    color: {theme['chip_text']}; font-size: .88rem; font-weight: 500;
    transition: transform .18s ease, border-color .18s ease;
}}
.skill-chip:hover {{ transform: translateY(-2px); border-color: var(--accent); }}
.timeline-item {{ border-left: 2px solid {theme['timeline_line']}; padding: 0 0 1.2rem 1.15rem; margin-left: .35rem; }}
.timeline-item:last-child {{ padding-bottom: 0; }}
.timeline-subtitle {{ color: var(--text-soft); font-weight: 600; margin: .2rem 0; }}
.muted {{ color: var(--muted); }}
[data-testid="stHorizontalBlock"]:has(.metric) {{
    align-items: stretch !important;
}}
[data-testid="stColumn"]:has(.metric) {{
    display: flex !important;
    flex-direction: column !important;
}}
[data-testid="stColumn"]:has(.metric) > div,
[data-testid="stColumn"]:has(.metric) [data-testid="stVerticalBlock"],
[data-testid="stColumn"]:has(.metric) [data-testid="stMarkdown"],
[data-testid="stColumn"]:has(.metric) [data-testid="stMarkdownContainer"] {{
    height: 100% !important;
    width: 100% !important;
    display: flex !important;
    flex-direction: column !important;
    flex: 1 1 auto !important;
}}
.metric {{
    background: {theme['metric_bg']}; border: 1px solid var(--line);
    border-radius: 15px; padding: 1rem .75rem; text-align: center;
    height: 100%; min-height: 92px;
    display: flex; flex-direction: column; justify-content: center; gap: .2rem;
    box-shadow: {theme['panel_shadow']};
    transition: transform .22s ease, border-color .22s ease;
    animation: fadeUp .65s .2s cubic-bezier(.16,1,.3,1) both;
    box-sizing: border-box;
}}
.metric:hover {{ transform: translateY(-3px); border-color: var(--accent); }}
.metric strong {{ display: block; font-family: var(--font-heading); color: var(--text); font-size: clamp(1rem, 1.3vw, 1.24rem); line-height: 1.2; }}
.metric span {{ color: var(--muted); font-size: .78rem; }}
.avatar-fallback {{
    margin: 2.2rem auto 0 auto; max-width: 310px; aspect-ratio: 1/1;
    border-radius: 28px; border: 1px solid {theme['avatar_border']};
    background: {theme['avatar_bg']};
    display: flex; align-items: center; justify-content: center;
    box-shadow: {theme['avatar_shadow']};
    animation: floatSlow 4.2s ease-in-out infinite;
}}
[class*="st-key-hero_photo_box"] [data-testid="stImage"] {{
    margin: 1.8rem auto 0 auto;
    max-width: 340px;
    animation: floatSlow 4.2s ease-in-out infinite;
}}
[class*="st-key-hero_photo_box"] [data-testid="stImage"] img {{
    border-radius: 28px !important;
    border: 1.5px solid {theme['avatar_border']} !important;
    box-shadow: {theme['avatar_shadow']} !important;
    object-fit: cover;
}}
[data-testid="stDialog"] > div {{
    justify-content: center !important;
}}
[data-testid="stDialog"] > div > div,
[data-testid="stDialog"] [aria-modal="true"] {{
    width: min(1100px, 94vw) !important;
    max-width: 94vw !important;
    margin: 1.25rem auto !important;
    background: {theme['dialog_bg']} !important;
    border: 1px solid var(--line) !important;
    border-radius: 22px !important;
    box-shadow: {theme['dialog_shadow']} !important;
    animation: dialogPopIn .28s cubic-bezier(.16,1,.3,1) both;
}}
[data-testid="stDialog"] [role="dialog"] {{
    background: {theme['dialog_bg']} !important;
    border-radius: 22px !important;
}}
[data-testid="stDialog"] > div > div [role="dialog"] {{
    width: 100% !important;
    max-width: 100% !important;
    margin: 0 !important;
    border: none !important;
    box-shadow: none !important;
    animation: none !important;
}}
[data-testid="stDialog"] [role="dialog"] h1,
[data-testid="stDialog"] [role="dialog"] h2,
[data-testid="stDialog"] [role="dialog"] h3,
[data-testid="stDialog"] [role="dialog"] h4,
[data-testid="stDialog"] [role="dialog"] button[aria-label="Close"] {{
    color: var(--text) !important;
}}
.dialog-kicker {{
    color: var(--accent-kicker);
    font-size: .76rem;
    font-weight: 700;
    letter-spacing: .14em;
    text-transform: uppercase;
    margin-bottom: .35rem;
}}
.dialog-metric-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: .75rem;
    margin: .9rem 0 1.1rem 0;
}}
.dialog-metric {{
    background: {theme['metric_bg']};
    border: 1px solid var(--line);
    border-radius: 13px;
    padding: .75rem .9rem;
}}
.dialog-metric strong {{
    display: block;
    font-family: var(--font-heading);
    color: var(--text);
    font-size: 1.05rem;
}}
.dialog-metric span {{
    color: var(--muted-2);
    font-size: .76rem;
}}
.results-placeholder {{
    background: {theme['results_box_bg']};
    border: 1.5px dashed {theme['eyebrow_border']};
    border-radius: 16px;
    padding: 1.25rem;
    text-align: center;
    color: var(--muted);
    margin-top: .5rem;
}}
.result-img-caption,
[data-testid="stImageCaption"] {{
    font-family: var(--font-heading) !important;
    font-size: 1.05rem !important;
    font-weight: 700 !important;
    color: {theme['caption_color']} !important;
    text-align: center !important;
    margin: .45rem 0 .9rem 0 !important;
    letter-spacing: -.01em;
}}
.legend-box {{
    background: {theme['panel_bg']};
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 1.15rem 1.2rem;
    box-shadow: {theme['panel_shadow']};
}}
.legend-heading {{
    font-family: var(--font-heading);
    color: var(--text);
    font-size: .95rem;
    font-weight: 700;
    margin: 0 0 .2rem 0;
}}
.legend-subnote {{
    color: var(--muted-2);
    font-size: .76rem;
    margin: 0 0 .75rem 0;
    line-height: 1.4;
}}
.legend-row {{
    margin-bottom: .62rem;
}}
.legend-row:last-child {{
    margin-bottom: 0;
}}
.legend-row-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: .86rem;
    margin-bottom: .22rem;
}}
.legend-label {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: var(--text-soft);
    font-weight: 600;
}}
.legend-swatch {{
    width: 11px;
    height: 11px;
    border-radius: 3px;
    display: inline-block;
    flex-shrink: 0;
}}
.legend-pct {{
    font-family: var(--font-heading);
    color: var(--text);
    font-weight: 700;
}}
.legend-bar-track {{
    width: 100%;
    height: 5px;
    border-radius: 999px;
    background: var(--line);
    overflow: hidden;
}}
.legend-bar-fill {{
    height: 100%;
    border-radius: 999px;
}}
.legend-divider {{
    border: none;
    border-top: 1px solid var(--line);
    margin: .95rem 0;
}}
.avatar-initials {{
    font-family: var(--font-heading); font-size: 5rem; font-weight: 700;
    background: {theme['avatar_gradient']};
    -webkit-background-clip: text; background-clip: text; color: transparent;
}}
.avatar-caption {{ text-align: center; color: var(--muted-2); font-size: .8rem; margin-top: .7rem; }}
.footer {{ border-top: 1px solid var(--line); margin-top: 3rem; padding-top: 1.5rem; color: var(--muted-2); font-size: .85rem; }}
div[data-testid="stForm"] {{
    background: {theme['form_bg']}; border: 1px solid var(--line);
    border-radius: 16px; padding: 1rem; box-shadow: {theme['panel_shadow']};
}}
.stTextInput label p, .stTextArea label p {{ color: var(--text-soft) !important; font-weight: 600; }}
.stTextInput input, .stTextArea textarea {{
    background: {theme['input_bg']} !important;
    color: {theme['input_text']} !important;
    border: 1px solid {theme['input_border']} !important;
    font-family: var(--font-body) !important;
}}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {{
    color: {theme['input_placeholder']} !important;
}}
@media (max-width: 768px) {{
    .block-container {{ padding-top: 2.9rem !important; padding-bottom: 2.5rem !important; padding-left: 1rem !important; padding-right: 1rem !important; }}
    .top-nav {{ gap: .5rem; }}
    .nav-links {{ gap: .3rem; font-size: .82rem; }}
    .nav-links a {{ padding: 4px 8px; }}
    div[data-testid="stCheckbox"], div[data-testid="stToggle"] {{ justify-content: flex-start; }}
    .hero {{ padding: 1.25rem 0 1.25rem 0; }}
    .eyebrow {{ font-size: .74rem; padding: 6px 11px; }}
    .section-title {{ font-size: 1.65rem; }}
    .panel {{ padding: 1.1rem !important; border-radius: 16px; }}
    .project-card, .cert-card {{ min-height: auto !important; padding: 1.15rem !important; }}
    .cert-card .project-title {{ min-height: auto; }}
    .metric {{ min-height: auto; padding: .85rem .9rem; }}
    .skill-chip {{ padding: 6px 10px; font-size: .83rem; margin: 4px 4px 4px 0; }}
    [data-testid="stHorizontalBlock"]:has([class*="st-key-hero_photo_box"]),
    [data-testid="stHorizontalBlock"]:has(.avatar-fallback) {{
        display: flex !important;
        flex-direction: column !important;
    }}
    [data-testid="stColumn"]:has([class*="st-key-hero_photo_box"]),
    [data-testid="stColumn"]:has(.avatar-fallback) {{
        order: -1 !important;
        width: 100% !important;
        flex: 1 1 100% !important;
    }}
    [class*="st-key-hero_photo_box"] [data-testid="stElementContainer"],
    [class*="st-key-hero_photo_box"] [data-testid="stImage"],
    .avatar-fallback {{
        max-width: 220px !important;
        margin: .5rem auto .35rem auto !important;
        display: flex !important;
        justify-content: center !important;
    }}
    [data-testid="stDialog"] > div > div,
    [data-testid="stDialog"] [aria-modal="true"],
    [data-testid="stDialog"] [role="dialog"] {{
        width: 96vw !important;
        max-width: 96vw !important;
        border-radius: 16px !important;
    }}
    .dialog-metric-grid {{ grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: .55rem; }}
    .result-img-caption, [data-testid="stImageCaption"] {{ font-size: .94rem !important; }}
    .legend-box {{ padding: 1rem; }}
}}
@media (max-width: 480px) {{
    .block-container {{ padding-left: .85rem !important; padding-right: .85rem !important; }}
    .nav-links {{ font-size: .78rem; }}
    .section-title {{ font-size: 1.48rem; }}
    .footer {{ margin-top: 2rem; font-size: .8rem; }}
}}
@media (hover: none) {{
    [class*="st-key-project_card_wrap_"]:hover .project-card,
    .project-card:hover,
    [class*="st-key-cert_card_wrap_"]:hover .cert-card,
    .cert-card:hover,
    .panel:hover,
    .metric:hover,
    .skill-chip:hover {{
        transform: none;
    }}
    [class*="st-key-project_card_wrap_"]:active .project-card,
    [class*="st-key-cert_card_wrap_"]:active .cert-card {{
        transform: scale(0.99);
    }}
}}
@supports (animation-timeline: view()) {{
    .panel, [class*="st-key-project_card_wrap_"], [class*="st-key-cert_card_wrap_"] {{
        animation: scrollReveal linear both;
        animation-timeline: view();
        animation-range: entry 0% cover 18%;
    }}
}}
</style>
""", unsafe_allow_html=True)

def section_heading(kicker, title, subtitle=None):
    st.markdown(
        f'<div class="section-kicker">{html.escape(kicker)}</div>'
        f'<div class="section-title">{html.escape(title)}</div>',
        unsafe_allow_html=True
    )
    if subtitle:
        st.markdown(f'<p style="margin-top:-.7rem;margin-bottom:1.2rem">{html.escape(subtitle)}</p>',
                    unsafe_allow_html=True)

def tags(items):
    return "".join(f'<span class="tag">{html.escape(x)}</span>' for x in items)

def card_html(category, title, description, tech, hint_text, card_cls="project-card"):
    tags_block = f'<div class="project-tags">{tags(tech)}</div>' if tech else ""
    return (
        f'<div class="{card_cls}">'
        f'<div><div class="project-type">{html.escape(category)}</div>'
        f'<div class="project-title">{html.escape(title)}</div>'
        f'<p class="project-desc">{html.escape(description)}</p></div>'
        f'<div>{tags_block}'
        f'<div class="project-open-hint"><span>{html.escape(hint_text)}</span><span class="project-open-arrow">→</span></div></div>'
        f'</div>'
    )

def project_card_html(category, title, description, tech):
    return card_html(category, title, description, tech, "View details & results", "project-card")

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}

def get_project_images(results_dir):
    folder = Path(results_dir)
    if not folder.exists():
        return []
    return sorted(
        [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS],
        key=lambda p: p.name.lower(),
    )

ACRONYMS = {
    "ai": "AI", "dqn": "DQN", "ddqn": "DDQN", "lstm": "LSTM",
    "sst": "SST", "enso": "ENSO", "iod": "IOD", "pdf": "PDF",
    "kmeans": "K-Means", "rl": "RL", "nit": "NIT", "asbm": "ASBM",
    "it": "IT", "ieee": "IEEE", "cutm": "CUTM", "iit": "IIT",
    "once": "ONCE", "geeksforgeeks": "GeeksforGeeks", "techspark": "TechSpark",
}

def format_caption(img_path):
    words = img_path.stem.lstrip("0123456789_- ").replace("_", " ").replace("-", " ").split()
    return " ".join(ACRONYMS.get(w.lower(), w.capitalize()) for w in words)

def render_image_item(col, img_path):
    with col:
        caption = format_caption(img_path)
        st.image(str(img_path), width="stretch")
        st.markdown(f'<div class="result-img-caption">{html.escape(caption)}</div>', unsafe_allow_html=True)

def render_gallery(img_list):
    for i in range(0, len(img_list), 2):
        chunk = img_list[i:i + 2]
        if len(chunk) == 2:
            img_cols = st.columns(2, gap="medium")
            for col, img_path in zip(img_cols, chunk):
                render_image_item(col, img_path)
        elif len(img_list) == 1:
            _, center_col, _ = st.columns([0.12, 1.76, 0.12], gap="medium")
            render_image_item(center_col, chunk[0])
        else:
            _, center_col, _ = st.columns([0.48, 1.04, 0.48], gap="medium")
            render_image_item(center_col, chunk[0])

def render_legend(summary_sections):
    parts = []
    for s_idx, sec in enumerate(summary_sections):
        if s_idx > 0:
            parts.append('<hr class="legend-divider">')
        sub = f'<div class="legend-subnote">{html.escape(sec["note"])}</div>' if sec.get("note") else ""
        rows_html = []
        for item in sec["items"]:
            label, val, color = item[:3]
            bar_pct = item[3] if len(item) > 3 else (float(val.rstrip("%")) if val.endswith("%") else None)
            bar_html = (
                f'<div class="legend-bar-track"><div class="legend-bar-fill" style="width:{bar_pct}%;background:{color};"></div></div>'
                if bar_pct is not None else ""
            )
            rows_html.append(
                f'<div class="legend-row">'
                f'<div class="legend-row-top">'
                f'<span class="legend-label"><span class="legend-swatch" style="background:{color};"></span>{html.escape(label)}</span>'
                f'<span class="legend-pct">{html.escape(val)}</span>'
                f'</div>'
                f'{bar_html}'
                f'</div>'
            )
        parts.append(f'<div class="legend-heading">{html.escape(sec["title"])}</div>{sub}{"".join(rows_html)}')
    st.markdown(f'<div class="legend-box">{"".join(parts)}</div>', unsafe_allow_html=True)

def render_visuals_block(images, summary, empty_dir, empty_label):
    if images and summary:
        gallery_col, legend_col = st.columns([1.85, 1.15], gap="large")
        with gallery_col:
            render_gallery(images)
        with legend_col:
            render_legend(summary)
    elif images:
        render_gallery(images)
    else:
        st.markdown(
            f'<div class="results-placeholder">'
            f'<strong>No {html.escape(empty_label)} images added yet</strong><br>'
            f'Drop <code>.png</code>, <code>.jpg</code>, or <code>.webp</code> files into '
            f'<code>{html.escape(empty_dir)}</code> and they will automatically appear here.'
            f'</div>',
            unsafe_allow_html=True,
        )

@st.dialog("Project Details", width="large")
def show_project_dialog(proj):
    st.markdown(f'<div class="dialog-kicker">{html.escape(proj["category"])}</div>', unsafe_allow_html=True)
    st.markdown(f"### {proj['title']}")
    st.markdown(proj["full_details"])

    if proj.get("metrics"):
        metric_boxes = "".join(
            f'<div class="dialog-metric"><strong>{html.escape(val)}</strong><span>{html.escape(lbl)}</span></div>'
            for val, lbl in proj["metrics"]
        )
        st.markdown(f'<div class="dialog-metric-grid">{metric_boxes}</div>', unsafe_allow_html=True)

    st.markdown("**Key Highlights**")
    for point in proj.get("highlights", []):
        st.markdown(f"- {point}")

    st.markdown(f'<div class="project-tags" style="margin:.75rem 0 1.1rem">{tags(proj["tech"])}</div>', unsafe_allow_html=True)

    st.markdown("#### Results & Visuals")
    render_visuals_block(
        get_project_images(proj["results_dir"]),
        proj.get("results_summary"),
        proj["results_dir"],
        "result",
    )

@st.dialog("Certification & Recognition", width="large")
def show_certificate_dialog(cert):
    st.markdown(f'<div class="dialog-kicker">{html.escape(cert["issuer"])}</div>', unsafe_allow_html=True)
    st.markdown(f"### {cert['title']}")
    st.markdown(cert["details"])

    if cert.get("highlights"):
        st.markdown("**Key Topics & Recognition**")
        for point in cert["highlights"]:
            st.markdown(f"- {point}")

    if cert.get("tags"):
        st.markdown(f'<div class="project-tags" style="margin:.75rem 0 1.1rem">{tags(cert["tags"])}</div>', unsafe_allow_html=True)

    st.markdown("#### Certificate Preview")
    render_visuals_block(
        get_project_images(cert["cert_dir"]),
        cert.get("summary"),
        cert["cert_dir"],
        "certificate",
    )

# --------------------------- Hero ---------------------------
left, right = st.columns([1.55, 1], gap="large")
with left:
    st.markdown(f"""
    <div class="hero">
      <span class="eyebrow"><span class="status-dot"></span>OPEN TO LEARNING &amp; OPPORTUNITIES</span>
      <div class="hero-title">Hi, I'm <span class="gradient-text">{NAME}</span>.</div>
      <div class="hero-role">
        {ROLE}
      </div>
      <p class="hero-copy">
        Final-year Computer Science student specializing in Data Analytics and Machine Learning,
        with hands-on experience in Python, SQL, and AI-driven projects. Passionate about
        uncovering insights, building predictive solutions, and supporting strategic decision-making.
      </p>
      <p class="hero-location">⌖ {LOCATION}</p>
    </div>
    """, unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1.15, 0.95, 0.9], vertical_alignment="center")
    with c1:
        st.markdown('<a href="#projects" class="cta-link-btn">Explore Projects ↘</a>', unsafe_allow_html=True)
    with c2:
        if RESUME_PATH.exists():
            st.download_button("Download CV", RESUME_PATH.read_bytes(),
                               file_name="Rishu_Raja_Resume.pdf", mime="application/pdf",
                               use_container_width=True)
        else:
            st.caption("Add your resume at `assets/resume.pdf`")
    with c3:
        linkedin_href = html.escape(LINKEDIN_URL) if LINKEDIN_URL else "#contact"
        linkedin_target = ' target="_blank"' if LINKEDIN_URL else ""
        st.markdown(f'<a href="{linkedin_href}"{linkedin_target} class="cta-link-btn">LinkedIn ↗</a>', unsafe_allow_html=True)

with right:
    if PROFILE_PATH.exists():
        with st.container(key="hero_photo_box"):
            st.image(str(PROFILE_PATH), width="stretch")
    else:
        st.markdown("""
        <div class="avatar-fallback">
          <div class="avatar-initials">RR</div>
        </div>
        <p class="avatar-caption">
        Add your photo as <code>assets/profile.jpg</code></p>
        """, unsafe_allow_html=True)

# --------------------------- Quick highlights ---------------------------
st.write("")
metrics_data = [
    ("B.Tech CSE", "Data Analytics & ML"),
    ("Centurion University", "Bhubaneswar · CGPA 9.20"),
    ("IIT", "Bhubaneswar internship"),
    ("ONCE 2026", "Conference presentation"),
    ("Python", "Analytics & AI projects"),
]
metric_cols = st.columns(len(metrics_data), gap="medium")
for col, (big, small) in zip(metric_cols, metrics_data):
    with col:
        st.markdown(f'<div class="metric"><strong>{big}</strong><span>{small}</span></div>',
                    unsafe_allow_html=True)

# --------------------------- About ---------------------------
st.markdown('<div id="about"></div>', unsafe_allow_html=True)
st.write("")
section_heading("A LITTLE ABOUT ME", "Curious mind. Data-driven approach.")
a1, a2 = st.columns([1.35, 1], gap="large")
with a1:
    st.markdown("""
    <div class="panel">
    <p class="panel-lead">
    I'm a final-year Computer Science and Engineering student at
    <b class="panel-emphasis">Centurion University of Technology and Management (CUTM), Bhubaneswar</b>,
    specializing in Data Analytics and Machine Learning. I currently hold a CGPA of 9.20
    through the sixth semester.
    </p>
    <p style="line-height:1.9">
    My interests include exploring datasets, developing machine learning models,
    building AI-powered tools, and translating technical ideas into practical solutions.
    Through academic and internship projects, I've gained hands-on experience with Python,
    SQL, data preprocessing, feature engineering, model evaluation, and AI-driven application development.
    </p>
    <p style="line-height:1.9;margin-bottom:0">
    I value continuous learning, teamwork, and solving problems through experimentation.
    </p>
    </div>
    """, unsafe_allow_html=True)
with a2:
    st.markdown("""
    <div class="panel">
      <div class="section-kicker">CURRENT FOCUS</div>
      <h3 style="margin-top:.4rem">What I'm exploring</h3>
      <p>01 · Machine Learning & Deep Learning</p>
      <p>02 · Data Analytics & Visualization</p>
      <p>03 · Generative AI & LLM applications</p>
      <p>04 · Cloud computing & intelligent systems</p>
      <hr>
      <p style="font-size:.88rem">Outside tech: badminton, fitness, and exploring new places.</p>
    </div>
    """, unsafe_allow_html=True)

# --------------------------- Skills ---------------------------
st.markdown('<div id="skills"></div>', unsafe_allow_html=True)
st.write("")
section_heading("MY TOOLKIT", "Skills & technologies", "A snapshot of the tools and concepts I have worked with.")
skill_groups = {
    "Programming Languages": ["Python", "SQL", "Java (Basics)"],
    "Database": ["MySQL", "DBMS"],
    "Data Analysis & Machine Learning": ["Data Cleaning", "Data Preprocessing", "Feature Engineering", "Model Evaluation"],
    "Frameworks & Libraries": ["TensorFlow", "PyTorch", "Scikit-learn", "OpenCV", "NumPy", "Pandas", "Matplotlib"],
    "Tools & Visualization": ["Tableau", "MS Excel", "PowerPoint"],
    "Soft Skills": ["Logical Reasoning", "Communication", "Team Collaboration"],
}
for label, items in skill_groups.items():
    with st.container():
        st.markdown(f'<p class="skill-group-label">{label}</p>'
                    + "".join(f'<span class="skill-chip">{html.escape(x)}</span>' for x in items),
                    unsafe_allow_html=True)

# --------------------------- Projects ---------------------------
st.markdown('<div id="projects"></div>', unsafe_allow_html=True)
st.write("")
section_heading("WHAT I'VE BUILT", "Featured projects", "Click any project card to open its full details and result visuals.")
PROJECTS = [
    {
        "category": "Deep Learning · Computer Vision",
        "title": "Disaster Damage Segmentation Using Satellite Imagery",
        "description": "Developed a deep learning semantic segmentation model to identify disaster-affected regions from Sentinel satellite imagery using preprocessing and pixel-level segmentation. Achieved IoU 0.60, Dice Coefficient 0.75, and ROC-AUC 0.98.",
        "full_details": "Developed a deep learning-based semantic segmentation model to identify disaster-affected regions from Sentinel satellite imagery using image preprocessing and pixel-level segmentation techniques for rapid damage assessment and response.",
        "metrics": [("0.60", "IoU Score"), ("0.75", "Dice Coefficient"), ("0.98", "ROC-AUC")],
        "highlights": [
            "Preprocessed multi-spectral Sentinel satellite tiles for pixel-level segmentation.",
            "Trained and evaluated deep learning segmentation models for disaster-zone masking.",
            "Achieved strong discrimination (ROC-AUC 0.98) for decision-support mapping.",
        ],
        "tech": ["Python", "Deep Learning", "Sentinel Imagery", "Semantic Segmentation", "IoU", "Dice", "ROC-AUC"],
        "results_dir": "assets/projects/1_disaster_damage",
        "results_summary": [
            {
                "title": "Predicted Damage Summary",
                "note": "background → NoDamage for summary",
                "items": [
                    ("No Damage", "85.14%", "#22c55e"),
                    ("Minor Damage", "4.86%", "#eab308"),
                    ("Major Damage", "5.95%", "#f97316"),
                    ("Destroyed", "4.06%", "#ef4444"),
                ],
            },
            {
                "title": "Ground-truth Damage Summary",
                "note": "",
                "items": [
                    ("No Damage", "98.48%", "#22c55e"),
                    ("Minor Damage", "0.00%", "#eab308"),
                    ("Major Damage", "0.00%", "#f97316"),
                    ("Destroyed", "1.52%", "#ef4444"),
                ],
            },
        ],
    },
    {
        "category": "Reinforcement Learning · Cloud Computing",
        "title": "Driven Adaptive Load Balancing for Optimized Resource Allocation in Multi-Cloud Environments",
        "description": "Designed an adaptive load-balancing system using DQN and DDQN for intelligent resource allocation across multi-cloud environments. Achieved faster reward convergence (~-3100), improving workload balancing and reducing operational overhead.",
        "full_details": "Designed an adaptive reinforcement learning load-balancing system using Deep Q-Networks (DQN) and Double DQN (DDQN) for intelligent resource allocation across multi-cloud environments.",
        "metrics": [("DQN & DDQN", "RL Agents"), ("~ -3100", "Reward Convergence"), ("Multi-Cloud", "Target Setup")],
        "highlights": [
            "Modeled dynamic multi-cloud workload scheduling as a reinforcement learning control task.",
            "Compared DQN and DDQN policies to reduce overestimation bias and stabilize training.",
            "Achieved faster reward convergence (~-3100) while reducing operational overhead.",
        ],
        "tech": ["DQN", "DDQN", "Reinforcement Learning", "Multi-Cloud", "Python"],
        "results_dir": "assets/projects/2_adaptive_load_balancing",
        "results_summary": [
            {
                "title": "Policy Legend",
                "note": "Algorithms evaluated across simulation runs",
                "items": [
                    ("DQN Agent", "Blue Curve", "#1f77b4"),
                    ("DDQN Agent", "Orange Curve", "#ff7f0e"),
                    ("Random Policy", "Baseline", "#f59e0b"),
                    ("Round Robin (RR)", "Static Baseline", "#2ca02c"),
                ],
            },
            {
                "title": "Observed Performance Summary",
                "note": "Metrics from training & comparison plots",
                "items": [
                    ("DQN / DDQN Convergence", "~ -3100", "#ff7f0e"),
                    ("DDQN Peak (50 ep)", "-2979", "#38bdf8"),
                    ("DQN Cost Reduction", "~80 → ~63.5", "#22c55e"),
                    ("DQN + LSTM Energy", "~2000 → ~1150", "#22c55e"),
                    ("DQN + LSTM Cost", "~800 → ~620", "#a855f7"),
                ],
            },
        ],
    },
    {
        "category": "Data Analytics · Climate ML",
        "title": "SST Analyzer – Sea Surface Temperature Analysis",
        "description": "Analyzed Bay of Bengal Sea Surface Temperature data (1993–2023) using Python and ML, applying preprocessing, seasonal trend analysis, and K-Means clustering (K=6) to study ENSO and IOD patterns with April–March grouping.",
        "full_details": "Analyzed 30+ years of historical Sea Surface Temperature (SST) data of the Bay of Bengal (1993–2023) using Python and machine learning to uncover seasonal trends and climate anomaly patterns.",
        "metrics": [("1993–2023", "31-Year Dataset"), ("K = 6", "K-Means Clusters"), ("ENSO & IOD", "Climate Indices")],
        "highlights": [
            "Cleaned and preprocessed multi-decade Bay of Bengal SST time-series records.",
            "Applied seasonal trend analysis and K-Means clustering (K=6) to group temperature regimes.",
            "Experimented with April–March grouping to improve separation of ENSO and IOD patterns.",
        ],
        "tech": ["Python", "Pandas", "NumPy", "Matplotlib", "Scikit-learn", "K-Means", "Excel"],
        "results_dir": "assets/projects/3_sst_analyzer",
        "results_summary": [
            {
                "title": "K-Means Cluster Legend (K = 6)",
                "note": "Bay of Bengal annual SST cycles (1993–2023)",
                "items": [
                    ("Cluster 0", "Blue Curve", "#1f77b4"),
                    ("Cluster 1", "Green Curve", "#2ca02c"),
                    ("Cluster 2", "Purple Curve", "#9467bd"),
                    ("Cluster 3", "Pink Curve", "#e377c2"),
                    ("Cluster 4", "Olive Curve", "#bcbd22"),
                    ("Cluster 5", "Cyan Curve", "#17becf"),
                ],
            },
            {
                "title": "Seasonal Grouping Windows",
                "note": "Compared across cluster mapping plots",
                "items": [
                    ("Jan – Dec", "Peak May–Jun", "#38bdf8"),
                    ("Apr – Mar", "Pre-Monsoon Heat", "#f97316"),
                    ("Sep – Aug", "Post-Monsoon Cool", "#22c55e"),
                    ("SST Range", "27.0°C – 31.2°C", "#a855f7"),
                ],
            },
        ],
    },
    {
        "category": "Generative AI · EdTech",
        "title": "GyanSaathi – AI Personalized Learning Assistant",
        "description": "Built an AI-powered learning platform offering personalized explanations, quizzes, smart assessments, learning paths, notes, and coding practice. Integrated Google Gemini API with Streamlit and SQLite for progress tracking.",
        "full_details": "Developed an AI-powered personalized educational assistant that adapts explanations, quizzes, smart assessments, learning paths, notes, and coding practice to each learner's needs.",
        "metrics": [("Gemini API", "LLM Engine"), ("Streamlit", "Interactive UI"), ("SQLite", "Progress Tracking")],
        "highlights": [
            "Integrated Google Gemini API to generate tailored explanations, quizzes, and study notes.",
            "Built structured learning paths, smart assessments, and interactive coding practice.",
            "Persisted student progress and session history in SQLite inside a Streamlit web app.",
        ],
        "tech": ["Python", "Streamlit", "Google Gemini API", "SQLite", "Pandas"],
        "results_dir": "assets/projects/4_gyansaathi",
        "results_summary": [
            {
                "title": "Featured Screens Shown",
                "note": "Core personalized learning workflows",
                "items": [
                    ("Learn a Topic", "Step-by-Step", "#38bdf8"),
                    ("Prompt Engineering Lab", "Prompt Compare", "#a855f7"),
                    ("Visual Learning Studio", "AI Illustrations", "#22c55e"),
                    ("AI Quiz & Assessment", "MCQ & Scoring", "#f97316"),
                ],
            },
            {
                "title": "Platform Modules",
                "note": "Available in the GyanSaathi sidebar",
                "items": [
                    ("Kids Zone & Gamified UI", "Engagement", "#eab308"),
                    ("AI Notes & PDF Assistant", "Study Docs", "#38bdf8"),
                    ("Coding Practice Arena", "Interactive", "#22c55e"),
                    ("Voice & Learning Paths", "Adaptive", "#a855f7"),
                    ("Study Planner & History", "SQLite Tracked", "#64748b"),
                ],
            },
        ],
    },
]

def render_project_slot(col, idx, proj):
    with col:
        with st.container(key=f"project_card_wrap_{idx}"):
            st.markdown(
                project_card_html(proj["category"], proj["title"], proj["description"], proj["tech"]),
                unsafe_allow_html=True,
            )
            if st.button("View details & results", key=f"open_project_{idx}"):
                show_project_dialog(proj)

for idx in range(0, len(PROJECTS), 2):
    row = PROJECTS[idx:idx + 2]
    if len(row) == 2:
        cols = st.columns(2, gap="large")
        for offset, (col, proj) in enumerate(zip(cols, row)):
            render_project_slot(col, idx + offset, proj)
    else:
        _, center_col, _ = st.columns([0.48, 1.04, 0.48], gap="large")
        render_project_slot(center_col, idx, row[0])
    if idx + 2 < len(PROJECTS):
        st.write("")

# --------------------------- Experience ---------------------------
st.markdown('<div id="experience"></div>', unsafe_allow_html=True)
st.write("")
section_heading("WHERE I'VE LEARNED", "Experience & research")
st.markdown("""
<div class="panel">
  <div class="timeline-item">
    <div class="section-kicker">DECEMBER 2025 – JANUARY 2026</div>
    <h3 style="margin:.2rem 0">Machine Learning Intern · IIT Bhubaneswar</h3>
    <p class="timeline-subtitle">SST Analyzer with Streamlit UI</p>
    <p style="margin:.2rem 0 .5rem">Developed a Streamlit-based sentiment analysis application using Python for real-time text analysis and visualization.</p>
    <p style="margin:.2rem 0 .5rem">Successfully presented the project at the ONCE 2026 Conference, NIT Rourkela.</p>
  </div>
</div>
""", unsafe_allow_html=True)

# --------------------------- Certifications ---------------------------
st.markdown('<div id="certifications"></div>', unsafe_allow_html=True)
st.write("")
st.write("")
section_heading("CONTINUOUS LEARNING", "Certifications & recognition", "Click any card to view details or certificate preview.")
CERTIFICATES = [
    {
        "issuer": "GEEKSFORGEEKS",
        "title": "Java & Data Structures",
        "description": "Completed the 16-week GeeksforGeeks CUTM Training Program covering Java programming and Data Structures.",
        "details": "Successfully completed the 16-week GeeksforGeeks CUTM Training Program (Bhubaneswar Campus) covering Java programming and Data Structures.",
        "highlights": [
            "16-week structured training program at CUTM Bhubaneswar Campus.",
            "Core Java syntax, OOP principles, and Data Structures problem solving.",
        ],
        "tags": ["Java", "Data Structures", "GeeksforGeeks"],
        "cert_dir": "assets/certificates/1_geeksforgeeks",
    },
    {
        "issuer": "KAGGLE",
        "title": "Python, Features & Game AI",
        "description": "Earned 4 Kaggle certifications across Intro to Programming, Python, Feature Engineering, and Game AI / RL.",
        "details": "Completed four Kaggle Learn certifications (July 2–3, 2025): Intro to Programming, Python, Feature Engineering, and Intro to Game AI and Reinforcement Learning.",
        "highlights": [
            "Intro to Programming & Python (July 2, 2025).",
            "Feature Engineering & Intro to Game AI and Reinforcement Learning (July 2–3, 2025).",
        ],
        "tags": ["Python", "Feature Eng.", "Kaggle"],
        "cert_dir": "assets/certificates/2_kaggle",
    },
    {
        "issuer": "CONFERENCE · NIT ROURKELA",
        "title": "ONCE 2026 Presentation",
        "description": "Delivered an oral talk presentation at the National Conference on ONCE-2026 (28–30 Jan 2026) at NIT Rourkela.",
        "details": "Participated and delivered an oral talk presentation at the National Conference on ONCE-2026 (\"Observational and Numerical aspects of Compound Events\"), NIT Rourkela & IMS Rourkela Chapter (28–30 January 2026).",
        "highlights": [
            "Oral talk presentation at National Conference ONCE-2026, NIT Rourkela.",
            "Organized by NIT Rourkela & Indian Meteorological Society Rourkela Chapter.",
        ],
        "tags": ["ONCE 2026", "NIT Rourkela", "Presenter"],
        "cert_dir": "assets/certificates/3_once_2026",
    },
    {
        "issuer": "ASBM UNIVERSITY · DELEGATE",
        "title": "10th Intl. Management Conf.",
        "description": "Participated as a Delegate at the 10th International Management Conference (IMCon'25) at ASBM University.",
        "details": "Participated as a Delegate in IMCon'25 — 10th International Management Conference (\"Navigating the Future: Management Strategies for Sustainable Transformation\"), held 21–22 February 2025 at ASBM University, Bhubaneswar.",
        "highlights": [
            "Official Delegate at IMCon'25, ASBM University (21–22 February 2025).",
            "Theme: Management Strategies for Sustainable Transformation.",
        ],
        "tags": ["Delegate", "ASBM University", "IMCon'25"],
        "cert_dir": "assets/certificates/4_asbm_imc",
    },
    {
        "issuer": "ASBM UNIVERSITY · PARTICIPANT",
        "title": "3rd National IT Symposium",
        "description": "Participated in the 3rd National IT Symposium on Data Privacy and Usage (1 Feb 2025) at ASBM University.",
        "details": "Participated in the 3rd National IT Symposium on \"Data Privacy and Usage: A Global Concern\", conducted by the School of Information System, ASBM University on 1 February 2025.",
        "highlights": [
            "Theme: Data Privacy and Usage: A Global Concern (1 February 2025).",
            "Hosted by School of Information System, ASBM University.",
        ],
        "tags": ["Participant", "IT Symposium", "ASBM"],
        "cert_dir": "assets/certificates/5_asbm_it_symposium",
    },
    {
        "issuer": "TECHSPARK 2.0 · PRESENTER",
        "title": "TechSpark 2.0 Presentation",
        "description": "Presented \"Adaptive Load Balancing for Optimized Resource Allocation in Multi-Cloud\" at TechSpark 2.0 (9 Apr 2026).",
        "details": "Presented the project \"Adaptive Load Balancing for Optimized Resource Allocation in Multi-cloud Environment\" at TechSpark 2.0 (9 April 2026), organized by CUTM IEEE Computer Society Student Branch Chapter.",
        "highlights": [
            "Presented Multi-Cloud Adaptive Load Balancing project on 9 April 2026.",
            "Organized by CUTM IEEE Computer Society Student Branch Chapter.",
        ],
        "tags": ["Presenter", "TechSpark 2.0", "IEEE CUTM"],
        "cert_dir": "assets/certificates/6_techspark_2",
    },
    {
        "issuer": "IIT BHUBANESWAR · INTERNSHIP",
        "title": "ML Research Internship",
        "description": "Completed the Winter Internship at IIT Bhubaneswar (Dec 2025) on Seasonal Clustering & SST Time Series Analysis.",
        "details": "Completed Winter Internship on \"Seasonal Clustering and Interactive Analysis of Long-Term Sea Surface Temperature Time Series\" at the School of Earth, Ocean and Climate Sciences, IIT Bhubaneswar (03–26 December 2025), supervised by Dr. Sourav Sil.",
        "highlights": [
            "School of Earth, Ocean and Climate Sciences, IIT Bhubaneswar (03–26 Dec 2025).",
            "Supervised by Dr. Sourav Sil; built SST Analyzer with Streamlit UI.",
        ],
        "tags": ["IIT Bhubaneswar", "ML Intern", "Climate ML"],
        "cert_dir": "assets/certificates/7_iit_bhubaneswar_internship",
    },
]

def render_cert_slot(col, idx, cert):
    with col:
        with st.container(key=f"cert_card_wrap_{idx}"):
            st.markdown(
                card_html(cert["issuer"], cert["title"], cert["description"], cert["tags"], "View certificate", "cert-card"),
                unsafe_allow_html=True,
            )
            if st.button("View certificate", key=f"open_cert_{idx}"):
                show_certificate_dialog(cert)

for idx in range(0, len(CERTIFICATES), 3):
    row = CERTIFICATES[idx:idx + 3]
    cols = st.columns(3, gap="medium")
    if len(row) == 3:
        for offset, (col, cert) in enumerate(zip(cols, row)):
            render_cert_slot(col, idx + offset, cert)
    elif len(row) == 1:
        render_cert_slot(cols[1], idx, row[0])
    else:
        for offset, (col, cert) in enumerate(zip(cols, row)):
            render_cert_slot(col, idx + offset, cert)
    if idx + 3 < len(CERTIFICATES):
        st.write("")

# --------------------------- Education ---------------------------
st.markdown('<div id="education"></div>', unsafe_allow_html=True)
st.write("")
section_heading("ACADEMIC BACKGROUND", "Education")
st.markdown("""
<div class="panel">
  <div class="section-kicker">2023 – 2027</div>
  <h3 style="margin:.35rem 0">Bachelor of Technology · Computer Science and Engineering</h3>
  <p style="color:var(--text-soft)">Centurion University of Technology and Management, Bhubaneswar, Odisha</p>
  <p><b class="panel-emphasis">CGPA: 9.20</b> · Till 6th semester</p>
  <hr>
  <h3 style="margin:.35rem 0">Higher Secondary School · Science Stream</h3>
  <p>Guru Gobind Singh Public School, Bokaro, Jharkhand · 2023</p>
  <h3 style="margin:.35rem 0">Matriculation</h3>
  <p>Guru Gobind Singh Public School, Bokaro, Jharkhand · 2021</p>
</div>
""", unsafe_allow_html=True)

# --------------------------- Contact ---------------------------
st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
st.write("")
section_heading("LET'S CONNECT", "Have a project in mind?", "I'm open to meaningful conversations, collaboration, and learning opportunities.")
def gmail_compose_url(to_email, subject, body):
    return (
        "https://mail.google.com/mail/?view=cm&fs=1"
        f"&to={quote(to_email)}&su={quote(subject)}&body={quote(body)}"
    )

direct_gmail = gmail_compose_url(EMAIL, "Portfolio Enquiry", "Hi Rishu,\n\nI saw your portfolio and would like to connect.")

ct1, ct2 = st.columns([1, 1], gap="large")
with ct1:
    st.markdown(f"""
    <div class="panel">
      <h3>Get in touch</h3>
      <p>Feel free to reach out for opportunities, collaborations, or a conversation about data and AI.</p>
      <p>✉ <a href="mailto:{html.escape(EMAIL)}">{html.escape(EMAIL)}</a> · <a href="{html.escape(direct_gmail)}" target="_blank">Message via Gmail ↗</a></p>
      <p>☎ <a href="tel:{PHONE}">{PHONE}</a></p>
      <p>⌖ {LOCATION}</p>
      <p>LinkedIn: <a href="{html.escape(LINKEDIN_URL)}" target="_blank">Rishu Raja ↗</a></p>
    </div>
    """, unsafe_allow_html=True)
with ct2:
    with st.form("contact_form"):
        st.markdown("#### Send a message via Gmail")
        visitor_name = st.text_input("Your name", placeholder="e.g. Ananya Sharma")
        visitor_email = st.text_input("Your email", placeholder="you@gmail.com")
        message = st.text_area("Message", height=120, placeholder="Write your message here...")
        submitted = st.form_submit_button("Prepare Gmail Message ↗", use_container_width=True)

    if submitted:
        name_val = visitor_name.strip()
        email_val = visitor_email.strip()
        msg_val = message.strip()
        if not name_val or not email_val or not msg_val:
            st.warning("Please fill in your name, email, and message.")
        elif "@" not in email_val or "." not in email_val.split("@")[-1]:
            st.warning("Please enter a valid email address.")
        else:
            subject = f"Portfolio enquiry from {name_val}"
            body = f"Name: {name_val}\nEmail: {email_val}\n\n{msg_val}"
            gmail_url = gmail_compose_url(EMAIL, subject, body)
            mailto_url = f"mailto:{EMAIL}?subject={quote(subject)}&body={quote(body)}"
            st.success("Your message is ready! Click below to open Gmail and send it.")
            st.link_button("Open Gmail & Send ↗", gmail_url, use_container_width=True)
            st.markdown(f'<p style="font-size:.86rem;margin-top:.4rem">Using another email app? <a href="{html.escape(mailto_url)}">Open default mail app ↗</a></p>', unsafe_allow_html=True)

st.markdown("""
<div class="footer">
  <div style="display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap">
    <span>© 2026 Rishu Raja · Built with Streamlit</span>
    <span>Designed with curiosity and a data-driven mindset.</span>
  </div>
</div>
""", unsafe_allow_html=True)
