import sys
from typing import NoReturn
import os

class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RESET = '\033[0m'
    MAGENTA = '\033[35m'


def print_banner():
    banner = f"""
{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════════════════════════╗
║                    🐍 COWORK AGENT                            ║
║              Intelligent File Management Assistant            ║
║                    ⚡ ReAct Pattern ⚡                         ║
╚══════════════════════════════════════════════════════════════╝{Colors.RESET}

{Colors.DIM}Powered by Gemini 2.0 Flash + LangChain{Colors.RESET}
"""
    print(banner)


def print_help():
    help_text = f"""
{Colors.BOLD}Available Commands:{Colors.RESET}
  {Colors.CYAN}help{Colors.RESET}      - Show this help message
  {Colors.CYAN}clear{Colors.RESET}     - Clear the screen
  {Colors.CYAN}reset{Colors.RESET}     - Reset the conversation
  {Colors.CYAN}quit/exit{Colors.RESET} - Exit the program

{Colors.BOLD}Example Prompts:{Colors.RESET}
  {Colors.DIM}• "List all files in the current directory"
  • "Organize my files by type"
  • "Rename file.txt to document.txt"
  • "Find all Python files"
  • "Get info about config.json"
  • "Create a folder called Projects"
  • "Move report.pdf to Documents"
  • "Delete the temp folder"{Colors.RESET}

{Colors.BOLD}ReAct Pattern:{Colors.RESET}
  {Colors.DIM}The agent will show its reasoning process:
  💭 Thought → 🎯 Action → 👁️ Observation → 💭 Thought ...{Colors.RESET}
"""
    print(help_text)


def print_error(message: str):
    print(f"\n{Colors.RED}❌ Error: {message}{Colors.RESET}")


def print_success(message: str):
    print(f"\n{Colors.GREEN}✓ {message}{Colors.RESET}")


def print_warning(message: str):
    print(f"\n{Colors.YELLOW}⚠ {message}{Colors.RESET}")


def print_response(response: str):
    print(f"\n{Colors.GREEN}{Colors.BOLD}═══════════════════════════════════════════════════════════════{Colors.RESET}")
    print(f"{Colors.GREEN}🤖 Final Answer:{Colors.RESET}")
    print(f"{Colors.GREEN}═══════════════════════════════════════════════════════════════{Colors.RESET}")
    print(f"\n{response}\n")


def get_user_input() -> str:
    try:
        return input(f"\n{Colors.BLUE}{Colors.BOLD}You:{Colors.RESET} ").strip()
    except EOFError:
        return "quit"


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


class CLI:
    def __init__(self, agent):
        self.agent = agent
        self.running = True
    
    def handle_command(self, user_input: str) -> bool:
        cmd = user_input.lower()
        
        if cmd in ['quit', 'exit', 'q']:
            self.running = False
            print(f"\n{Colors.CYAN}Goodbye! 👋{Colors.RESET}\n")
            return True
        
        if cmd == 'help':
            print_help()
            return True
        
        if cmd == 'clear':
            clear_screen()
            print_banner()
            return True
        
        if cmd == 'reset':
            self.agent.reset_chat()
            print_success("Conversation reset. Starting fresh!")
            return True
        
        return False
    
    def run(self):
        print_banner()
        print(f"{Colors.DIM}Type 'help' for available commands or start chatting!{Colors.RESET}")
        print(f"{Colors.DIM}The agent will think step-by-step before acting.{Colors.RESET}")
        print(f"{Colors.DIM}─────────────────────────────────────────────────────{Colors.RESET}")
        
        while self.running:
            try:
                user_input = get_user_input()
                if not user_input:
                    continue
                if self.handle_command(user_input):
                    continue
                try:
                    print(f"\n{Colors.MAGENTA}🧠 Thinking...{Colors.RESET}\n")
                    response = self.agent.send_message(user_input)
                    print_response(response)
                except Exception as e:
                    print_error(str(e))                    
            except KeyboardInterrupt:
                print(f"\n\n{Colors.CYAN}Interrupted. Type 'quit' to exit.{Colors.RESET}")
