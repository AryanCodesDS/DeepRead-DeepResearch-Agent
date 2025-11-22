# Deep Research Agent 🕵️‍♂️

A professional, "Map-Reduce" style AI research agent built with **LangGraph**, **Groq (Llama 3)**, and **Tavily**.

## 🚀 Features
- **Deep Research Architecture**: Uses a Map-Reduce pattern to break down complex topics into sub-sections.
- **Parallel Execution**: Researches multiple sub-topics concurrently.
- **Professional UI**: Clean, responsive Streamlit interface.
- **Modular Codebase**: Enterprise-grade project structure.

## 📂 Project Structure
```text
deep-research-agent/
├── src/
│   ├── agents/        # LangGraph logic (State, Graph, Nodes)
│   ├── tools/         # Search tools (Tavily)
│   └── utils/         # LLM configuration
├── app/               # Streamlit Frontend
├── tests/             # Verification scripts
└── requirements.txt
```

## 🛠️ Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **Configure Environment**:
    Create `.env`:
    ```env
    GROQ_API_KEY=your_key
    TAVILY_API_KEY=your_key
    ```
3.  **Run the App**:
    ```bash
    streamlit run app/main.py
    ```

## 🧠 How It Works
1.  **Planner**: The agent analyzes your topic and splits it into 3-5 distinct research sections.
2.  **Researcher (Map)**: A subgraph is spawned for *each* section to generate queries, search the web, and write a section draft.
3.  **Writer (Reduce)**: The main agent collects all drafts and synthesizes a final, cohesive markdown report.
