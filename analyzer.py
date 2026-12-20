import streamlit as st
import requests
import pandas as pd
import altair as alt
import streamlit.components.v1 as components
st.page_link("home.py", label="Back to Home", icon="🏠")
st.markdown("""
<style>
[data-testid="stMainBlockContainer"] {max-width: 1200px; padding-top: 5.5rem;}
.page-head {
  background: linear-gradient(120deg, #0B2545, #1F4E79);
  border-radius: 18px; padding: 34px 40px; margin-bottom: 24px;
}
.page-head .pill {
  display:inline-block; background:rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.35);
  color:white; padding:4px 12px; border-radius:999px; font-size:12px; letter-spacing:0.5px;
}
.page-head h1 {color:white; font-size:40px; margin:10px 0 4px 0; padding:0;}
.page-head p {color:rgba(255,255,255,0.85); font-size:17px; margin:0;}
[data-testid="stMetric"] {
  background: white; border: 1px solid #E3E8EF; border-left: 6px solid #1F4E79;
  border-radius: 14px; padding: 18px 22px; box-shadow: 0 4px 14px rgba(11,37,69,0.08);
}
[data-testid="stMetricLabel"] p {color:#5A6B7D; font-size:15px; font-weight:600;}
[data-testid="stMetricValue"] {color:#0B2545; font-weight:800;}
[data-testid="stAlert"] {border-radius: 14px;}
h3 {color:#0B2545;}
@media (min-width: 641px) {
  [data-testid="stElementContainer"]:has(iframe), .element-container:has(iframe) {display:none;}
}
@keyframes slideUp {from {opacity:0; transform:translateY(30px);} to {opacity:1; transform:none;}}
[data-testid="stAlertContainer"], [data-testid="stMetric"], [data-testid="stDataFrame"],
[data-testid="stVegaLiteChart"], [data-testid="stHeading"] {animation: slideUp 0.6s ease-out both;}
[data-testid="column"]:nth-child(1) [data-testid="stMetric"], [data-testid="stColumn"]:nth-child(1) [data-testid="stMetric"] {animation-delay: 0.15s;}
[data-testid="column"]:nth-child(2) [data-testid="stMetric"], [data-testid="stColumn"]:nth-child(2) [data-testid="stMetric"] {animation-delay: 0.30s;}
[data-testid="column"]:nth-child(3) [data-testid="stMetric"], [data-testid="stColumn"]:nth-child(3) [data-testid="stMetric"] {animation-delay: 0.45s;}
[data-testid="stDataFrame"] {animation-delay: 0.6s;}
[data-testid="stVegaLiteChart"] {animation-delay: 0.8s;}
@media (max-width: 768px) {
  [data-testid="stMainBlockContainer"] {padding: 4.5rem 1rem 2rem 1rem;}
  .page-head {padding: 22px 20px; border-radius: 14px; margin-bottom: 16px;}
  .page-head h1 {font-size: 28px;}
  .page-head p {font-size: 15px;}
  [data-testid="stMetric"] {padding: 14px 16px; margin-bottom: 4px;}
  [data-testid="stMetricValue"] {font-size: 26px !important;}
  [data-testid="stMetricLabel"] p {font-size: 13px;}
  [data-testid="stAlert"] p {font-size: 14px;}
  [data-testid="stDataFrame"] {font-size: 13px;}
  h3 {font-size: 22px;}
}
</style>
<div class="page-head">
  <span class="pill">ANALYZER</span>
  <h1>Size your market</h1>
  <p>Set your assumptions in the sidebar, then click Run analysis.</p>
</div>
""", unsafe_allow_html=True)
key = st.secrets["CENSUS_API_KEY"]
url = "https://api.census.gov/data/2023/acs/acs5"
age_bands = {
    "18-24": [7, 8, 9, 10, 31, 32, 33, 34],
    "25-44": [11, 12, 13, 14, 35, 36, 37, 38],
    "45-64": [15, 16, 17, 18, 19, 39, 40, 41, 42, 43],
    "65+":   [20, 21, 22, 23, 24, 25, 44, 45, 46, 47, 48, 49],
}
# Household table B19037: each age group has a block of 16 income columns.
# hh_base = column just before each block; income_bands = which of the 16 to add up.
hh_base = {"18-24": 2, "25-44": 19, "45-64": 36, "65+": 53}
income_bands = {
    "All incomes": range(1, 17),
    "Under $50k": range(1, 10),
    "$50k-$100k": range(10, 13),
    "$100k-$150k": range(13, 15),
    "$150k+": range(15, 17),
}
states = {"Massachusetts": "25", "Connecticut": "09", "Maine": "23",
          "New Hampshire": "33", "Rhode Island": "44", "Vermont": "50"}
 
