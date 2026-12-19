# 🎯 Count Me In

**Size any consumer segment in New England, and find where to launch first.**

🔗 **Live app:** https://count-me-in.streamlit.app

Pick a state, an age group and a product's spending pattern. Count Me In pulls live U.S. Census data, sizes the market county by county, and ranks where a new product has the best shot.

## Why I built it
Working through a market-entry question for Go Taxi (Kathmandu to Pokhara) taught me that "is this market big enough?" usually gets answered with guesswork. This app turns that question into data and a few sliders.

## How the numbers work
| Metric | Formula |
|---|---|
| **TAM** (Total Addressable Market) | people in segment × purchases per year × price |
| **SAM** (Serviceable Available Market) | TAM × coverage % × product fit % |
| **SOM** (Serviceable Obtainable Market) | SAM × average year-1 market share (linear ramp from start to target share) |

**County score (0–100):** weighted mix of SOM, low competition (stores per 1,000 people) and outlet access (grocery stores per 1,000 people), each min-max scaled. Weights are adjustable.

## Data sources
- **Population by age:** U.S. Census Bureau, American Community Survey 5-year (2023), table B01001
- **Competitors & outlets:** U.S. Census Bureau, County Business Patterns (2022), NAICS 445292 (confectionery stores) and 4451 (grocery stores)

## Limitations
- The Census suppresses store counts in some counties for privacy. These show as 0, which can make competition look lower than it is.
- Spending, coverage, fit and share are user assumptions, not measured data.
- Competitor and outlet codes are set up for a snack/confectionery example.

## Built with
Python · Streamlit · pandas · Altair · Census API

## Run it locally
```
pip install -r requirements.txt
streamlit run app.py
```
Add your free Census API key to `.streamlit/secrets.toml` as `CENSUS_API_KEY = "your-key"`.