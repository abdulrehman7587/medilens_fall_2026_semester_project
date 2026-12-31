"""Look and feel for MediLens AI (same design language as MediMind AI)."""
from html import escape

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;1,6..72,500&family=Public+Sans:wght@400;500;600;700&display=swap');

:root{
  --paper:#F4F7F6; --surface:#FFFFFF; --subtle:#EBF1F0; --ink:#14262B; --soft:#4C6168; --muted:#738A90;
  --line:#D5DFDD; --primary:#0E5C63; --primary-hover:#0a464c;
  --self:#3C8D5A; --routine:#2F6FA8; --urgent:#C9801A; --emergency:#C42B2B;
  --self-bg:#EFF8F2; --routine-bg:#EEF5FA; --urgent-bg:#FDF6EC; --emergency-bg:#FDF0F0;
  --display:'Newsreader',Georgia,serif; --ui:'Public Sans',-apple-system,BlinkMacSystemFont,sans-serif;
  --shadow:0 4px 20px -2px rgba(20,38,43,.08);
}
html, body, .stApp, .stApp p, .stApp label, .stApp li, .stApp button, .stApp input, .stApp textarea, .stApp select { font-family: var(--ui); }
[data-testid="stIconMaterial"], .material-symbols-rounded, [class*="material-icons"] { font-family: "Material Symbols Rounded" !important; }
.stApp { background: var(--paper); color: var(--ink); }
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display:none !important; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1100px; padding-top: 1.2rem; padding-bottom: 3rem; }
h1,h2,h3 { font-family: var(--display) !important; letter-spacing:-.01em; color:var(--ink); font-weight:600 !important; }

/* ---------- brand header ---------- */
.mm-header{display:flex;align-items:center;justify-content:space-between;gap:1rem;
  background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:.8rem 1.3rem;margin-bottom:1.6rem;box-shadow:var(--shadow);}
.mm-brand{display:flex;align-items:center;gap:.75rem;}
.mm-logo{width:34px;height:34px;border-radius:9px;background:var(--primary);display:flex;align-items:center;justify-content:center;}
.mm-name{font-family:var(--display);font-size:1.55rem;font-weight:600;letter-spacing:-.01em;color:var(--ink);line-height:1;}
.mm-tag{font-family:var(--ui);font-size:.68rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--primary);
  background:var(--subtle);border-radius:999px;padding:.2rem .6rem;margin-left:.5rem;vertical-align:middle;}
.mm-note{font-size:.8rem;color:var(--muted);}

/* ---------- hero ---------- */
.mm-eyebrow{display:inline-flex;align-items:center;gap:.4rem;font-size:.75rem;font-weight:600;color:var(--primary);
  background:var(--subtle);border:1px solid var(--line);border-radius:999px;padding:.3rem .8rem;margin-bottom:1rem;}
.mm-hero-title{font-family:var(--display);font-size:3rem;font-weight:600;line-height:1.12;letter-spacing:-.02em;margin:0 0 .9rem;color:var(--ink);}
.mm-hero-title em{color:var(--primary);font-style:italic;}
.mm-hero-desc{font-size:1.1rem;color:var(--soft);line-height:1.6;max-width:56ch;margin-bottom:1.4rem;}
.mm-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:.9rem;margin:0 0 1.6rem;}
.mm-step{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:1rem 1.1rem;}
.mm-step b{display:block;font-family:var(--display);font-size:1.05rem;margin-bottom:.2rem;color:var(--ink);}
.mm-step span{font-size:.85rem;color:var(--soft);}
.mm-num{display:inline-flex;width:24px;height:24px;border-radius:50%;background:var(--primary);color:#fff;font-size:.75rem;font-weight:700;
  align-items:center;justify-content:center;margin-bottom:.5rem;}
@media(max-width:700px){.mm-steps{grid-template-columns:1fr;}.mm-hero-title{font-size:2.2rem;}}

/* ---------- section labels / cards ---------- */
.mm-label{font-size:.75rem;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);margin:1.4rem 0 .6rem;}
.mm-h{font-family:var(--display);font-size:1.35rem;font-weight:600;color:var(--ink);margin:0 0 .25rem;}
.mm-sub{font-size:.88rem;color:var(--soft);margin-bottom:.8rem;}
[data-testid="stVerticalBlockBorderWrapper"]{background:var(--surface);border:1px solid var(--line) !important;border-radius:14px !important;box-shadow:var(--shadow);}

