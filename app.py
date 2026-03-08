"""NovaTech AI — BrandMind Branding Assistant  (app.py)"""
import streamlit as st
st.set_page_config(
    page_title="NovaTech AI",
    layout="wide",
    initial_sidebar_state="collapsed",
)
import io, json, os, base64

# ── Session defaults ──────────────────────────────────────────────
_DEF = dict(
    company="NovaTech", industry="Technology", tone="Bold",
    audience="B2B founders 28-45", region="Global", description="",
    slogans=None, fonts=None, palettes=None, campaign=None,
    translations=None, anim_gif=None, feedback={},
    selected_slogan=0, selected_font=0, selected_palette=0,
)
for k,v in _DEF.items():
    if k not in st.session_state: st.session_state[k]=v

LOGO_B64 = "PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA0MDAgNDAwIiB3aWR0aD0iNDAwIiBoZWlnaHQ9IjQwMCI+CgogIDxyZWN0IHdpZHRoPSI0MDAiIGhlaWdodD0iNDAwIiBmaWxsPSIjMDgwODA2Ii8+CgogIDwhLS0KICAgIEVNQkxFTTogYSBzaW5nbGUgZmFsY29uIHdpbmcgcmVuZGVyZWQgYXMgb25lIGNsZWFuIGNvbnRpbnVvdXMgb3V0bGluZS4KICAgIE9uZSB1bmJyb2tlbiBzdHJva2UuIE5vIGZpbGwuIE5vIGRlY29yYXRpb24uCiAgICBJbnNwaXJlZCBieSBob3cgQXN0b24gTWFydGluIHVzZXMgYSBzaW5nbGUgd2luZyBzaWxob3VldHRlLgogIC0tPgogIDxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIwMCwgMTc1KSI+CiAgICA8cGF0aAogICAgICBkPSIKICAgICAgICBNIDAsMAogICAgICAgIEMgLTEwLC0xOCAtMzAsLTM4IC01NSwtNDgKICAgICAgICBDIC04MCwtNTggLTEwMCwtNTIgLTExNSwtNDIKICAgICAgICBDIC05NSwtNDQgLTcyLC0zNiAtNTIsLTIwCiAgICAgICAgQyAtMzUsLTYgIC0xOCwgOCAgIDAsIDI4CiAgICAgICAgQyAxOCwgOCAgIDM1LC02ICAgNTIsLTIwCiAgICAgICAgQyA3MiwtMzYgIDk1LC00NCAgMTE1LC00MgogICAgICAgIEMgMTAwLC01MiA4MCwtNTggIDU1LC00OAogICAgICAgIEMgMzAsLTM4ICAxMCwtMTggIDAsMAogICAgICAgIFoKICAgICAgIgogICAgICBmaWxsPSIjRDhENENCIgogICAgICBzdHJva2U9Im5vbmUiCiAgICAvPgogICAgPCEtLSBTdWJ0bGUgY2VudHJlIGJvZHkgbGluZSAtLT4KICAgIDxlbGxpcHNlIGN4PSIwIiBjeT0iOCIgcng9IjMuNSIgcnk9IjIyIiBmaWxsPSIjMDgwODA2Ii8+CiAgPC9nPgoKICA8IS0tIFdvcmRtYXJrIOKAlCBwdXJlIHRyYWNraW5nLCBubyB3ZWlnaHQgLS0+CiAgPHRleHQKICAgIHg9IjIwMCIgeT0iMjQ4IgogICAgdGV4dC1hbmNob3I9Im1pZGRsZSIKICAgIGZvbnQtZmFtaWx5PSInT3B0aW1hJywnRGlkb3QnLCdCb2RvbmkgTVQnLCdQYWxhdGlubyBMaW5vdHlwZScsc2VyaWYiCiAgICBmb250LXNpemU9IjE1IgogICAgZm9udC13ZWlnaHQ9IjQwMCIKICAgIGxldHRlci1zcGFjaW5nPSIxMSIKICAgIGZpbGw9IiNEOEQ0Q0IiCiAgPk5PVkFURUNIPC90ZXh0PgoKPC9zdmc+Cg=="
LOGO_SRC = f"data:image/svg+xml;base64,{LOGO_B64}"

