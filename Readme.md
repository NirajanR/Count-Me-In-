🎯 Count Me In
Find where to launch first in New England. Count Me In sizes a consumer market county by county using live U.S. Census data, then ranks every county on market size, competition and store access.

Live app: https://count-me-in.streamlit.app

What it does
Count – pulls the number of people (or households) in your target segment for every county in a New England state, from the Census American Community Survey.
Size – turns that segment into TAM, SAM and SOM using your own spending and market-share assumptions.
Rank – scores each county on year-1 revenue, competitor density and outlet access, with weights you control.
Features
Product presets – Chocolate, Coffee, Car or Custom. Each preset fills in realistic spending and reach defaults and counts the right competitor and outlet stores (Census NAICS codes). Custom lets you enter your own codes.
Person or household view – count individuals by age, or households by householder age and household income.
6 New England states – MA, CT, ME, NH, RI, VT (Connecticut shown by planning region).
Year-1 SOM with a ramp – market share grows from a starting share to a target over a chosen number of months, then holds.
Weighted county ranking with a sorted bar chart and a one-line takeaway.
Help tooltips on every input, with chocolate vs car examples.
CSV download of the ranked results.
Mobile friendly – stacked layout and a "Set assumptions" button on phones.
How the numbers work
Metric	Formula
TAM	segment size × purchases per year × price
SAM	TAM × coverage % × product fit %
Year-1 avg share	((start + target) / 2 × ramp months + target × (12 − ramp months)) / 12
SOM	SAM × year-1 avg share
Score	weighted mix of min-max scaled SOM, competitors per 1,000 people (lower is better) and outlets per 1,000 people
Sanity check: for new cars in Connecticut (ages 25–44, 0.06 purchases/person/yr, $48,000), the app gives a TAM of about $2.6B, in line with a top-down estimate from national sales.

Data sources
U.S. Census Bureau, American Community Survey 5-year 2023 – B01003 (population), B01001 (sex by age), B19037 (householder age by household income)
U.S. Census Bureau, County Business Patterns 2022 – establishment counts by NAICS code
Limitations
Spending, coverage, fit and share are user assumptions, not measured data.
The Census hides store counts in some small counties for privacy; those show as 0 and can flatter a county's competition score.
Purchases per year don't change with price (no price elasticity yet).
In household mode, "18–24" means householders under 25.
Built with
Python · Streamlit · pandas · Altair · Census API

Run it locally
git clone https://github.com/NirajanR/count-me-in.git
cd count-me-in
pip install -r requirements.txt
Add a free Census API key to .streamlit/secrets.toml:

CENSUS_API_KEY = "your-key-here"
Then run:

streamlit run app.py
Built by Nirajan as a market-entry analytics project.

