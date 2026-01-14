import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_react_agent, AgentExecutor
from langchain.tools import StructuredTool
from langchain_core.prompts import PromptTemplate
from src.tools.file_tools import (
    list_files, create_folder, move_file, rename_file, delete_file,
    copy_file, search_files, get_file_info, bulk_organize, read_file, write_file
)

REACT_PROMPT = PromptTemplate.from_template("""You are an intelligent file management assistant called Cowork Agent.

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
6. If something might be destructive, warn the user first

Available categories for bulk_organize:
- Images: jpg, jpeg, png, gif, bmp, svg, webp, ico
- Documents: pdf, doc, docx, txt, rtf, odt, xls, xlsx, ppt, pptx
- Code: py, js, ts, html, css, json, xml, yaml, yml, md, sh, bat
- Audio: mp3, wav, flac, aac, ogg, m4a
- Video: mp4, avi, mkv, mov, wmv, flv, webm
- Archives: zip, rar, 7z, tar, gz, bz2
- Other: everything else

You have access to the following tools:
{tools}

Use the following format:

Question: the input question you must answer
Thought: I should think about what to do step by step
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action (as valid JSON)
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought: {agent_scratchpad}""")


def create_langchain_tools():
    tools = [
        StructuredTool.from_function(
            func=list_files,
            name="list_files",
            description="Lists all files in a directory. Args: directory (str, default '.'), include_hidden (bool, default False), pattern (str, optional glob pattern like '*.py')"
        ),
        StructuredTool.from_function(
            func=create_folder,
            name="create_folder",
            description="Creates a new folder. Args: folder_name (str), parent_directory (str, default '.')"
        ),
        StructuredTool.from_function(
            func=move_file,
            name="move_file",
            description="Moves a file or folder to a new location. Args: source (str), destination (str)"
        ),
        StructuredTool.from_function(
            func=rename_file,
            name="rename_file",
            description="Renames a file or folder. Args: source (str), new_name (str)"
        ),
        StructuredTool.from_function(
            func=delete_file,
            name="delete_file",
            description="Deletes a file or folder. Args: path (str), force (bool, default False - set True to delete non-empty folders)"
        ),
        StructuredTool.from_function(
            func=copy_file,
            name="copy_file",
            description="Copies a file or folder. Args: source (str), destination (str)"
        ),
        StructuredTool.from_function(
            func=search_files,
            name="search_files",
            description="Searches for files matching a pattern. Args: query (str with wildcards like *.py), directory (str, default '.'), recursive (bool, default True)"
        ),
        StructuredTool.from_function(
            func=get_file_info,
            name="get_file_info",
            description="Gets detailed info about a file or folder. Args: path (str)"
        ),
        StructuredTool.from_function(
            func=bulk_organize,
            name="bulk_organize",
            description="Automatically organizes files by extension into category folders (Images, Documents, Code, Audio, Video, Archives, Other). Args: directory (str, default '.')"
        ),
        StructuredTool.from_function(
            func=read_file,
            name="read_file",
            description="Reads the content of a text file. Args: path (str), max_lines (int, default 100)"
        ),
        StructuredTool.from_function(
            func=write_file,
            name="write_file",
            description="Writes content to a file. Args: path (str), content (str), append (bool, default False)"
        ),
    ]
    return tools


def create_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set. Please add it to your .env file.")
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        google_api_key=api_key,
        temperature=0.1,
        convert_system_message_to_human=True
    )
    return llm


class CoworkAgent:
    def __init__(self):
        self.llm = create_client()
        self.tools = create_langchain_tools()
        self.agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=REACT_PROMPT
        )
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=10
        )
    
    def send_message(self, message: str) -> str:
        try:
            result = self.agent_executor.invoke({"input": message})
            return result.get("output", "No response generated.")
        except Exception as e:
            raise Exception(f"Error: {str(e)}")
    
    def reset_chat(self):
        # ReAct agent is stateless, so nothing to reset
        pass