INDUSTRIES = ["Technology","Finance","Healthcare","Retail","Education",
              "Food & Beverage","Real Estate","Fashion","Travel","Sustainability"]
TONES = ["Minimalist","Bold","Luxury","Playful","Professional","Innovative","Trustworthy","Creative"]

CSS = '\n<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,300;0,400;1,300;1,400&family=DM+Sans:wght@300;400;500&family=DM+Mono:wght@300;400&display=swap" rel="stylesheet">\n<style>\n#MainMenu,footer,header{visibility:hidden!important}\n.stDeployButton{display:none!important}\n[data-testid="stSidebar"]{display:none!important}\n.block-container{max-width:100%!important;padding:0!important;margin:0!important}\nsection[data-testid="stMain"]>div:first-child{padding-top:0!important}\n:root{\n  --bg:#080806;--s1:#0d0d0b;--s2:#131311;\n  --line:#1f1f1d;--line2:#2a2a27;\n  --tx:#C8C4BB;--mute:#565650;--faint:#282825;--gold:#BFA04A;\n  --serif:\'Playfair Display\',Georgia,serif;\n  --sans:\'DM Sans\',sans-serif;\n  --mono:\'DM Mono\',monospace;\n}\nbody,.stApp{background:var(--bg)!important;color:var(--tx)!important;font-family:var(--sans);font-weight:300}\n.nt-nav{position:fixed;top:0;left:0;right:0;z-index:9999;height:52px;padding:0 52px;\n  display:flex;align-items:center;justify-content:space-between;\n  background:rgba(8,8,6,.96);border-bottom:1px solid var(--line);\n  backdrop-filter:blur(28px);-webkit-backdrop-filter:blur(28px)}\n.nt-logo{display:flex;align-items:center;gap:12px;text-decoration:none}\n.nt-logo img{width:26px;height:26px}\n.nt-logo-nm{font-family:var(--mono);font-size:.56rem;letter-spacing:.24em;color:var(--tx);text-transform:uppercase}\n.nt-navlinks{display:flex;align-items:center;gap:26px}\n.nt-navlinks a{font-family:var(--mono);font-size:.5rem;letter-spacing:.1em;color:var(--mute);\n  text-decoration:none;text-transform:uppercase;transition:color .5s ease}\n.nt-navlinks a:hover{color:var(--tx)}\n.nt-cta{border:1px solid var(--line2)!important;padding:.3rem .9rem!important;border-radius:1px!important;color:var(--tx)!important}\n.nt-spacer{height:52px}\n.nt-hero{min-height:100vh;position:relative;overflow:hidden;\n  display:flex;flex-direction:column;justify-content:flex-end;\n  padding:0 52px 96px;background:var(--bg)}\n.nt-glow-g{position:absolute;top:-200px;right:-200px;width:1000px;height:1000px;border-radius:50%;\n  background:radial-gradient(circle,rgba(191,160,74,.16) 0%,rgba(191,160,74,.07) 32%,transparent 72%);pointer-events:none}\n.nt-glow-b{position:absolute;bottom:-300px;left:-150px;width:750px;height:750px;border-radius:50%;\n  background:radial-gradient(circle,rgba(90,110,155,.065) 0%,transparent 66%);pointer-events:none}\n.nt-hline{position:absolute;top:46%;left:0;right:0;height:1px;\n  background:linear-gradient(90deg,transparent 0%,rgba(200,196,187,.07) 50%,transparent 100%);pointer-events:none}\n.nt-wm{position:absolute;top:50%;right:2%;transform:translateY(-50%);pointer-events:none;opacity:.05}\n.nt-wm img{width:500px;height:500px;filter:brightness(10)}\n.nt-grain{position:absolute;inset:0;pointer-events:none;opacity:.03;\n  background-image:url("data:image/svg+xml,%3Csvg viewBox=\'0 0 512 512\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cfilter id=\'n\'%3E%3CfeTurbulence type=\'fractalNoise\' baseFrequency=\'0.85\' numOctaves=\'4\' stitchTiles=\'stitch\'/%3E%3C/filter%3E%3Crect width=\'512\' height=\'512\' filter=\'url(%23n)\'/%3E%3C/svg%3E");background-size:256px}\n.nt-eyebrow{font-family:var(--mono);font-size:.5rem;letter-spacing:.22em;color:var(--faint);text-transform:uppercase;margin-bottom:36px}\n.nt-h1{font-family:var(--serif);font-size:clamp(56px,7vw,96px);font-weight:300;color:var(--tx);line-height:.88;letter-spacing:-.035em;margin-bottom:52px}\n.nt-h1 em{color:var(--gold);font-style:italic}\n.nt-hbottom{display:flex;align-items:flex-end;gap:80px}\n.nt-sub{font-size:.85rem;color:var(--mute);line-height:1.85;max-width:340px}\n.nt-sn{font-family:var(--serif);font-size:2.8rem;font-weight:300;color:var(--tx);line-height:1}\n.nt-sl{font-family:var(--mono);font-size:.42rem;letter-spacing:.14em;color:var(--faint);text-transform:uppercase;margin-top:5px}\n.nt-strip{display:grid;grid-template-columns:repeat(5,1fr);background:var(--s1);\n  border-top:1px solid var(--line);border-bottom:1px solid var(--line)}\n.nt-sc{padding:24px 22px;border-right:1px solid var(--line)}\n.nt-sc:last-child{border-right:none}\n.nt-sc-wk{font-family:var(--mono);font-size:.41rem;letter-spacing:.12em;color:var(--faint);text-transform:uppercase;margin-bottom:6px}\n.nt-sc-nm{font-family:var(--serif);font-size:.88rem;font-weight:300;color:var(--tx);margin-bottom:3px}\n.nt-sc-tk{font-size:.67rem;color:var(--faint)}\n.nt-sec{padding:88px 52px 16px;border-top:1px solid var(--line);position:relative;overflow:hidden}\n.nt-sec.alt{background:var(--s1)}\n.nt-sec::before{content:\'\';position:absolute;top:-80px;right:-180px;width:560px;height:480px;border-radius:50%;\n  background:radial-gradient(ellipse,rgba(191,160,74,.045) 0%,transparent 62%);pointer-events:none}\n.nt-step{font-family:var(--mono);font-size:.46rem;letter-spacing:.18em;color:var(--faint);text-transform:uppercase;margin-bottom:14px}\n.nt-sech{font-family:var(--serif);font-size:clamp(36px,4vw,56px);font-weight:300;color:var(--tx);letter-spacing:-.025em;line-height:.92;margin-bottom:14px}\n.nt-secsub{font-size:.85rem;color:var(--mute);max-width:480px;line-height:1.85;margin-bottom:36px}\n.nt-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);\n  border:1px solid var(--line);border-radius:1px;overflow:hidden;margin-bottom:32px}\n.nt-card{background:var(--s1);padding:26px 24px}\n.nt-card-l{font-family:var(--mono);font-size:.44rem;letter-spacing:.12em;color:var(--mute);text-transform:uppercase;margin-bottom:10px}\n.nt-card-v{font-family:var(--serif);font-size:2.4rem;font-weight:300;color:var(--tx);line-height:1}\n.nt-card-s{font-size:.7rem;color:var(--faint);margin-top:8px}\n.nt-slogan-list{border:1px solid var(--line);border-radius:1px;overflow:hidden;margin-bottom:24px}\n.nt-slogan-row{display:flex;align-items:center;justify-content:space-between;padding:18px 24px;\n  border-bottom:1px solid var(--line);background:var(--s1);transition:background .9s cubic-bezier(.45,0,.55,1)}\n.nt-slogan-row:last-child{border-bottom:none}\n.nt-slogan-row:hover{background:var(--s2)}\n.nt-slogan-text{font-family:var(--serif);font-size:1.2rem;font-weight:300;color:var(--tx)}\n.nt-slogan-text.m{color:var(--mute)}\n.nt-slogan-tag{font-family:var(--mono);font-size:.42rem;letter-spacing:.1em;text-transform:uppercase;color:var(--faint)}\n.nt-slogan-tag.g{color:var(--gold)}\n.nt-status{padding:14px 18px;background:var(--s1);border:1px solid var(--line);\n  display:flex;align-items:center;gap:12px;margin-bottom:8px}\n.nt-dot{width:4px;height:4px;background:var(--tx);border-radius:50%;flex-shrink:0}\n.nt-stxt{font-family:var(--serif);font-size:.88rem;font-weight:300;color:var(--tx)}\n.nt-smeta{font-family:var(--mono);font-size:.44rem;color:var(--faint);letter-spacing:.1em;margin-left:10px}\n.nt-footer{background:#050504;border-top:1px solid var(--line);padding:36px 52px;\n  display:flex;align-items:center;justify-content:space-between}\n.nt-footer span{font-family:var(--mono);font-size:.43rem;letter-spacing:.1em;color:var(--faint);text-transform:uppercase}\n.nt-footer img{width:20px;height:20px;opacity:.25}\n/* Widget overrides */\n.stTextInput label,.stTextArea label,.stSelectbox label,.stSlider label,\n.stFileUploader label,.stRadio label,.stMultiSelect label,.stNumberInput label{\n  font-family:var(--mono)!important;font-size:.5rem!important;letter-spacing:.1em!important;\n  text-transform:uppercase!important;color:var(--mute)!important;font-weight:400!important}\n.stTextInput input,.stNumberInput input{\n  background:var(--s1)!important;border:1px solid var(--line2)!important;border-radius:1px!important;\n  color:var(--tx)!important;font-family:var(--sans)!important;font-size:.86rem!important;font-weight:300!important;\n  padding:9px 12px!important;box-shadow:none!important}\n.stTextInput input:focus,.stNumberInput input:focus{border-color:var(--mute)!important;box-shadow:none!important}\n.stTextArea textarea{background:var(--s1)!important;border:1px solid var(--line2)!important;border-radius:1px!important;\n  color:var(--tx)!important;font-family:var(--sans)!important;font-size:.86rem!important;font-weight:300!important}\n.stTextArea textarea:focus{border-color:var(--mute)!important;box-shadow:none!important}\ndiv[data-baseweb="select"]>div{background:var(--s1)!important;border:1px solid var(--line2)!important;\n  border-radius:1px!important;color:var(--tx)!important}\n.stButton>button{background:transparent!important;border:1px solid var(--line2)!important;border-radius:1px!important;\n  color:var(--tx)!important;font-family:var(--mono)!important;font-size:.52rem!important;\n  letter-spacing:.1em!important;text-transform:uppercase!important;padding:9px 22px!important;\n  transition:all .8s cubic-bezier(.45,0,.55,1)!important}\n.stButton>button:hover{border-color:var(--tx)!important;background:rgba(200,196,187,.06)!important}\n.stButton>button[kind="primary"]{background:var(--tx)!important;color:var(--bg)!important;border-color:var(--tx)!important}\n.stButton>button[kind="primary"]:hover{background:transparent!important;color:var(--tx)!important}\n.stDownloadButton>button{background:var(--tx)!important;border:1px solid var(--tx)!important;border-radius:1px!important;\n  color:var(--bg)!important;font-family:var(--mono)!important;font-size:.52rem!important;\n  letter-spacing:.1em!important;text-transform:uppercase!important;padding:10px 24px!important}\n.stDownloadButton>button:hover{background:transparent!important;color:var(--tx)!important}\n[data-testid="stSliderThumb"]{background:var(--gold)!important}\n[data-testid="stSliderTrack"]>div:first-child{background:var(--line)!important}\n[data-testid="stSliderTrack"]>div:nth-child(2){background:var(--gold)!important}\n.stTabs [data-baseweb="tab-list"]{background:var(--s1)!important;border-bottom:1px solid var(--line)!important;gap:0!important}\n.stTabs [data-baseweb="tab"]{background:transparent!important;border:none!important;\n  border-bottom:2px solid transparent!important;color:var(--mute)!important;\n  font-family:var(--mono)!important;font-size:.5rem!important;letter-spacing:.12em!important;\n  text-transform:uppercase!important;padding:12px 20px!important;border-radius:0!important}\n.stTabs [aria-selected="true"]{color:var(--tx)!important;border-bottom-color:var(--gold)!important}\n.stTabs [data-baseweb="tab-panel"]{background:inherit!important;padding:24px 0 0!important}\nh1,h2,h3,h4{font-family:var(--serif)!important;font-weight:300!important;color:var(--tx)!important}\np,li{color:var(--tx)!important;font-weight:300!important}\n.stAlert,.stInfo,.stSuccess,.stWarning,.stError{\n  background:var(--s1)!important;border:1px solid var(--line)!important;border-radius:1px!important;color:var(--tx)!important}\n[data-testid="stMetricValue"]{font-family:var(--serif)!important;color:var(--tx)!important}\n[data-testid="stMetricLabel"]{font-family:var(--mono)!important;color:var(--mute)!important;\n  font-size:.5rem!important;letter-spacing:.1em!important;text-transform:uppercase!important}\n[data-testid="stExpander"]{background:var(--s1)!important;border:1px solid var(--line)!important;border-radius:1px!important}\n.stProgress>div>div{background:var(--gold)!important}\n.stSpinner>div{border-top-color:var(--gold)!important}\nhr{border-color:var(--line)!important}\n[data-testid="column"]{padding:0 8px!important}\n[data-testid="column"]:first-child{padding-left:0!important}\n[data-testid="column"]:last-child{padding-right:0!important}\ndiv[data-testid="stForm"]{background:var(--s1)!important;border:1px solid var(--line)!important;border-radius:1px!important;padding:24px!important}\n.nt-secbody{padding:0 52px 72px}\n.nt-secbody.alt{background:var(--s1)}\n</style>'


