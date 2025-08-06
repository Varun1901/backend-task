import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")
st.title("🚗 Vehicle Registration Dashboard")

# Upload section
st.sidebar.header("📥 Upload Your File")
uploaded_file = st.sidebar.file_uploader("Upload Excel file", type=["xlsx"])

if uploaded_file:
    try:
        df = pd.read_excel(uploaded_file)

        # Ensure column names are all strings
        df.columns = df.columns.map(str)

        # Melt data for year-wise comparison
        df_melted = df.melt(id_vars=["State", "Type of Fuel"], var_name="Year", value_name="Registrations")

        # Handle any mixed types or NaNs
        df_melted["Year"] = df_melted["Year"].astype(str)
        df_melted["Registrations"] = pd.to_numeric(df_melted["Registrations"], errors="coerce")

        # Sidebar filters
        states = st.sidebar.multiselect("Select State(s):", options=sorted([str(s) for s in df_melted["State"].dropna().unique()]), default=None)
        fuels = st.sidebar.multiselect("Select Fuel Type(s):", options=sorted([str(f) for f in df_melted["Type of Fuel"].dropna().unique()]), default=None)
        
        # Apply filter button
        if st.sidebar.button("Apply Filters"):
            if states:
                df_melted = df_melted[df_melted["State"].isin(states)]
            if fuels:
                df_melted = df_melted[df_melted["Type of Fuel"].isin(fuels)]

        # Layout columns for buttons and charts
        col1, col2 = st.columns(2)

        # 1️⃣ Button for Year-over-Year Growth
        with col1:
            if st.button("📈 Show YoY Growth"):
                st.subheader("📈 Year-over-Year Growth")
                yoy = df_melted.pivot_table(values="Registrations", index=["Type of Fuel"], columns="Year", aggfunc="sum")
                yoy_growth = yoy.pct_change(axis=1).fillna(0) * 100
                st.dataframe(yoy_growth.style.format("{:.2f}%"))
                fig = px.line(yoy.T, title="Vehicle Registrations by Year", markers=True)
                st.plotly_chart(fig, use_container_width=True)

        # 2️⃣ Button for Quarter-over-Quarter (Simulated) Growth
        with col2:
            if st.button("📊 Show QoQ Growth (Simulated)"):
                st.subheader("📊 Quarter-over-Quarter Growth (Simulated)")
                df_qoq = df_melted.copy()
                df_qoq["Quarter"] = "Q1"  # Fake quarter data since we have only years
                qoq = df_qoq.groupby(["Type of Fuel", "Quarter"])["Registrations"].sum().unstack().pct_change(axis=1).fillna(0) * 100
                st.dataframe(qoq.style.format("{:.2f}%"))

        # 3️⃣ Button for Total Registrations
        if st.button("📋 Show Total Registrations"):
            st.subheader("📋 Total Registrations by Fuel Type")
            total = df_melted.groupby("Type of Fuel")["Registrations"].sum().sort_values(ascending=False)
            st.bar_chart(total)

    except Exception as e:
        st.error(f"❌ Error processing file: {e}")

else:
    st.info("📥 Please upload an Excel file to begin.")
