import streamlit as st
import sys
import os

# Add the project root to the python path so imports work
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.agents.graph import build_graph

st.set_page_config(page_title="Deep Research Agent", page_icon="🕵️‍♂️", layout="wide")

# Custom CSS for a professional look
st.markdown("""
<style>
    .main {
        background-color: #f5f5f5;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #FF4B4B;
        color: white;
    }
    .report-container {
        background-color: white;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

st.title("🕵️‍♂️ Deep Research Agent")
st.markdown("### Professional AI Researcher")
st.markdown("Enter a complex topic, and I will break it down, research each section in parallel, and compile a comprehensive report.")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    st.info("Powered by **Groq (Llama 3)** & **LangGraph**")
    st.markdown("---")
    st.markdown("**How it works:**")
    st.markdown("1. **Plan**: Analyze topic & split into sections.")
    st.markdown("2. **Map**: Research each section independently.")
    st.markdown("3. **Reduce**: Synthesize all findings into one report.")

# Input
col1, col2 = st.columns([3, 1])
with col1:
    topic = st.text_input("Research Topic", placeholder="e.g., The Impact of Generative AI on Healthcare")
with col2:
    st.write("") # Spacer
    st.write("")
    start_btn = st.button("Start Research")

if start_btn:
    if not topic:
        st.warning("Please enter a topic.")
    else:
        status_container = st.status("🚀 Initializing Agent...", expanded=True)
        
        try:
            app = build_graph()
            
            with status_container:
                st.write("🧠 **Planning**: Breaking down the topic...")
                
                # We invoke the graph. 
                # Since we use Send() API, it might be better to stream events if we want granular updates.
                # For simplicity in this resume-ready version, we'll wait for the result but show intermediate steps if possible.
                
                result = app.invoke({"topic": topic})
                
                st.write("✅ **Planning Complete**: Sections identified.")
                st.write(f"📂 **Sections**: {', '.join(result.get('sections', []))}")
                
                st.write("🔍 **Researching**: Parallel execution in progress...")
                # In a real async app, we'd see these complete one by one.
                
                st.write("✍️ **Writing**: Compiling final report...")
                status_container.update(label="Research Complete!", state="complete", expanded=False)
            
            # Display Report
            st.markdown("### 📝 Final Report")
            st.markdown('<div class="report-container">', unsafe_allow_html=True)
            st.markdown(result["final_report"])
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Download
            st.download_button(
                label="Download Report (Markdown)",
                data=result["final_report"],
                file_name=f"research_report.md",
                mime="text/markdown"
            )
            
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
            st.error("Please check your API keys in .env")