def _nav():
    return f'''<div class="nt-nav">
  <a class="nt-logo" href="#">
    <img src="{LOGO_SRC}" alt="NT">
    <span class="nt-logo-nm">NovaTech</span>
  </a>
  <div class="nt-navlinks">
    <a href="#configure">Configure</a>
    <a href="#identity">Logo &amp; Font</a>
    <a href="#voice">Slogans</a>
    <a href="#colour">Colour</a>
    <a href="#campaign">Campaign</a>
    <a href="#kit" class="nt-cta">Brand Kit &#8595;</a>
  </div>
</div><div class="nt-spacer"></div>'''


def _hero():
    return f'''<div class="nt-hero">
  <div class="nt-glow-g"></div><div class="nt-glow-b"></div>
  <div class="nt-hline"></div><div class="nt-grain"></div>
  <div class="nt-wm"><img src="{LOGO_SRC}" alt=""></div>
  <div style="position:relative;z-index:2">
    <div class="nt-eyebrow">&#10022; &nbsp; CRS AI Capstone 2025&#8211;26 &middot; Scenario 1</div>
    <div class="nt-h1">Build your<br>brand with<br><em>intelligence.</em></div>
    <div class="nt-hbottom">
      <p class="nt-sub">CNN &middot; KNN &middot; KMeans &middot; Random Forest &middot; Gemini API.<br>From identity to launch, in one platform.</p>
      <div style="display:flex;gap:44px">
        <div><div class="nt-sn">9+</div><div class="nt-sl">AI Models</div></div>
        <div><div class="nt-sn">5</div><div class="nt-sl">Datasets</div></div>
        <div><div class="nt-sn">10+</div><div class="nt-sl">Languages</div></div>
      </div>
    </div>
  </div>
</div>'''


