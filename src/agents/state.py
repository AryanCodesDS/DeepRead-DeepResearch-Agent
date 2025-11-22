from typing import TypedDict, List, Annotated
import operator

class SectionState(TypedDict):
    """State for a single section research subgraph."""
    section_topic: str
    search_queries: List[str]
    content: str
    iteration: int

class AgentState(TypedDict):
    """Global state for the main graph."""
    topic: str
    sections: List[str]
    completed_sections: Annotated[List[str], operator.add]
    final_report: str
