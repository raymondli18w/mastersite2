import streamlit as st

st.set_page_config(
    page_title="Master Streamlit Hub",
    layout="centered"
)

st.title("📂 Master Streamlit Project Hub")
st.write("Welcome! Click any project below to open it in a new tab.")

# Add your Streamlit project URL entries here:
projects = [
    {
        "name": "📦 Leon's Warehouse Pick List Merger",
        "desc": "📦 Leon's Warehouse Pick List Merger",
        "url": "https://sumpaperlist-cxjb4cd8qecpikhqvn9wbg.streamlit.app/"
    },
    {
        "name": "🏷️ Warehouse Bin Label Generator",
        "desc": "🏷️ Warehouse Bin Label Generato",
        "url": "https://warehouse-bin-labels-efcgrhphdw8ww5ajrtnypz.streamlit.app/"
    },
    {
        "name": "📦 Leon's Warehouse Pick List Merger",
        "desc": "📦 Leon's Warehouse Pick List Merger",
        "url": "https://bs04papersum-serkfdc9lkvmvg64phhcp7.streamlit.app/"
    },
]

for p in projects:
    st.markdown(f"### {p['name']}")
    st.write(p["desc"])
    st.markdown(f"[▶ Open App]({p['url']})")
    st.markdown("---")
