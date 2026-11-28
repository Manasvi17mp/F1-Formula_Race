
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="F1 Intelligence",
    page_icon="🏎️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #090b10;
    color: white;
}
[data-testid="stSidebar"] {
    background: #151923;
}
h1, h2, h3 {
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🏎️ F1 INTELLIGENCE")
st.subheader("Race Performance & Analytics Dashboard")

# Load your dataset
df = pd.read_csv("data/f1_race_results.csv")

# Sidebar filters
st.sidebar.title("RACE CONTROL")

season = st.sidebar.selectbox(
    "Select Season",
    sorted(df["Season"].unique())
)

filtered = df[df["Season"] == season]

race = st.sidebar.selectbox(
    "Select Grand Prix",
    ["All Races"] + list(filtered["Grand_Prix"].unique())
)

if race != "All Races":
    filtered = filtered[filtered["Grand_Prix"] == race]

# Dashboard metrics
c1, c2, c3 = st.columns(3)

c1.metric("Total Races", filtered["Grand_Prix"].nunique())
c2.metric("Total Drivers", filtered["Driver"].nunique())
c3.metric("Total Points", int(filtered["Points"].sum()))

st.divider()

# Driver standings
st.header("🏆 Driver Performance")

driver_points = (
    filtered.groupby("Driver")["Points"]
    .sum()
    .reset_index()
    .sort_values("Points", ascending=False)
)

fig = px.bar(
    driver_points,
    x="Driver",
    y="Points",
    color="Points",
    template="plotly_dark",
    title="Points by Driver"
)

st.plotly_chart(fig, use_container_width=True)

# Constructor standings
st.header("🏁 Constructor Performance")

team_points = (
    filtered.groupby("Team")["Points"]
    .sum()
    .reset_index()
    .sort_values("Points", ascending=False)
)

fig2 = px.pie(
    team_points,
    names="Team",
    values="Points",
    hole=0.45,
    template="plotly_dark",
    title="Constructor Points Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# Results
st.header("📊 Race Results")
st.dataframe(filtered, use_container_width=True)

st.download_button(
    "Download Race Data",
    filtered.to_csv(index=False),
    "f1_results.csv",
    "text/csv"
)
