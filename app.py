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

# ---------------- Search ----------------
search_text = st.text_input(
    "🔍 Search Forms / Labels",
    placeholder="Enter any keyword...",
    key="search_box"
)

if search_text:
    df = df[
        df.astype(str)
          .apply(lambda row: row.str.contains(search_text, case=False, na=False))
          .any(axis=1)
    ]
# ----------------------------------------

if df.empty:
    st.error("No data found.")
else:
    st.success(f"Loaded {len(df)} records successfully!")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
