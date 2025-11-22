import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.agents.graph import build_graph

def test_agent():
    print("Initializing Agent Graph...")
    app = build_graph()
    
    topic = "The Future of AI Agents"
    print(f"Testing with topic: {topic}")
    
    try:
        result = app.invoke({"topic": topic})
        print("\n--- TEST SUCCESSFUL ---")
        print("Generated Sections:", result.get("sections"))
        print("Final Report Length:", len(result.get("final_report", "")))
    except Exception as e:
        print(f"\n--- TEST FAILED ---")
        print(e)

if __name__ == "__main__":
    test_agent()
