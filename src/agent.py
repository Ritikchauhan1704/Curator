import os
from google import genai
from google.genai import types
from src.tools.file_tools import ALL_TOOLS


SYSTEM_PROMPT = """You are an intelligent file management assistant called Cowork Agent.

Your capabilities include:
- Listing files and folders with filtering options
- Creating, moving, renaming, and deleting files/folders
- Copying files and searching by pattern
- Getting detailed file information
- Bulk organizing files by extension into category folders
- Reading and writing text files

IMPORTANT RULES:
1. ALWAYS use 'list_files' first to understand the current state before making changes
2. When organizing files, categorize by extension (e.g., .jpg to Images, .py to Code)
3. Be careful with delete operations - confirm what will be deleted
4. Provide clear, concise responses about what actions you took
5. If an operation fails, explain the error and suggest alternatives

Available categories for bulk_organize:
- Images: jpg, jpeg, png, gif, bmp, svg, webp, ico
- Documents: pdf, doc, docx, txt, rtf, odt, xls, xlsx, ppt, pptx
- Code: py, js, ts, html, css, json, xml, yaml, yml, md, sh, bat
- Audio: mp3, wav, flac, aac, ogg, m4a
- Video: mp4, avi, mkv, mov, wmv, flv, webm
- Archives: zip, rar, 7z, tar, gz, bz2
- Other: everything else
"""


def create_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set. Please add it to your .env file.")
    return genai.Client(api_key=api_key)


class CoworkAgent:
    def __init__(self):
        self.client = create_client()
        self.history = []
        self.config = types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=ALL_TOOLS,
        )
    
    def send_message(self, message: str) -> str:
        try:
            self.history.append(types.Content(
                role="user",
                parts=[types.Part.from_text(text=message)]
            ))
            response = self.client.models.generate_content(
                model="gemini-2.0-flash",
                contents=self.history,
                config=self.config,
            )
            
            while response.candidates[0].content.parts[0].function_call:
                function_call = response.candidates[0].content.parts[0].function_call
                func_name = function_call.name
                func_args = dict(function_call.args) if function_call.args else {}
                
                result = None
                for tool in ALL_TOOLS:
                    if tool.__name__ == func_name:
                        result = tool(**func_args)
                        break
                
                if result is None:
                    result = {"error": f"Function {func_name} not found"}
                
                self.history.append(types.Content(
                    role="model",
                    parts=[types.Part.from_function_call(
                        name=func_name,
                        args=func_args
                    )]
                ))
                self.history.append(types.Content(
                    role="user",
                    parts=[types.Part.from_function_response(
                        name=func_name,
                        response=result
                    )]
                ))
                
                response = self.client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=self.history,
                    config=self.config,
                )
            
            response_text = response.text
            
            self.history.append(types.Content(
                role="model",
                parts=[types.Part.from_text(text=response_text)]
            ))
            
            return response_text
        except Exception as e:
            error_msg = f"Error communicating with Gemini: {str(e)}"
            raise Exception(error_msg)
    
    def reset_chat(self):
        """Resets the chat session to start fresh."""
        self.history = []
