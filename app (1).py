import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.set_page_config(page_title="Education Data Portal", layout="wide")

def run_query(q):
    with sqlite3.connect('literacy_study.db') as conn:
        return pd.read_sql_query(q, conn)

st.sidebar.title("Dashboard Menu")
page = st.sidebar.radio("Select View", ["SQL Executor", "EDA Visuals", "Country Profiles"])

if page == "SQL Executor":
    st.title("🔍 SQL Query Executor")
    query = st.text_area("SQL Query", "SELECT * FROM master_df LIMIT 10")
    if st.button("Run"):
        try:
            df = run_query(query)
            st.dataframe(df, use_container_width=True)
        except Exception as e:
            st.error(f"SQL Error: {e}")

elif page == "EDA Visuals":
    st.title("📈 Global Trends")
    df = run_query("SELECT Year, AVG(Adult_Lit) as Avg_Lit FROM master_df GROUP BY Year")
    fig = px.line(df, x='Year', y='Avg_Lit', title="Global Literacy Progress (2000-2020)")
    st.plotly_chart(fig, use_container_width=True)

elif page == "Country Profiles":
    st.title("🌍 Country Profile")
    countries = run_query("SELECT DISTINCT Country FROM master_df ORDER BY Country")['Country'].tolist()
    choice = st.selectbox("Pick a Country", countries)
    if choice:
        df_c = run_query(f"SELECT * FROM master_df WHERE Country = '{choice}' ORDER BY Year")
        st.metric("Latest Literacy Rate", f"{df_c.iloc[-1]['Adult_Lit']}%")
        st.plotly_chart(px.area(df_c, x='Year', y='Adult_Lit', title=f"Trend for {choice}"), use_container_width=True)