# Product presets: default inputs + which store types count as competitors / outlets (Census NAICS codes)
presets = {
    "Chocolate": {"person": 52.0, "household": 120.0, "price": 2.0, "coverage": 80, "fit": 90,
                  "comp": "445292", "comp_name": "candy stores", "out": "4451", "out_name": "grocery stores"},
    "Coffee":    {"person": 200.0, "household": 400.0, "price": 4.0, "coverage": 70, "fit": 60,
                  "comp": "722515", "comp_name": "coffee and snack shops", "out": "4451", "out_name": "grocery stores"},
    "Car":       {"person": 0.06, "household": 0.13, "price": 48000.0, "coverage": 30, "fit": 40,
                  "comp": "441110", "comp_name": "new car dealers", "out": "4413", "out_name": "auto parts stores"},
    "Custom":    {"person": 1.0, "household": 2.0, "price": 10.0, "coverage": 60, "fit": 70,
                  "comp": "445292", "comp_name": "competitor stores", "out": "4451", "out_name": "outlet stores"},
}
 
st.sidebar.header("1. Market")
product = st.sidebar.selectbox("Product", list(presets.keys()),
    help="Pick a product to pre-fill sensible spending and reach numbers, and to count the right competitor and outlet stores. You can still change every number. Custom lets you type your own Census NAICS store codes.")
pre = presets[product]
state = st.sidebar.selectbox("State", list(states.keys()),
    help="The New England state to analyze. Results are shown county by county (planning regions in Connecticut).")
fips = states[state]
band = st.sidebar.selectbox("Age band", list(age_bands.keys()), index=1,
    help="Who your customers are. Only people in this age group are counted. Chocolate: most bands work. Car: 25-44 and 45-64 buy the most.")
unit = st.sidebar.radio("Count by", ["Person", "Household"], horizontal=True,
    help="Person: every individual in the age band. Household: homes where the head of household is in the age band, which lets you filter by income. Use Household for shared purchases like cars, furniture or groceries.")
if unit == "Household":
    income = st.sidebar.selectbox("Household income", list(income_bands.keys()),
        help="Yearly income of the whole household. Chocolate: All incomes. New car: $100k+ households buy most new cars. (For households, 18-24 means head of household under 25.)")
 
st.sidebar.header("2. Spending")
purchases = st.sidebar.number_input(f"Purchases per {unit.lower()} per year", min_value=0.0,
    value=pre[unit.lower()], format="%.2f", key=f"purchases_{product}_{unit}",
    help="How often one person or household buys. Chocolate bar: ~52 per person. New car: ~0.06 per person, or ~0.13 per household.")
price = st.sidebar.number_input("Price per purchase ($)", min_value=0.0, value=pre["price"], key=f"price_{product}",
    help="Average price paid each time. Chocolate bar: ~$2. Coffee: ~$4. New car: ~$48,000. Used car: ~$26,000.")
 
st.sidebar.header("3. Reach")
coverage = st.sidebar.slider("Coverage (%)", 0, 100, pre["coverage"], key=f"coverage_{product}",
    help="Share of the segment you can actually reach through stores, delivery or dealers. Chocolate: ~80%, sold almost everywhere. Car: ~30%, buyers need a dealer nearby.")
fit = st.sidebar.slider("Product fit (%)", 0, 100, pre["fit"], key=f"fit_{product}",
    help="Share of the reachable segment who would realistically buy this kind of product. Chocolate: ~90%, almost everyone eats it. Car: ~40%, many already own one or don't drive.")
 