def _strip():
    return '''<div class="nt-strip">
  <div class="nt-sc"><div class="nt-sc-wk">Week 02&#8211;03</div><div class="nt-sc-nm">Logo &amp; Typography</div><div class="nt-sc-tk">CNN &middot; KNN</div></div>
  <div class="nt-sc"><div class="nt-sc-wk">Week 04</div><div class="nt-sc-nm">Slogans &amp; Copy</div><div class="nt-sc-tk">Gemini &middot; NLTK</div></div>
  <div class="nt-sc"><div class="nt-sc-wk">Week 05&#8211;06</div><div class="nt-sc-nm">Colour &amp; Animation</div><div class="nt-sc-tk">KMeans &middot; GIF</div></div>
  <div class="nt-sc"><div class="nt-sc-wk">Week 07&#8211;08</div><div class="nt-sc-nm">Campaign &amp; Global</div><div class="nt-sc-tk">Random Forest</div></div>
  <div class="nt-sc"><div class="nt-sc-wk">Week 10</div><div class="nt-sc-nm">Brand Kit</div><div class="nt-sc-tk">ZIP &middot; Deploy</div></div>
</div>'''


def _sec_hdr(anchor, step, h, sub, alt=False):
    cls = "nt-sec alt" if alt else "nt-sec"
    return f'''<div id="{anchor}" class="{cls}">
  <div class="nt-step">{step}</div>
  <div class="nt-sech">{h}</div>
  <p class="nt-secsub">{sub}</p>
</div>'''

