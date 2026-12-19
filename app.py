
import streamlit as st
st.title("Market Size App")
st.write("Size any consumer segment in New England.")
import requests

key = st.secrets["CENSUS_API_KEY"]
url = "https://api.census.gov/data/2023/acs/acs5"
params = {"get": "NAME,B01003_001E", "for": "county:*", "in": "state:25", "key": key}

response = requests.get(url, params=params)
st.write(response.status_code)
st.write(response.text)
