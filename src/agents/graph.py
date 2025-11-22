from typing import List
from langgraph.graph import StateGraph, END
from langgraph.constants import Send
from langchain_core.messages import SystemMessage, HumanMessage

from src.agents.state import AgentState, SectionState
from src.utils.llm import get_llm
from src.tools.search import get_search_tool

# --- Nodes for Main Graph ---

def planner_node(state: AgentState):
    """Breaks the main topic into sections."""
    print("---PLANNING---")
    topic = state["topic"]
    llm = get_llm()
    
    prompt = f"""
    You are a research planner. Break down the topic '{topic}' into 3-5 distinct sub-topics or sections for a comprehensive report.
    Return ONLY the sub-topics as a comma-separated list.
    """
    response = llm.invoke([HumanMessage(content=prompt)])
    sections = [s.strip() for s in response.content.split(",")]
    return {"sections": sections}

def final_writer_node(state: AgentState):
    """Synthesizes all completed sections into a final report."""
    print("---FINAL WRITING---")
    topic = state["topic"]
    completed_sections = state["completed_sections"]
    llm = get_llm()
    
    context = "\n\n".join(completed_sections)
    
    prompt = f"""
    You are a professional report writer. Compile the following research sections into a cohesive, well-formatted markdown report on '{topic}'.
    
    Research Sections:
    {context}
    
    Ensure the report has a main title, table of contents, and smooth transitions between sections.
    """
    response = llm.invoke([HumanMessage(content=prompt)])
    return {"final_report": response.content}

# --- Nodes for Subgraph (Section Research) ---

def generate_queries_node(state: SectionState):
    """Generates search queries for a specific section."""
    section = state["section_topic"]
    llm = get_llm()
    
    prompt = f"Generate 2 specific search queries to research the sub-topic: '{section}'. Return as comma-separated list."
    response = llm.invoke([HumanMessage(content=prompt)])
    queries = [q.strip() for q in response.content.split(",")]
    return {"search_queries": queries, "iteration": 0}

def search_node(state: SectionState):
    """Executes search for a section."""
    queries = state["search_queries"]
    search_tool = get_search_tool()
    content_list = []
    
    for query in queries:
        try:
            results = search_tool.invoke(query)
            for res in results:
                content_list.append(f"Source: {res['url']}\nContent: {res['content']}")
        except Exception as e:
            print(f"Error searching {query}: {e}")
            
    return {"content": "\n".join(content_list)}

def write_section_node(state: SectionState):
    """Writes a single section based on research."""
    section = state["section_topic"]
    content = state["content"]
    llm = get_llm()
    
    prompt = f"""
    Write a detailed section for a report on the sub-topic: '{section}'.
    Use the following research content:
    {content}
    
    Return ONLY the markdown content for this section.
    """
    response = llm.invoke([HumanMessage(content=prompt)])
    return {"completed_sections": [f"## {section}\n\n{response.content}"]}

# --- Conditional Logic (Map) ---

def map_sections(state: AgentState):
    """Maps sections to the subgraph."""
    return [Send("section_research_graph", {"section_topic": s}) for s in state["sections"]]

# --- Graph Construction ---

def build_graph():
    # Subgraph for researching a single section
    section_workflow = StateGraph(SectionState)
    section_workflow.add_node("generate_queries", generate_queries_node)
    section_workflow.add_node("search", search_node)
    section_workflow.add_node("write_section", write_section_node)
    
    section_workflow.set_entry_point("generate_queries")
    section_workflow.add_edge("generate_queries", "search")
    section_workflow.add_edge("search", "write_section")
    section_workflow.add_edge("write_section", END)
    
    # Main Graph
    workflow = StateGraph(AgentState)
    workflow.add_node("planner", planner_node)
    workflow.add_node("section_research_graph", section_workflow.compile())
    workflow.add_node("final_writer", final_writer_node)
    
    workflow.set_entry_point("planner")
    
    # Map-Reduce Edge
    workflow.add_conditional_edges("planner", map_sections, ["section_research_graph"])
    workflow.add_edge("section_research_graph", "final_writer")
    workflow.add_edge("final_writer", END)
    
    return workflow.compile()