def _cards(cards):
    rows = "".join(
        f'<div class="nt-card"><div class="nt-card-l">{c[0]}</div><div class="nt-card-v">{c[1]}</div><div class="nt-card-s">{c[2]}</div></div>'
        for c in cards
    )
    return f'<div class="nt-cards">{rows}</div>'

def _slogans_html(slogans):
    rows = []
    for i,s in enumerate(slogans):
        txt  = s.get("text",s) if isinstance(s,dict) else str(s)
        vibe = s.get("vibe","") if isinstance(s,dict) else ""
        mc   = "" if i==0 else " m"
        gc   = " g" if i==0 else ""
        rows.append(f'<div class="nt-slogan-row"><span class="nt-slogan-text{mc}">{txt}</span><span class="nt-slogan-tag{gc}">{vibe}</span></div>')
    return f'<div class="nt-slogan-list">{"".join(rows)}</div>'

def _status(txt, meta=""):
    return f'<div class="nt-status"><div class="nt-dot"></div><span class="nt-stxt">{txt}<span class="nt-smeta">{meta}</span></span></div>'

def _footer():
    return f'''<div style="height:1px;background:var(--line)"></div>
<div class="nt-footer">
  <div style="display:flex;align-items:center;gap:11px"><img src="{LOGO_SRC}" alt="NT"><span>NovaTech AI</span></div>
  <span>CRS AI Capstone 2025&#8211;26 &middot; Scenario 1</span>
  <span>Streamlit &middot; Gemini API &middot; scikit-learn</span>
</div>'''

