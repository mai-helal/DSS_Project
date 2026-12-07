import streamlit as st
import pandas as pd
import numpy as np
import techniques

st.set_page_config(page_title="Al Nile Recycling DSS", layout="wide")
st.title("Al Nile Recycling")
st.header("Decision Support System Dashboard")
st.markdown("---")

col1, col2, col3, col4 = st.columns(4)
col1.metric(label="Alternatives", value="4")
col2.metric(label="Criteria", value="6")
col3.metric(label="Techniques", value="2")
col4.metric(label="Best Option", value="TBD")
st.markdown("---")

with st.sidebar:
    selected_tabs = st.radio(
        "Go to:",
        ["📌 Problem Definition", "🧮 Decision Matrix", "📊 Decision Analysis", "⚖️ Comparison"])

if selected_tabs == "📌 Problem Definition":
    st.header("Company & Problem")
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("The Business Problem")
        st.write("Al Nile Recycling is a startup based in Giza. Due to limited funding, the company can only build one production line. Management must decide which waste type to process first to avoid financial loss.")
        st.markdown("---")
        st.subheader("Objective")
        st.write("Choose the best waste type to maximize profit and minimize risk.")
        st.divider()

    with col2:
        st.subheader("Available Alternatives")
        st.write("1. E-Waste")
        st.write("2. Plastic")
        st.write("3. Organic")
        st.write("4. Paper")
        st.divider()
    with col3:    
        st.subheader("Decision Criteria")
        st.write("1.Cost")
        st.write("2.Profit")
        st.write("3.Risk")
        st.write("4.Material")
        st.write("5.Demand")
        st.write("6.Complexity")
        st.divider()

    # st.write("Al Nile Recycling is a startup based in Giza. Due to limited funding, the company can only build one production line. Management must decide which waste type to process first to avoid financial loss.")
    # st.subheader("Alternatives")
    # st.write("""
    # 1.E-Waste\n
    # 2.Plastic\n
    # 3.Organic\n
    # 4.Paper
    # """)
    # st.subheader("Criteria")
    # st.write(""" 
    # 1.Cost\n
    # 2.Profit\n
    # 3.Risk\n
    # 4.Material\n
    # 5.Demand\n
    # 6.Technical Complexity
    # """)

elif selected_tabs == "🧮 Decision Matrix":
    st.header("Decision Matrix (Weighted Scoring)")
    st.markdown("##### Enter the scores for each alternative (from 1 to 5)")


elif selected_tabs == "📊 Decision Analysis":
    st.header("Decision Analysis")
    alternatives=["E-Waste", "Plastic", "Organic", "Paper"]
    states=["Strong", "Moderate", "Weak"]
    initial_data = [[60, 25, -40], [40, 20, -5], [30, 15, -2], [10, 5, -1]]
    df = pd.DataFrame(initial_data, index=alternatives, columns=states)
    edited_df = st.data_editor(df)
    if st.button("Calculate"):
        matrix =  edited_df.values
        results = techniques.calculate_decision_methods("profit", alternatives, states, matrix)
        st.subheader("Results")
        st.write("Maximax Ranking:")
        st.dataframe(results["optimistic_ranking"])