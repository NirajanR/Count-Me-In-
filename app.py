
import streamlit as st
import requests
import pandas as pd
st.title("Market Size App")
st.write("Size any consumer segment in New England.")
key = st.secrets["CENSUS_API_KEY"]
url = "https://api.census.gov/data/2023/acs/acs5"
age_bands = {
    "18-24": [7, 8, 9, 10, 31, 32, 33, 34],
    "25-44": [11, 12, 13, 14, 35, 36, 37, 38],
    "45-64": [15, 16, 17, 18, 19, 39, 40, 41, 42, 43],
    "65+":   [20, 21, 22, 23, 24, 25, 44, 45, 46, 47, 48, 49],
}
band = st.sidebar.selectbox("Age band", list(age_bands.keys()), index=1)
age_cols = [f"B01001_{n:03d}E" for n in age_bands[band]]
params = {"get": "NAME,B01003_001E," + ",".join(age_cols), "for": "county:*", "in": "state:25", "key": key}
response = requests.get(url, params=params)
data = response.json()
df = pd.DataFrame(data[1:], columns=data[0])
df = df.rename(columns={"NAME": "County", "B01003_001E": "Population"})
df["Population"] = df["Population"].astype(int)
df[age_cols] = df[age_cols].astype(int)
df["Segment"] = df[age_cols].sum(axis=1)
df = df.sort_values("Population", ascending=False)
df["County"] = df["County"].str.replace(", Massachusetts", "")
st.dataframe(df[["County", "Population", "Segment"]], hide_index=True)


