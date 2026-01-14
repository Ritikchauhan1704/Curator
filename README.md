# 🗂️ Curator

**Curator** - An AI-powered file management assistant using **Gemini 2.0 Flash** and **langgraph ReAct Pattern**. Think step-by-step, act precisely.

## Features

- 🧠 **ReAct Pattern** - Transparent Thought → Action → Observation reasoning
- 📁 **Smart Organization** - Auto-categorize files by extension
- 🔍 **Intelligent Search** - Find files with wildcards
- ✏️ **File Operations** - Move, copy, rename, delete with safety checks
- 📊 **Detailed Insights** - Get file metadata and structure analysis

## Quick Start

```bash
uv sync
uv run main.py
```

Create `.env` with your API key:
```
GEMINI_API_KEY=your_key_here
```

## Example

```
You: Analyze my project and suggest how to organize it

🧠 Thinking...
> Thought: First, I need to see what files exist
> Action: list_files
> Observation: {files: [...]}
> Thought: I see several file types that could be organized...

═══════════════════════════════════════════════════════════════
🤖 Final Answer:
Your project has 15 files. I recommend organizing them into:
- Code/ for .py, .js files
- Documents/ for .pdf, .txt files
...
```

## Technologies

- **Gemini 2.0 Flash** - Google's AI model
- **langgraph** - ReAct agent framework
- **Python 3.10+**
