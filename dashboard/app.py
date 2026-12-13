
import numpy as np
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AirScope Dashboard", page_icon="🌍", layout="wide")

st.markdown("""
<style>
.stApp {
    background-color: #111827;
}
h1, h2, h3, p, label, span, div {
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🌍 AirScope")
st.subheader("Air Quality Monitoring and Pollution Trend Analysis")

DATA_PATH = "data/processed/airscope_cleaned.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(
        DATA_PATH,
        usecols=["nam_0", "city", "date", "pm25"]
    )
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_data()

st.sidebar.header("Dashboard Filters")

countries = ["All Countries"] + sorted(df["nam_0"].unique().tolist())
selected_country = st.sidebar.selectbox("Select Country", countries)

if selected_country != "All Countries":
    filtered_df = df[df["nam_0"] == selected_country]
else:
    filtered_df = df

total_records = len(filtered_df)
total_cities = filtered_df["city"].nunique()
total_countries = filtered_df["nam_0"].nunique()
average_pm25 = filtered_df["pm25"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", f"{total_records:,}")
col2.metric("Total Cities", f"{total_cities:,}")
col3.metric("Countries", total_countries)
col4.metric("Average PM2.5", f"{average_pm25:.2f}")

st.divider()

st.subheader("Average PM2.5 by Country")

country_data = filtered_df.groupby("nam_0")["pm25"].mean().reset_index()

fig1 = px.bar(
    country_data,
    x="nam_0",
    y="pm25",
    color="nam_0",
    title="Country-wise Average PM2.5"
)

st.plotly_chart(fig1, use_container_width=True)

st.subheader("Monthly Pollution Trend")

monthly_data = filtered_df.set_index("date").resample("ME")["pm25"].mean().reset_index()

fig2 = px.line(
    monthly_data,
    x="date",
    y="pm25",
    markers=True,
    title="Monthly Average PM2.5"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Top 10 Most Polluted Cities")

city_data = (
    filtered_df.groupby(["nam_0", "city"])["pm25"]
    .mean()
    .reset_index()
    .sort_values("pm25", ascending=False)
    .head(10)
)

fig3 = px.bar(
    city_data,
    x="pm25",
    y="city",
    color="nam_0",
    orientation="h",
    title="Top 10 Cities by Average PM2.5"
)

st.plotly_chart(fig3, use_container_width=True)

st.subheader("Pollution Distribution")

counts, bins = np.histogram(filtered_df["pm25"], bins=50)

histogram_data = pd.DataFrame({
    "PM2.5 Range": [
        f"{bins[i]:.1f} - {bins[i+1]:.1f}"
        for i in range(len(bins)-1)
    ],
    "Number of Records": counts
})

fig4 = px.bar(
    histogram_data,
    x="PM2.5 Range",
    y="Number of Records",
    title="Distribution of PM2.5 Values"
)

st.plotly_chart(fig4, use_container_width=True)

st.caption("AirScope | Big Data Analytics Project")
 