/* ---------- result banner ---------- */
.mm-banner{display:flex;align-items:center;gap:1.6rem;border-radius:12px;padding:1.4rem 1.8rem;margin:.6rem 0 1.2rem;}
.mm-banner.self{background:var(--self-bg);border:2px solid var(--self);}
.mm-banner.urgent{background:var(--urgent-bg);border:2px solid var(--urgent);}
.mm-banner.emergency{background:var(--emergency-bg);border:2px solid var(--emergency);}
.mm-ring{--p:0;--c:var(--self);width:92px;height:92px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;
  background:conic-gradient(var(--c) calc(var(--p)*1%), rgba(20,38,43,.1) 0);}
.mm-ring>div{width:72px;height:72px;border-radius:50%;background:var(--surface);display:flex;flex-direction:column;align-items:center;justify-content:center;}
.mm-ring b{font-family:var(--display);font-size:1.7rem;line-height:1;color:var(--ink);}
.mm-ring small{font-size:.62rem;color:var(--muted);font-weight:600;letter-spacing:.05em;}
.mm-banner h2{margin:0 0 .15rem;font-size:1.7rem;}
.mm-banner p{margin:0;color:var(--soft);font-size:.92rem;}
.mm-chips{display:flex;gap:.5rem;margin-top:.6rem;flex-wrap:wrap;}
.mm-chip{font-size:.75rem;font-weight:600;border-radius:999px;padding:.2rem .7rem;}
.mm-chip.n{background:var(--self-bg);color:var(--self);border:1px solid var(--self);}
.mm-chip.l{background:var(--urgent-bg);color:var(--urgent);border:1px solid var(--urgent);}
.mm-chip.h{background:var(--emergency-bg);color:var(--emergency);border:1px solid var(--emergency);}
.mm-chip.c{background:var(--emergency);color:#fff;border:1px solid var(--emergency);}

/* ---------- alerts ---------- */
.mm-alert{border-radius:10px;padding:.8rem 1.1rem;margin:.6rem 0;font-size:.92rem;display:flex;gap:.6rem;align-items:flex-start;}
.mm-alert.urgent{background:var(--urgent-bg);border:1px solid var(--urgent);color:var(--ink);}
.mm-alert.emergency{background:var(--emergency-bg);border:1.5px solid var(--emergency);color:var(--ink);font-weight:500;}
.mm-alert.info{background:var(--routine-bg);border:1px solid var(--routine);color:var(--ink);}
.mm-empty{background:var(--surface);border:1.5px dashed var(--line);border-radius:14px;padding:2rem;text-align:center;color:var(--soft);}
.mm-empty b{display:block;font-family:var(--display);font-size:1.25rem;color:var(--ink);margin-bottom:.3rem;}

/* ---------- results table ---------- */
.mm-table{width:100%;border-collapse:separate;border-spacing:0;background:var(--surface);border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:.9rem;}
.mm-table th{background:var(--subtle);text-align:left;font-size:.72rem;letter-spacing:.07em;text-transform:uppercase;color:var(--soft);padding:.7rem 1rem;font-weight:700;}
.mm-table td{padding:.75rem 1rem;border-top:1px solid var(--line);color:var(--ink);vertical-align:middle;}
.mm-table td.t{font-weight:600;}
.mm-table td.u,.mm-table td.r{color:var(--soft);}
.mm-pill{display:inline-block;font-size:.75rem;font-weight:700;border-radius:999px;padding:.2rem .7rem;}
.mm-pill.Normal{background:var(--self-bg);color:var(--self);}
.mm-pill.Low{background:var(--urgent-bg);color:var(--urgent);}
.mm-pill.High{background:var(--emergency-bg);color:var(--emergency);}
.mm-bar{position:relative;height:8px;width:150px;border-radius:99px;background:var(--subtle);}
.mm-zone{position:absolute;top:0;bottom:0;border-radius:99px;background:rgba(60,141,90,.35);}
.mm-dot{position:absolute;top:50%;width:14px;height:14px;border-radius:50%;transform:translate(-50%,-50%);border:2.5px solid #fff;box-shadow:0 0 0 1px var(--line);}
.mm-table-wrap{overflow-x:auto;}

.mm-attn{display:flex;justify-content:space-between;align-items:center;gap:1rem;background:var(--surface);border:1px solid var(--line);
  border-left:4px solid var(--urgent);border-radius:10px;padding:.7rem 1.1rem;margin-bottom:.5rem;}
.mm-attn.High{border-left-color:var(--emergency);}
.mm-attn b{font-size:1rem;color:var(--ink);} .mm-attn span{display:block;font-size:.8rem;color:var(--soft);}
.mm-attn .v{font-family:var(--display);font-size:1.3rem;font-weight:600;color:var(--ink);text-align:right;}
.mm-attn .v small{font-family:var(--ui);font-size:.75rem;color:var(--soft);font-weight:400;}
.mm-attn .v .mm-pill{display:inline-block;margin-left:.6rem;}
/* ---------- pattern cards ---------- */
.mm-pattern{background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--primary);border-radius:10px;padding:.85rem 1.1rem;margin-bottom:.6rem;}
.mm-pattern b{font-family:var(--display);font-size:1.08rem;display:block;margin-bottom:.1rem;color:var(--ink);}
.mm-pattern span{font-size:.9rem;color:var(--soft);}

.mm-diet{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:1rem 1.2rem;margin-bottom:.8rem;}
.mm-diet>b{font-family:var(--display);font-size:1.15rem;color:var(--ink);}
.mm-diet>p{font-size:.88rem;color:var(--soft);margin:.1rem 0 .7rem;}
.mm-diet-cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:1rem;}
.mm-diet h5{font-size:.72rem;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);margin:0 0 .35rem;}
.mm-diet ul{list-style:none;margin:0 !important;padding:0 !important;}
.mm-diet li{font-size:.88rem;color:var(--ink);padding:.3rem .6rem;border-radius:8px;margin-bottom:.25rem;}
.mm-diet li.e{background:var(--self-bg);} .mm-diet li.p{background:var(--routine-bg);} .mm-diet li.a{background:var(--urgent-bg);}

