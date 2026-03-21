import streamlit as st
import pandas as pd

st.title("Global Coffee Explorer ☕")

@st.cache_data
def load_data():
    return pd.read_csv("data/coffee_enriched.csv")

df = load_data()

st.write("Welcome to the Coffee Explorer. Here is the raw data that was collected and cleaned:")
df

st.subheader("Average Rating by Region")
# Group the data by new 'region' column
region_stats = df.groupby("region")["rating"].mean().round(2)

# plot average rating by region
st.bar_chart(region_stats, x_label="Region", y_label="Average Rating")

st.divider()
st.subheader("Deep Dive: Filter by Region")

unique_regions = df["region"].dropna().unique()

selected_region = st.selectbox("Choose a Region to explore:", unique_regions)

filtered_df = df.loc[df["region"] == selected_region]

st.write(f"Showing coffees from: {selected_region}")
filtered_df