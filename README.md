# 🐍 Cowork Agent

An intelligent file management assistant powered by **Gemini 2.0 Flash**. Use natural language to organize, rename, search, and manage your files.

## Features

- 📁 **List & Browse** - View files with filtering and pattern matching
- 🗂️ **Auto-Organize** - Categorize files by extension automatically
- ✏️ **Rename** - Rename files and folders
- 📦 **Move & Copy** - Move or copy files between directories
- 🗑️ **Delete** - Remove files and folders safely
- 🔍 **Search** - Find files using wildcard patterns
- 📊 **File Info** - Get detailed metadata about files
- 📖 **Read & Write** - View and edit text files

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
You: List all files in the current directory
You: Organize my files by type
You: Rename document.txt to report.txt
You: Find all Python files
You: Create a folder called Projects
You: Move report.pdf to Documents
You: What's the size of video.mp4?
You: Search for *.json files
You: Delete the temp folder
```

## CLI Commands

| Command | Description |
|---------|-------------|
| `help` | Show available commands |
| `clear` | Clear the screen |
| `reset` | Reset the conversation |
| `quit` | Exit the program |

## File Categories

When using `bulk_organize`, files are sorted into:

| Category | Extensions |
|----------|------------|
| Images | jpg, jpeg, png, gif, bmp, svg, webp, ico |
| Documents | pdf, doc, docx, txt, rtf, odt, xls, xlsx, ppt, pptx |
| Code | py, js, ts, html, css, json, xml, yaml, yml, md |
| Audio | mp3, wav, flac, aac, ogg, m4a |
| Video | mp4, avi, mkv, mov, wmv, flv, webm |
| Archives | zip, rar, 7z, tar, gz, bz2 |
| Other | Everything else |

## Project Structure

```
cowork/
├── main.py              # Entry point
├── src/
│   ├── agent.py         # Gemini AI integration
│   ├── cli.py           # Command-line interface
│   └── tools/
│       └── file_tools.py  # File management functions
├── .env                 # API key (create this)
├── pyproject.toml       # Project configuration
└── README.md
```
