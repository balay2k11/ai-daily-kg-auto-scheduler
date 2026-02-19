import streamlit as st
from scheduler import start_scheduler, fetch_and_store
from kg_builder import get_all_news

st.set_page_config(page_title="AI Daily KG Auto", layout="wide")

st.title("🧠 AI Daily Knowledge Graph (Auto Scheduler Enabled)")

if "scheduler_started" not in st.session_state:
    start_scheduler()
    st.session_state.scheduler_started = True

col1, col2 = st.columns(2)

with col1:
    if st.button("Fetch Now"):
        fetch_and_store()
        st.success("Latest AI News Fetched and Stored!")

with col2:
    if st.button("Refresh News"):
        st.rerun()

st.divider()
st.subheader("📰 Stored AI News")

news = get_all_news()

if news:
    for item in news:
        st.markdown(f"**{item['title']}**")
        st.markdown(f"Source: {item['source']}")
        if item["url"]:
            st.markdown(f"[Read More]({item['url']})")
        st.markdown("---")
else:
    st.info("No news available yet. Click 'Fetch Now' to load news.")
