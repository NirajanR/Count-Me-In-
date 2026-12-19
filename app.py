
import streamlit as st
import requests
import pandas as pd
st.title("Market Size App")
st.write("Size any consumer segment in New England.")
key = st.secrets["CENSUS_API_KEY"]
url = "https://api.census.gov/data/2023/acs/acs5"
age_cols = ["B01001_011E", "B01001_012E", "B01001_013E", "B01001_014E",
            "B01001_035E", "B01001_036E", "B01001_037E", "B01001_038E"]
params = {"get": "NAME,B01003_001E," + ",".join(age_cols), "for": "county:*", "in": "state:25", "key": key}
response = requests.get(url, params=params)
data = response.json()
df = pd.DataFrame(data[1:], columns=data[0])
df = df.rename(columns={"NAME": "County", "B01003_001E": "Population"})
df["Population"] = df["Population"].astype(int)
df[age_cols] = df[age_cols].astype(int)
df["Age 25-44"] = df[age_cols].sum(axis=1)
df = df.sort_values("Population", ascending=False)
df["County"] = df["County"].str.replace(", Massachusetts", "")
st.dataframe(df[["County", "Population", "Age 25-44"]], hide_index=True)