st.sidebar.header("4. Market share")
target = st.sidebar.slider("Target market share (%)", 0.0, 20.0, 4.0, step=0.5,
    help="Share of SAM you aim to win once established. New chocolate brand: 1-5%. New car brand: under 1%.")
ramp = st.sidebar.slider("Months to reach target", 1, 12, 6,
    help="How long it takes to grow from your starting share to your target. Share rises evenly over these months, then holds.")
start = st.sidebar.slider("Starting share (%)", 0.0, 20.0, 0.0, step=0.5,
    help="Your share on day one. Use 0 for a brand-new product, or higher if you already sell in this market.")
 
st.sidebar.header("5. Ranking")
w_som = st.sidebar.slider("Weight: SOM", 0, 100, 50,
    help="How much a county's year-1 revenue counts toward its score. Higher = favour bigger markets.")
w_comp = st.sidebar.slider("Weight: low competition", 0, 100, 25,
    help="How much fewer competitors per 1,000 people counts. Higher = favour less crowded counties.")
w_out = st.sidebar.slider("Weight: outlet access", 0, 100, 25,
    help="How much more stores per 1,000 people counts. Higher = favour counties where your product is easy to stock.")
min_segment = st.sidebar.number_input("Minimum people in segment" if unit == "Person" else "Minimum households in segment", min_value=0, value=10000, step=1000,
    help="Counties with fewer than this are dropped, so tiny counties don't top the ranking on per-person numbers alone.")
 
comp_code, out_code = pre["comp"], pre["out"]
comp_name, out_name = pre["comp_name"], pre["out_name"]
if product == "Custom":
    comp_code = st.sidebar.text_input("Competitor NAICS code", pre["comp"],
        help="Census industry code for stores that compete with you. Look codes up at census.gov/naics. Example: 722515 = coffee shops.")
    out_code = st.sidebar.text_input("Outlet NAICS code", pre["out"],
        help="Census industry code for stores where your product is sold. Example: 4451 = grocery stores.")
 
if st.sidebar.button("Run analysis", type="primary", width="stretch",
    help="Calculates results using your current settings. After the first run, changes update automatically."):
    st.session_state.run = True
    st.session_state.hide_sidebar = True
 
# Mobile only: a button that opens the hidden sidebar
components.html("""
<style>
  body {margin:0; font-family:"Source Sans Pro",sans-serif;}
  button {display:none; width:100%; padding:14px; border:none; border-radius:12px;
          background:#1F4E79; color:white; font-size:17px; font-weight:600;}
  @media (max-width: 640px) { button {display:block;} }
</style>
<button onclick="
  const d = window.parent.document;
  const b = d.querySelector('[data-testid=stExpandSidebarButton]')
         || d.querySelector('[data-testid=stSidebarCollapsedControl] button');
  if (b) b.click();
">⚙️ Set assumptions</button>
""", height=56)
 
if not st.session_state.get("run"):
    st.info("👈 Set your assumptions in the sidebar, then click **Run analysis**.")
    st.stop()
# Fold the sidebar away right after Run analysis is clicked
if st.session_state.pop("hide_sidebar", False):
    components.html("""
    <script>
      const d = window.parent.document;
      const b = d.querySelector('[data-testid=stSidebarCollapseButton] button')
             || d.querySelector('[data-testid=stSidebar] button[kind=header]');
      if (b) b.click();
    </script>
    """, height=0)
avg_share = ((start + target) / 2 * ramp + target * (12 - ramp)) / 12
status_box = st.empty()
status = status_box.status("Counting your customers...", expanded=False)
if unit == "Person":
    age_cols = [f"B01001_{n:03d}E" for n in age_bands[band]]
else:
    age_cols = [f"B19037_{hh_base[band] + i:03d}E" for i in income_bands[income]]
