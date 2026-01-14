import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from src.tools.file_tools import (
    list_files, create_folder, move_file, rename_file, delete_file,
    copy_file, search_files, get_file_info, bulk_organize, read_file, write_file
)

SYSTEM_PROMPT = """You are Curator, an intelligent AI file management assistant.

Your capabilities include:
- Listing files and folders with filtering options
- Creating, moving, renaming, and deleting files/folders
- Copying files and searching by pattern
- Getting detailed file information
- Bulk organizing files by extension into category folders
- Reading and writing text files

IMPORTANT RULES:
1. ALWAYS think step-by-step before taking any action
2. ALWAYS use 'list_files' first to understand the current state before making changes
3. When organizing files, categorize by extension (e.g., .jpg to Images, .py to Code)
4. Be careful with delete operations - explain what will be deleted before doing it
5. After completing actions, summarize what you did clearly

Available categories for bulk_organize:
- Images: jpg, jpeg, png, gif, bmp, svg, webp, ico
- Documents: pdf, doc, docx, txt, rtf, odt, xls, xlsx, ppt, pptx
- Code: py, js, ts, html, css, json, xml, yaml, yml, md, sh, bat
- Audio: mp3, wav, flac, aac, ogg, m4a
- Video: mp4, avi, mkv, mov, wmv, flv, webm
- Archives: zip, rar, 7z, tar, gz, bz2
- Other: everything else
"""

@tool
def tool_list_files(directory: str = ".", include_hidden: bool = False, pattern: str = None) -> dict:
    """Lists all files in a directory. Use this first to understand the current state."""
    return list_files(directory, include_hidden, pattern)

@tool
def tool_create_folder(folder_name: str, parent_directory: str = ".") -> dict:
    """Creates a new folder."""
    return create_folder(folder_name, parent_directory)

@tool
def tool_move_file(source: str, destination: str) -> dict:
    """Moves a file or folder to a new location."""
    return move_file(source, destination)

@tool
def tool_rename_file(source: str, new_name: str) -> dict:
    """Renames a file or folder."""
    return rename_file(source, new_name)

@tool
def tool_delete_file(path: str, force: bool = False) -> dict:
    """Deletes a file or folder. Set force=True to delete non-empty folders."""
    return delete_file(path, force)

@tool
def tool_copy_file(source: str, destination: str) -> dict:
    """Copies a file or folder."""
    return copy_file(source, destination)

@tool
def tool_search_files(query: str, directory: str = ".", recursive: bool = True) -> dict:
    """Searches for files matching a pattern like *.py or *.txt."""
    return search_files(query, directory, recursive)

@tool
def tool_get_file_info(path: str) -> dict:
    """Gets detailed info about a file or folder."""
    return get_file_info(path)

@tool
def tool_bulk_organize(directory: str = ".") -> dict:
    """Automatically organizes files by extension into category folders."""
    return bulk_organize(directory)

@tool
def tool_read_file(path: str, max_lines: int = 100) -> dict:
    """Reads the content of a text file."""
    return read_file(path, max_lines)

@tool 
def tool_write_file(path: str, content: str, append: bool = False) -> dict:
    """Writes content to a file."""
    return write_file(path, content, append)


ALL_TOOLS = [
    tool_list_files,
    tool_create_folder,
    tool_move_file,
    tool_rename_file,
    tool_delete_file,
    tool_copy_file,
    tool_search_files,
    tool_get_file_info,
    tool_bulk_organize,
    tool_read_file,
    tool_write_file,
]


def create_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set. Please add it to your .env file.")
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        google_api_key=api_key,
        temperature=0.1,
    )
    return llm


class CoworkAgent:
    def __init__(self):
        self.llm = create_client()
        self.agent = create_react_agent(
            self.llm,
            ALL_TOOLS,
            prompt=SYSTEM_PROMPT
        )
    
    def send_message(self, message: str) -> str:
        try:
            result = self.agent.invoke({"messages": [("user", message)]})
            messages = result.get("messages", [])
            for msg in reversed(messages):
                if hasattr(msg, 'content') and msg.content:
                    # Skip tool call messages
                    if hasattr(msg, 'tool_calls') and msg.tool_calls:
                        continue
                    return msg.content
            return "No response generated."
        except Exception as e:
            raise Exception(f"Error: {str(e)}")
    
    def reset_chat(self):
        pass