/* ---------- streamlit widgets ---------- */
.stApp label, .stApp [data-testid="stWidgetLabel"] p, .stApp [data-testid="stMarkdownContainer"] p, .stApp [data-testid="stCaptionContainer"]{color:var(--ink);}
.stApp [data-testid="stCaptionContainer"]{color:var(--soft);}
.stApp input, .stApp textarea{color:var(--ink) !important;-webkit-text-fill-color:var(--ink);caret-color:var(--primary);}
.stApp input::placeholder, .stApp textarea::placeholder{color:var(--muted) !important;-webkit-text-fill-color:var(--muted);}
[data-baseweb="select"] *{color:var(--ink) !important;}
[data-baseweb="popover"] *{color:var(--ink);}
[data-testid="stRadio"] label p{color:var(--ink) !important;}
.stTabs [data-baseweb="tab-list"]{gap:.4rem;border-bottom:1px solid var(--line);}
.stTabs [data-baseweb="tab"]{height:46px;padding:0 1.1rem;font-weight:600;color:var(--soft);background:transparent;border-radius:10px 10px 0 0;}
.stTabs [aria-selected="true"]{color:var(--primary) !important;}
.stTabs [data-baseweb="tab-highlight"]{background:var(--primary) !important;height:3px;}
.stButton>button, .stDownloadButton>button{border-radius:10px;min-height:46px;font-weight:600;border:1px solid var(--line);background:var(--surface);color:var(--ink);transition:all .2s;}
.stButton>button:hover{border-color:var(--primary);color:var(--primary);background:var(--subtle);}
.stButton>button[kind="primary"]{background:var(--primary);color:#fff;border-color:var(--primary);}
.stButton>button[kind="primary"]:hover{background:var(--primary-hover);color:#fff;}
[data-testid="stFileUploaderDropzone"]{border:2px dashed var(--line);border-radius:16px;background:var(--subtle);padding:1.6rem;}
[data-testid="stFileUploaderDropzone"] button{background:var(--surface) !important;color:var(--ink) !important;border:1px solid var(--line) !important;}
[data-testid="stFileUploaderDropzone"] *{color:var(--ink);}
[data-testid="stNumberInput"] button{color:var(--ink) !important;background:var(--subtle) !important;}
.stButton>button[kind="primary"] p, .stButton>button[kind="primary"]{color:#fff !important;}
[data-testid="stFileUploaderDropzone"]:hover{border-color:var(--primary);}
.stTextInput input, .stTextArea textarea, .stNumberInput input, [data-baseweb="select"]>div{border-radius:10px !important;border:1.5px solid var(--line) !important;background:var(--surface) !important;}
.stTextInput input:focus, .stTextArea textarea:focus{border-color:var(--primary) !important;box-shadow:none !important;}
[data-testid="stSidebar"]{background:var(--surface);border-right:1px solid var(--line);}
[data-testid="stSidebar"] .block-container{padding-top:1.5rem;}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:12px;overflow:hidden;}
[data-testid="stChatMessage"]{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:.8rem 1rem;}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]){background:var(--subtle);}
.mm-footer{margin-top:2.5rem;padding:1.1rem;text-align:center;font-size:.8rem;color:var(--soft);border-top:1px solid var(--line);}
</style>
"""

LOGO = ('<svg width="20" height="20" viewBox="0 0 32 32"><path d="M27 16h-5l-3.5 10-7-20L8 16H5" fill="none" '
        'stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


THEME = {
    "theme.base": "light", "theme.primaryColor": "#0E5C63", "theme.backgroundColor": "#F4F7F6",
    "theme.secondaryBackgroundColor": "#EBF1F0", "theme.textColor": "#14262B",
}


def force_light_theme():
    """Always use the light MediLens theme, even if Windows / the browser is in dark mode."""
    from streamlit import config
    for name, value in THEME.items():
        config.set_option(name, value)


def inject():
    force_light_theme()
    st.markdown(CSS, unsafe_allow_html=True)


def header():
    st.markdown(
        f'<div class="mm-header"><div class="mm-brand"><div class="mm-logo">{LOGO}</div>'
        '<div class="mm-name">MediLens<span class="mm-tag">AI</span></div></div>'
        '<div class="mm-note">Educational guidance only · not a diagnosis</div></div>',
        unsafe_allow_html=True)


def hero():
    st.markdown(
        '<div class="mm-eyebrow">🔒 Private · personal details are hidden before AI sees anything</div>'
        '<h1 class="mm-hero-title" style="font-size:2.4rem">Understand your <em>blood report</em> in plain words.</h1>'
        '<p class="mm-hero-desc" style="margin-bottom:1rem">Add a CBC report below. Your score, problem areas, diet tips and AI Doctor appear on their own.</p>',
        unsafe_allow_html=True)


def label(text):
    st.markdown(f'<div class="mm-label">{escape(text)}</div>', unsafe_allow_html=True)


def heading(title, sub=""):
    st.markdown(f'<div class="mm-h">{escape(title)}</div>' + (f'<div class="mm-sub">{escape(sub)}</div>' if sub else ""),
                unsafe_allow_html=True)


def alert(kind, text, icon=""):
    st.markdown(f'<div class="mm-alert {kind}"><span>{icon}</span><span>{escape(text)}</span></div>', unsafe_allow_html=True)


def empty(title, text):
    st.markdown(f'<div class="mm-empty"><b>{escape(title)}</b>{escape(text)}</div>', unsafe_allow_html=True)


def banner(score, label_text, rows):
    tone = "self" if score >= 85 else "urgent" if score >= 60 else "emergency"
    ring_color = f"var(--{tone})"
    n = sum(r["Status"] == "Normal" for r in rows)
    lo = sum(r["Status"] == "Low" for r in rows)
    hi = sum(r["Status"] == "High" for r in rows)
    crit = sum(bool(r["Critical"]) for r in rows)
    chips = f'<span class="mm-chip n">{n} normal</span><span class="mm-chip l">{lo} low</span><span class="mm-chip h">{hi} high</span>'
    if crit:
        chips += f'<span class="mm-chip c">{crit} critical</span>'
    st.markdown(
        f'<div class="mm-banner {tone}"><div class="mm-ring" style="--p:{int(score)};--c:{ring_color}">'
        f'<div><b>{int(score)}</b><small>OUT OF 100</small></div></div>'
        f'<div><h2>{escape(label_text)}</h2><p>Based on {len(rows)} test(s) checked against adult reference ranges.</p>'
        f'<div class="mm-chips">{chips}</div></div></div>', unsafe_allow_html=True)


def results_table(rows):
    body = ""
    for r in rows:
        lo, hi, v = r["lo"], r["hi"], r["Value"]
        span = (hi - lo) or 1
        start, end = lo - span * 0.6, hi + span * 0.6
        pos = min(max((v - start) / (end - start), 0.02), 0.98) * 100
        zl, zr = (lo - start) / (end - start) * 100, (hi - start) / (end - start) * 100
        color = {"Normal": "var(--self)", "Low": "var(--urgent)", "High": "var(--emergency)"}[r["Status"]]
        body += (
            f'<tr><td class="t">{escape(str(r["Test"]))}</td><td><b>{v:g}</b> <span class="u">{escape(str(r["Unit"]))}</span></td>'
            f'<td class="r">{escape(str(r["Normal range"]))}</td>'
            f'<td><div class="mm-bar"><div class="mm-zone" style="left:{zl:.1f}%;width:{zr - zl:.1f}%"></div>'
            f'<div class="mm-dot" style="left:{pos:.1f}%;background:{color}"></div></div></td>'
            f'<td><span class="mm-pill {r["Status"]}">{r["Status"]}</span></td></tr>')
    st.markdown(
        '<div class="mm-table-wrap"><table class="mm-table"><thead><tr><th>Test</th><th>Your value</th><th>Normal range</th>'
        f'<th>Where you are</th><th>Status</th></tr></thead><tbody>{body}</tbody></table></div>', unsafe_allow_html=True)


def attention(rows):
    bad = sorted([r for r in rows if r["Status"] != "Normal"], key=lambda r: not r["Critical"])
    if not bad:
        st.markdown('<div class="mm-alert info" style="background:var(--self-bg);border-color:var(--self)">'
                    '<span>✅</span><span>All your values are in the normal range.</span></div>', unsafe_allow_html=True)
        return
    for r in bad:
        arrow = "▼" if r["Status"] == "Low" else "▲"
        crit = ' <span class="mm-chip c">critical</span>' if r["Critical"] else ""
        st.markdown(
            f'<div class="mm-attn {r["Status"]}"><div><b>{escape(str(r["Test"]))}</b>{crit}'
            f'<span>Normal: {escape(str(r["Normal range"]))} {escape(str(r["Unit"]))}</span></div>'
            f'<div class="v">{r["Value"]:g} <small>{escape(str(r["Unit"]))}</small>'
            f'<span class="mm-pill {r["Status"]}">{arrow} {r["Status"]}</span></div></div>', unsafe_allow_html=True)


def patterns(items):
    for name, note in items:
        st.markdown(f'<div class="mm-pattern"><b>{escape(name)}</b><span>{escape(note)}</span></div>', unsafe_allow_html=True)


def diet_cards(cards):
    def chips(items, cls):
        return "".join(f'<li class="{cls}">{escape(i)}</li>' for i in items)
    for c in cards:
        cols = f'<div><h5>🥗 Eat more</h5><ul>{chips(c["eat"], "e")}</ul></div>'
        if c["pair"]:
            cols += f'<div><h5>🍋 Pair with</h5><ul>{chips(c["pair"], "p")}</ul></div>'
        if c["avoid"]:
            cols += f'<div><h5>⚠️ Avoid or limit</h5><ul>{chips(c["avoid"], "a")}</ul></div>'
        st.markdown(f'<div class="mm-diet"><b>{escape(c["title"])}</b><p>{escape(c["why"])}</p>'
                    f'<div class="mm-diet-cols">{cols}</div></div>', unsafe_allow_html=True)


def footer():
    st.markdown('<div class="mm-footer">MediLens AI gives educational information only. It cannot diagnose or treat. '
                'Always talk to a qualified doctor about your results.</div>', unsafe_allow_html=True)