def sb(alt=False):
    """open section body div"""
    bg = "var(--s1)" if alt else "var(--bg)"
    return f'<div class="nt-secbody{" alt" if alt else ""}" style="background:{bg}">'

def eb():
    """close section body div"""
    return "</div>"


def main():
    st.markdown(CSS, unsafe_allow_html=True)
    st.markdown(_nav(), unsafe_allow_html=True)
    st.markdown(_hero(), unsafe_allow_html=True)
    st.markdown(_strip(), unsafe_allow_html=True)

    # ── CONFIGURE ──────────────────────────────────────────────────────
    st.markdown(_sec_hdr("configure","Step 01 · Foundation",
        "Configure<br>your brand.",
        "Set your company, industry, tone, and audience. Every AI output is personalised to these inputs."),
        unsafe_allow_html=True)
    st.markdown(sb(), unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        company  = st.text_input("Company Name",    value=st.session_state.company,  key="inp_co")
        audience = st.text_input("Target Audience", value=st.session_state.audience, key="inp_aud",
                                  placeholder="e.g. B2B founders 28–45")
        region   = st.text_input("Target Region",   value=st.session_state.region,   key="inp_reg",
                                  placeholder="e.g. India, Europe, Global")
    with c2:
        desc = st.text_area("Product / Service Description",
                             value=st.session_state.description, key="inp_desc",
                             placeholder="Describe what your brand offers…", height=172)

    c3, c4 = st.columns(2)
    with c3:
        ind_i = INDUSTRIES.index(st.session_state.industry) if st.session_state.industry in INDUSTRIES else 0
        industry = st.selectbox("Industry", INDUSTRIES, index=ind_i, key="inp_ind")
    with c4:
        tone_i = TONES.index(st.session_state.tone) if st.session_state.tone in TONES else 0
        tone = st.selectbox("Brand Tone", TONES, index=tone_i, key="inp_tone")

    _, bcol, _ = st.columns([1,2,1])
    with bcol:
        if st.button("✦  Save Configuration", use_container_width=True, type="primary", key="btn_save"):
            st.session_state.company     = company
            st.session_state.audience    = audience
            st.session_state.region      = region
            st.session_state.description = desc
            st.session_state.industry    = industry
            st.session_state.tone        = tone
            st.success("Configuration saved.")

    st.markdown(
        _status(f"{st.session_state.company} is configured.",
                f"  {st.session_state.industry} · {st.session_state.tone} · {st.session_state.region}"),
        unsafe_allow_html=True)
    st.markdown(eb(), unsafe_allow_html=True)

    # ── LOGO & FONT ────────────────────────────────────────────────────
    st.markdown(_sec_hdr("identity","Step 02–03 · Identity",
        "Logo &amp;<br>typography.",
        "CNN classification with PCA clusters. KNN font engine trained on 2,400 samples.",
        alt=True), unsafe_allow_html=True)
    st.markdown(sb(True), unsafe_allow_html=True)
    from modules.week2_logo import render_logo
    from modules.week3_font import render_font
    t1, t2 = st.tabs(["Logo Design Studio", "Font Recommendation"])
    with t1: render_logo()
    with t2: render_font()
    st.markdown(eb(), unsafe_allow_html=True)

    # ── SLOGANS ────────────────────────────────────────────────────────
    st.markdown(_sec_hdr("voice","Step 04 · Voice",
        "Slogans &amp;<br>taglines.",
        "Gemini API generation with NLTK preprocessing. Export TXT + JSON."),
        unsafe_allow_html=True)
    st.markdown(sb(), unsafe_allow_html=True)
    from modules.week4_slogan import render_slogan
    render_slogan()
    slogans = st.session_state.get("slogans")
    if slogans:
        st.markdown(_slogans_html(slogans), unsafe_allow_html=True)
    st.markdown(eb(), unsafe_allow_html=True)

    # ── COLOUR & ANIMATION ─────────────────────────────────────────────
    st.markdown(_sec_hdr("colour","Step 05–06 · Aesthetics",
        "Colour &amp;<br>animation.",
        "KMeans colour extraction from logo. PyCairo animated logo + tagline GIF.",
        alt=True), unsafe_allow_html=True)
    st.markdown(sb(True), unsafe_allow_html=True)
    from modules.week5_colour import render_colour
    from modules.week6_animation import render_animation
    tc, ta = st.tabs(["Colour Palette Engine", "Animation Studio"])
    with tc: render_colour()
    with ta: render_animation()
    st.markdown(eb(), unsafe_allow_html=True)

    # ── CAMPAIGN & MULTILINGUAL ────────────────────────────────────────
    st.markdown(_sec_hdr("campaign","Step 07–08 · Reach",
        "Campaign &amp;<br>global copy.",
        "Random Forest + GBM predict CTR, ROI, engagement. Gemini API translates to 10+ languages."),
        unsafe_allow_html=True)
    st.markdown(sb(), unsafe_allow_html=True)
    camp = st.session_state.get("campaign")
    if camp and isinstance(camp, dict):
        ctr = camp.get("ctr", camp.get("predicted_ctr", "4.2%"))
        roi = camp.get("roi", camp.get("estimated_roi", "3.1×"))
        eng = camp.get("engagement", camp.get("engagement_rate", "7.8%"))
        st.markdown(_cards([
            ("Predicted CTR",   str(ctr), "↑ Above platform average"),
            ("Estimated ROI",   str(roi), "↑ Strong return signal"),
            ("Engagement Rate", str(eng), "↑ High interaction forecast"),
        ]), unsafe_allow_html=True)
    from modules.week7_campaign import render_campaign
    from modules.week8_multilang import render_multilang
    tcamp, tml = st.tabs(["Campaign Studio", "Multilingual Generator"])
    with tcamp: render_campaign()
    with tml:   render_multilang()
    st.markdown(eb(), unsafe_allow_html=True)

    # ── FEEDBACK ──────────────────────────────────────────────────────
    st.markdown(_sec_hdr("feedback","Step 09 · Intelligence",
        "Feedback &amp;<br>refinement.",
        "Rate your assets. Scores drive model weight updates and recommendation refinement.",
        alt=True), unsafe_allow_html=True)
    st.markdown(sb(True), unsafe_allow_html=True)
    from modules.week9_feedback import render_feedback
    render_feedback()
    st.markdown(eb(), unsafe_allow_html=True)

    # ── BRAND KIT ─────────────────────────────────────────────────────
    st.markdown(_sec_hdr("kit","Step 10 · Export",
        "Your<br>brand kit.",
        "Logo, palette, slogans, campaign copy — everything packaged into one ZIP."),
        unsafe_allow_html=True)
    st.markdown(sb(), unsafe_allow_html=True)
    slogans  = st.session_state.get("slogans")  or []
    fonts    = st.session_state.get("fonts")    or []
    palettes = st.session_state.get("palettes") or []
    langs    = st.session_state.get("translations") or []
    st.markdown(_cards([
        ("Slogans",  str(len(slogans))  if slogans  else "–", "Gemini API · NLTK"),
        ("Fonts",    str(len(fonts))    if fonts    else "–", "KNN recommendation"),
        ("Palettes", str(len(palettes)) if palettes else "–", "KMeans extraction"),
    ]), unsafe_allow_html=True)
    st.markdown(_cards([
        ("Languages", str(len(langs))+"+" if langs else "0", "Multilingual copy"),
        ("Deploy",    "Ready",                                "Streamlit Cloud · GitHub"),
        ("Format",    "ZIP",                                  "SVG · PNG · JSON · TXT · GIF"),
    ]), unsafe_allow_html=True)
    from modules.week10_kit import render_kit
    render_kit()
    st.markdown(eb(), unsafe_allow_html=True)

    # ── FOOTER ────────────────────────────────────────────────────────
    st.markdown(_footer(), unsafe_allow_html=True)


if __name__ == "__main__":
    main()

