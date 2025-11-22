from typing import TypedDict, List, Annotated
import operator
from langgraph.graph import StateGraph, END
from langchain_core.messages import SystemMessage, HumanMessage
from utils import get_llm, get_search_tool

# Define the state of the agent
class AgentState(TypedDict):
    topic: str
    search_queries: List[str]
    documents: Annotated[List[str], operator.add]
    report: str
    iteration: int

# Nodes
def plan_node(state: AgentState):
    """Generate search queries based on the topic."""
    print("---PLANNING---")
    topic = state["topic"]
    llm = get_llm()
    
    # Prompt for planning
    messages = [
        SystemMessage(content="You are a research planner. Generate 3 specific search queries to gather comprehensive information about the given topic. Return them as a comma-separated list."),
        HumanMessage(content=f"Topic: {topic}")
    ]
    
    response = llm.invoke(messages)
    queries = [q.strip() for q in response.content.split(",")]
    return {"search_queries": queries, "iteration": 0}

def research_node(state: AgentState):
    """Execute search queries."""
    print("---RESEARCHING---")
    queries = state["search_queries"]
    search_tool = get_search_tool()
    documents = []
    
    for query in queries:
        try:
            results = search_tool.invoke(query)
            # Tavily returns a list of dictionaries with 'content'
            for result in results:
                documents.append(f"Source: {result['url']}\nContent: {result['content']}\n")
        except Exception as e:
            print(f"Error searching for {query}: {e}")
            
    return {"documents": documents, "iteration": state["iteration"] + 1}

def write_node(state: AgentState):
    """Write the final report."""
    print("---WRITING---")
    topic = state["topic"]
    documents = state["documents"]
    llm = get_llm()
    
    context = "\n\n".join(documents)
    
    messages = [
        SystemMessage(content="You are a professional research assistant. Write a comprehensive, well-structured markdown report based on the provided context. Include citations where possible."),
        HumanMessage(content=f"Topic: {topic}\n\nContext:\n{context}")
    ]
    
    response = llm.invoke(messages)
    return {"report": response.content}

# Graph Construction
def build_graph():
    workflow = StateGraph(AgentState)
    
    workflow.add_node("planner", plan_node)
    workflow.add_node("researcher", research_node)
    workflow.add_node("writer", write_node)
    
    workflow.set_entry_point("planner")
    
    workflow.add_edge("planner", "researcher")
    workflow.add_edge("researcher", "writer")
    workflow.add_edge("writer", END)
    
    return workflow.compile()

if __name__ == "__main__":
    # Test the graph
    app = build_graph()
    result = app.invoke({"topic": "The impact of AI on software engineering jobs in 2025"})
    print(result["report"])
