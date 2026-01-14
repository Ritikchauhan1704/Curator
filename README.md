# 🐍 Cowork Agent

An intelligent file management assistant powered by **Gemini 2.0 Flash** and **LangChain ReAct Pattern**. The agent thinks step-by-step before acting, providing transparent reasoning for every action.

## Features

- 🧠 **ReAct Pattern** - Transparent Thought → Action → Observation reasoning
- 📁 **List & Browse** - View files with filtering and pattern matching
- 🗂️ **Auto-Organize** - Categorize files by extension automatically
- ✏️ **Rename** - Rename files and folders
- 📦 **Move & Copy** - Move or copy files between directories
- 🗑️ **Delete** - Remove files and folders safely
- 🔍 **Search** - Find files using wildcard patterns
- 📊 **File Info** - Get detailed metadata about files
- 📖 **Read & Write** - View and edit text files

## How ReAct Works

The agent follows a reasoning loop:
```
Question: User's request
💭 Thought: What should I do first?
🎯 Action: list_files
📥 Action Input: {"directory": "."}
👁️ Observation: {files: [...], folders: [...]}
💭 Thought: Now I understand the structure...
🎯 Action: ...
...
💭 Thought: I now know the final answer
✅ Final Answer: Summary of what was done
```

## Quick Start

### 1. Install dependencies

```bash
uv sync
```

### 2. Set up your API key

Create a `.env` file in the project root:

```
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 3. Run the agent

```bash
uv run main.py
```

## Example Commands

```
You: Analyze my project structure and suggest improvements
You: Organize all my files intelligently
You: Find all large files and tell me about them
You: Clean up temporary files safely
You: Create a backup of my source code
```

## CLI Commands

| Command | Description |
|---------|-------------|
| `help` | Show available commands |
| `clear` | Clear the screen |
| `reset` | Reset the conversation |
| `quit` | Exit the program |

## Project Structure

```
cowork/
├── main.py              # Entry point
├── src/
│   ├── agent.py         # LangChain ReAct agent
│   ├── cli.py           # Command-line interface
│   └── tools/
│       └── file_tools.py  # File management functions
├── .env                 # API key (create this)
├── pyproject.toml       # Project configuration
└── README.md
```

## Technologies

- **Gemini 2.0 Flash** - Google's latest AI model
- **LangChain** - Agent framework with ReAct pattern
- **Python 3.10+** - Modern Python features
