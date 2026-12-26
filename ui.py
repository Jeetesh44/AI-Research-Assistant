
import streamlit as st
from pipeline import run_research_pipeline
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 AI Research Assistant")
st.markdown("### Research, analyze, and generate reports using AI agents.")

st.divider()

topic = st.text_area(
    "Enter your research topic",
    placeholder="e.g. Impact of Generative AI on healthcare",
    height=100
)

if st.button("🚀 Run Research", type="primary", use_container_width=True):

    if not topic.strip():
        st.warning("Please enter a research topic.")
    else:
        try:
            with st.spinner("AI agents are researching your topic..."):
                result = run_research_pipeline(topic)

            st.success("Research completed successfully!")

            st.divider()

            # Search Results
            with st.expander("🔎 Search Results", expanded=False):
                st.markdown(result.get("search_results", "No results"))

            # Scraped Content
            with st.expander("📚 Scraped Content", expanded=False):
                st.markdown(result.get("scraped_content", "No content"))

            # Final Report
            st.subheader("📄 Final Research Report")
            st.markdown(result.get("report", "No report generated"))

            # Critic Feedback
            st.divider()
            st.subheader("🧐 Critic Review")

            st.markdown(result.get("feedback", "No feedback"))

        except Exception as e:
            st.error(f"An error occurred: {e}")

#
