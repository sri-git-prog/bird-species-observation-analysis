"""
Bird Species Observation Analysis - Streamlit Dashboard
Run with: streamlit run app.py
"""
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# --- Page setup ---
st.set_page_config(page_title="Bird Species Observation Analysis", layout="wide")
st.title("Bird Species Observation Analysis")
st.caption("Forest vs Grassland habitats | May-July 2018 | 11 National Park units")

# --- Load data from SQLite ---
@st.cache_data
def load_data():
    conn = sqlite3.connect('bird_observations.db')
    df = pd.read_sql("SELECT * FROM bird_observations", conn)
    conn.close()
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# --- Sidebar filters ---
st.sidebar.header("Filters")

habitat_filter = st.sidebar.multiselect(
    "Habitat Type",
    options=df['Location_Type'].unique(),
    default=df['Location_Type'].unique()
)

admin_unit_filter = st.sidebar.multiselect(
    "Admin Unit (Park)",
    options=sorted(df['Admin_Unit_Code'].unique()),
    default=sorted(df['Admin_Unit_Code'].unique())
)

season_filter = st.sidebar.multiselect(
    "Season",
    options=df['Season'].unique(),
    default=df['Season'].unique()
)

# --- Apply filters ---
filtered_df = df[
    (df['Location_Type'].isin(habitat_filter)) &
    (df['Admin_Unit_Code'].isin(admin_unit_filter)) &
    (df['Season'].isin(season_filter))
]

# --- KPI row ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Observations", f"{len(filtered_df):,}")
col2.metric("Unique Species", filtered_df['Common_Name'].nunique())
col3.metric("Admin Units", filtered_df['Admin_Unit_Code'].nunique())
col4.metric("Watchlist Species Sightings", int(filtered_df['PIF_Watchlist_Status'].sum()))

st.divider()

# --- Row 1: Top species + Habitat split ---
c1, c2 = st.columns(2)

with c1:
    st.subheader("Top 10 Most Observed Species")
    top_species = filtered_df['Common_Name'].value_counts().head(10).reset_index()
    top_species.columns = ['Species', 'Observations']
    fig1 = px.bar(top_species, x='Observations', y='Species', orientation='h')
    fig1.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("Observations by Habitat Type")
    habitat_counts = filtered_df['Location_Type'].value_counts().reset_index()
    habitat_counts.columns = ['Habitat', 'Observations']
    fig2 = px.pie(habitat_counts, names='Habitat', values='Observations', hole=0.4)
    st.plotly_chart(fig2, use_container_width=True)

# --- Row 2: Species richness by park + Season trend ---
c3, c4 = st.columns(2)

with c3:
    st.subheader("Species Richness by Admin Unit")
    richness = filtered_df.groupby('Admin_Unit_Code')['Common_Name'].nunique().sort_values(ascending=False).reset_index()
    richness.columns = ['Admin Unit', 'Unique Species']
    fig3 = px.bar(richness, x='Admin Unit', y='Unique Species')
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    st.subheader("Observations Over Time")
    daily = filtered_df.groupby(filtered_df['Date'].dt.date).size().reset_index(name='Observations')
    fig4 = px.line(daily, x='Date', y='Observations')
    st.plotly_chart(fig4, use_container_width=True)

# --- Row 3: Weather conditions ---
c5, c6 = st.columns(2)

with c5:
    st.subheader("Temperature Distribution During Observations")
    fig5 = px.histogram(filtered_df, x='Temperature', nbins=30)
    st.plotly_chart(fig5, use_container_width=True)

with c6:
    st.subheader("Conservation Status Breakdown")
    status_data = pd.DataFrame({
        'Status': ['PIF Watchlist', 'Regional Stewardship'],
        'Count': [filtered_df['PIF_Watchlist_Status'].sum(), filtered_df['Regional_Stewardship_Status'].sum()]
    })
    fig6 = px.bar(status_data, x='Status', y='Count')
    st.plotly_chart(fig6, use_container_width=True)

# --- Raw data view ---
st.divider()
with st.expander("View Filtered Raw Data"):
    st.dataframe(filtered_df)
