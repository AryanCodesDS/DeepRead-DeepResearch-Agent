import sys
import os

print(f"Python Executable: {sys.executable}")
print(f"Python Version: {sys.version}")
print(f"CWD: {os.getcwd()}")

try:
    import langgraph
    print(f"LangGraph Version: {langgraph.__version__}")
    print(f"LangGraph File: {langgraph.__file__}")
except ImportError as e:
    print(f"Error importing langgraph: {e}")

try:
    import src.agents.graph
    print("Successfully imported src.agents.graph")
except ImportError as e:
    print(f"Error importing src.agents.graph: {e}")
