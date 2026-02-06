import streamlit as st
import pandas as pd

# 1. WEB PAGE TITLE
st.set_page_config(page_title="Site Dashboard", page_icon="🏗️", layout="wide")
st.title("🏗️ Construction Cost Dashboard ₹₹")

st.markdown("### Executive Summary of Material Expenses")
# 2. Load Data
try:
    df = pd.read_csv("site_expenses.csv")
    material_list = df["Material"].unique()
    
    # Show Raw Data (checkbox)
    if st.checkbox("Show Raw Data"):
        st.write(df)
    # 3. LIVE DATA CLEANING
    # Fill missing values
    df["Quantity"] = df["Quantity"].fillna(0)
    # Calculate Cost
    df["Total_cost"] = df["Quantity"] * df["Unit_Price"]
    st.sidebar.header("🔍 Filter Site Data")
    material_list = df["Material"].unique()
    selected_materials = st.sidebar.multiselect(
        "Selected Material",
        options=material_list,
        default=material_list)
    # 4. FILTER THE DATA
    filtered_df = df[df["Material"].isin(selected_materials)]
        # 4. CREATE SUMMARY METRICS
    # Calculate total project cost
    total_cost = filtered_df ["Total_cost"].sum()
    # Display Big Metrics at the top
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Project Cost", f"₹ {total_cost:,.0f}")
    col3.metric("Total Records", len(filtered_df))
    # 5. CHARTS (The "Wow" Factor)
    st.markdown("---")
    st.subheader("📊 Cost by Material")
    col4, col5 = st.columns(2)
    chart_data = filtered_df.groupby("Material")["Total_cost"].sum().reset_index()
    material_cost = chart_data.sort_values(by="Total_cost", ascending=False)
    col4.write(material_cost)
    # Draw Bar Chart
    col5.bar_chart(chart_data, x="Material", y="Total_cost")
    # Draw Table below chart
    st.write("Detailed Breakdown:")
    st.dataframe(filtered_df )
except Exception as e:
    st.error(f"❌ Please run your data generator first! Error: {e}")
    

