
import streamlit as st
import requests
import pandas as pd

key = st.secrets["CENSUS_API_KEY"]
url = "https://api.census.gov/data/2023/acs/acs5"
params = {"get": "NAME,B01003_001E", "for": "county:*", "in": "state:25", "key": key}

response = requests.get(url, params=params)
data = response.json()
df = pd.DataFrame(data[1:], columns=data[0])
df = df.rename(columns={"NAME": "County", "B01003_001E": "Population"})
df["Population"] = df["Population"].astype(int)
df = df.sort_values("Population", ascending=False)
df["County"] = df["County"].str.replace(", Massachusetts", "")
st.dataframe(df[["County", "Population"]], hide_index=True)

