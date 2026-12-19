import streamlit as st
import base64

@st.cache_data
def load(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

img = load("hero.jpg")
vid = load("hero.mp4")

st.markdown(f"""
<style>
.stApp {{
  background: url("data:image/jpeg;base64,{img}") center / cover fixed;
}}
#bg-video {{
  position: fixed; top: 0; left: 0;
  width: 100vw; height: 100vh;
  object-fit: cover; z-index: -2;
}}
#bg-tint {{
  position: fixed; top: 0; left: 0;
  width: 100vw; height: 100vh;
  background: linear-gradient(rgba(11,37,69,0.55), rgba(11,37,69,0.75));
  z-index: -1;
}}
[data-testid="stMain"] {{position: relative; z-index: 2; background: transparent;}}
[data-testid="stHeader"] {{background: transparent;}}
[data-testid="stHeader"] * {{color: white;}}
[data-testid="stMain"] h1, [data-testid="stMain"] h3, [data-testid="stMain"] p {{color: white;}}
[data-testid="stSidebar"] {{background: #FFFFFF; z-index: 3; border-right: 1px solid #E3E8EF;
  box-shadow: 4px 0 24px rgba(0,0,0,0.25);}}
[data-testid="stSidebar"] * {{color: #0B2545 !important;}}
[data-testid="stMainBlockContainer"] {{max-width: 1150px; padding-top: 3rem;}}
.hero {{padding: 90px 0 30px 0; text-align: center;}}
.hero p {{margin-left: auto; margin-right: auto;}}
[data-testid="stMain"] .stButton button {{padding: 14px 36px; font-size: 18px; font-weight: 600; border-radius: 12px;}}
.footer {{text-align:center; color:rgba(255,255,255,0.7) !important; font-size:14px; margin:60px 0 20px 0;}}
.pill {{display:inline-block; background:rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.35);
  color:white; padding:6px 14px; border-radius:999px; font-size:14px; letter-spacing:0.5px; margin-bottom:18px;}}
.cards {{display:grid; grid-template-columns:repeat(3,1fr); gap:24px; margin-top:10px;}}
.card {{background:white; border-radius:16px; padding:26px; box-shadow:0 10px 30px rgba(0,0,0,0.25);}}
.card .head {{display:flex; align-items:center; gap:16px; margin-bottom:14px;}}
.card .num {{width:64px; height:64px; line-height:64px; text-align:center; flex-shrink:0;
  border-radius:16px; background:#1F4E79; color:white !important; font-weight:800; font-size:32px;}}
.card h4 {{color:#0B2545 !important; margin:0; padding:0; font-size:26px; font-weight:700;}}
.card p {{color:#3A4A5C !important; font-size:17px; line-height:1.5; margin:0;}}
.section-title {{color:white; font-size:30px; font-weight:700; margin:90px 0 24px 0; text-align:center;}}
.hero h1 {{font-size: 72px; margin: 0; padding: 0;}}
.hero p {{font-size: 22px; max-width: 700px;}}
@media (max-width: 768px) {{
  .hero {{padding: 50px 0 10px 0;}}
  .hero h1 {{font-size: 42px;}}
  .hero p {{font-size: 18px;}}
  .pill {{font-size: 11px; margin-top: 20px;}}
  .cards {{grid-template-columns: 1fr; gap: 16px;}}
  .card .num {{width: 52px; height: 52px; line-height: 52px; font-size: 26px;}}
  .card h4 {{font-size: 22px;}}
  .section-title {{margin-top: 50px;}}
}}
</style>
<video id="bg-video" autoplay muted loop playsinline poster="data:image/jpeg;base64,{img}">
  <source src="data:video/mp4;base64,{vid}" type="video/mp4">
</video>
<div id="bg-tint"></div>
<div class="hero">
  <span class="pill">MARKET SIZING · NEW ENGLAND</span>
  <h1>🎯 Count Me In</h1>
  <p>Find where to launch first in New England. Live Census data, your assumptions, one ranked answer.</p>
</div>
""", unsafe_allow_html=True)

_, mid, _ = st.columns([2, 1, 2])
if mid.button("Start sizing →", type="primary", width="stretch"):
    st.switch_page("analyzer.py")

st.markdown("""
<div class="section-title">How it works</div>
<div class="cards">
  <div class="card"><div class="head"><div class="num">1</div><h4>Count</h4></div>
    <p>People in your age segment, county by county, from live Census data.</p></div>
  <div class="card"><div class="head"><div class="num">2</div><h4>Size</h4></div>
    <p>Turn them into TAM, SAM and SOM using your own spending and share assumptions.</p></div>
  <div class="card"><div class="head"><div class="num">3</div><h4>Rank</h4></div>
    <p>Score every county on market size, competition and store access.</p></div>
</div>
<div class="footer">Data: U.S. Census Bureau, ACS 5-year 2023 and County Business Patterns 2022 · Built with Python and Streamlit</div>
""", unsafe_allow_html=True)