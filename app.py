import streamlit as st
import time
from agent import build_graph

st.set_page_config(page_title="Deep Research Agent", page_icon="🕵️‍♂️", layout="wide")

st.title("🕵️‍♂️ Deep Research Agent")
st.markdown("Enter a topic, and I'll perform a deep dive research for you.")

# Sidebar for configuration
with st.sidebar:
    st.header("Settings")
    st.info("Using Groq (Llama 3) + Tavily Search")

# Input
topic = st.text_input("Research Topic", placeholder="e.g., The Future of Quantum Computing")

if st.button("Start Research"):
    if not topic:
        st.warning("Please enter a topic first.")
    else:
        status_container = st.status("Agent Working...", expanded=True)
        
        try:
            app = build_graph()
            
            # We use a placeholder to show updates
            with status_container:
                st.write("🧠 **Planning**: Generating search queries...")
                
                # Run the agent
                # Note: For a more reactive UI, we could use app.stream()
                # But for simplicity and reliability, we'll use invoke first
                result = app.invoke({"topic": topic})
                
                st.write("🔍 **Researching**: Gathering information from the web...")
                # Simulate some progress if it was fast
                time.sleep(1) 
                
                st.write("✍️ **Writing**: Synthesizing final report...")
                time.sleep(1)
                
                status_container.update(label="Research Complete!", state="complete", expanded=False)
            
            # Display Report
            st.markdown("### 📝 Research Report")
            st.markdown("---")
            st.markdown(result["report"])
            
            # Download button
            st.download_button(
                label="Download Report",
                data=result["report"],
                file_name=f"research_report_{topic.replace(' ', '_').lower()}.md",
                mime="text/markdown"
            )
            
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
            st.error("Please check your API keys in the .env file.")