params = {"get": "NAME,B01003_001E," + ",".join(age_cols), "for": "county:*", "in": f"state:{fips}", "key": key}
response = requests.get(url, params=params)
data = response.json()
df = pd.DataFrame(data[1:], columns=data[0])
df = df.rename(columns={"NAME": "County", "B01003_001E": "Population"})
df["Population"] = df["Population"].astype(int)
df[age_cols] = df[age_cols].astype(int)
df["Segment"] = df[age_cols].sum(axis=1)
df["TAM ($)"] = df["Segment"] * purchases * price
df["SAM ($)"] = df["TAM ($)"] * coverage / 100 * fit / 100
df["SOM ($)"] = df["SAM ($)"] * avg_share / 100
status.update(label="Checking competitors and stores...")
def get_estab(naics):
    p = {"get": "ESTAB", "for": "county:*", "in": f"state:{fips}", "NAICS2017": naics, "key": key}
    r = requests.get("https://api.census.gov/data/2022/cbp", params=p)
    if r.status_code != 200 or not r.text.strip():
        return pd.DataFrame({"county": [], "ESTAB": []})
    d = r.json()
    out = pd.DataFrame(d[1:], columns=d[0])
    out["ESTAB"] = out["ESTAB"].astype(int)
    return out[["county", "ESTAB"]]
 
comp = get_estab(comp_code).rename(columns={"ESTAB": "Competitors"})
outlets = get_estab(out_code).rename(columns={"ESTAB": "Outlets"})
df = df.merge(comp, on="county", how="left")
df = df.merge(outlets, on="county", how="left")
df["Competitors"] = df["Competitors"].fillna(0).astype(int)
df["Outlets"] = df["Outlets"].fillna(0).astype(int)
df = df[df["Segment"] >= min_segment]
df["Comp per 1k"] = df["Competitors"] / df["Population"] * 1000
df["Outlets per 1k"] = df["Outlets"] / df["Population"] * 1000
 
status.update(label="Ranking counties...")
def scale(col):
    return (col - col.min()) / (col.max() - col.min())
 
df["Score"] = (w_som * scale(df["SOM ($)"])
               + w_comp * (1 - scale(df["Comp per 1k"]))
               + w_out * scale(df["Outlets per 1k"])) / (w_som + w_comp + w_out) * 100
df = df.sort_values("Score", ascending=False)
df["County"] = df["County"].str.replace(f", {state}", "")
df["County"] = df["County"].str.replace(" Planning Region", "")
status_box.empty()  # progress box disappears once results are ready
best = df.iloc[0]
st.success(f"Top county: **{best['County']}**, with a score of {best['Score']:.0f} and year-1 SOM of ${best['SOM ($)']:,.0f}")
 
c1, c2, c3 = st.columns(3)
c1.metric("Total TAM", f"${df['TAM ($)'].sum():,.0f}")
c2.metric("Total SAM", f"${df['SAM ($)'].sum():,.0f}")
c3.metric("Total SOM (year 1)", f"${df['SOM ($)'].sum():,.0f}")
seg_label = "Segment (people)" if unit == "Person" else "Segment (households)"
df = df.rename(columns={"Segment": seg_label})
cols = ["County", "Score", "Population", seg_label, "TAM ($)", "SAM ($)", "SOM ($)", "Competitors", "Outlets"]
config = {c: st.column_config.NumberColumn(format="localized") for c in cols[1:]}
config["County"] = st.column_config.TextColumn(width="medium")
st.dataframe(df[cols].round(0), hide_index=True, column_config=config)
st.caption(f"Competitors = {comp_name} (NAICS {comp_code}), outlets = {out_name} (NAICS {out_code}), from Census County Business Patterns 2022. "
           "The Census hides store counts in some counties for privacy, and those show as 0.")
st.download_button("⬇️ Download results (CSV)", df[cols].round(0).to_csv(index=False),
                   file_name=f"count_me_in_{state.lower().replace(' ', '_')}.csv", mime="text/csv")
st.subheader("County ranking")
chart = alt.Chart(df).mark_bar().encode(
    x="Score",
    y=alt.Y("County", sort="-x"),
    color=alt.Color("Score", scale=alt.Scale(scheme="blues"), legend=None),
)
st.altair_chart(chart, width="stretch")
