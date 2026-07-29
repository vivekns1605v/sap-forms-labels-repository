import streamlit as st

from backend.services.excel_service import load_excel

st.set_page_config(
    page_title="SAP Forms & Labels Repository",
    page_icon="📦",
    layout="wide"
)

st.title("📦 SAP Forms & Labels Repository")

st.divider()

df = load_excel()

if df.empty:

    st.error("No data found.")

else:

    st.success(f"Loaded {len(df)} records successfully!")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )