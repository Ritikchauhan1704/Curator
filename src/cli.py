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
║                      �️  CURATOR                              ║
║              AI-Powered File Management Assistant             ║
║                    ⚡ ReAct Pattern ⚡                         ║
╚══════════════════════════════════════════════════════════════╝{Colors.RESET}

{Colors.DIM}Powered by Gemini 2.0 Flash + LangChain{Colors.RESET}
"""
    print(banner)


def print_help():
    help_text = f"""
{Colors.BOLD}Commands:{Colors.RESET}
  {Colors.CYAN}help{Colors.RESET}  - Show this message    {Colors.CYAN}clear{Colors.RESET} - Clear screen
  {Colors.CYAN}reset{Colors.RESET} - Reset conversation   {Colors.CYAN}quit{Colors.RESET}  - Exit

{Colors.BOLD}Examples:{Colors.RESET}
  {Colors.DIM}• "List all files"           • "Organize my files by type"
  • "Find all Python files"    • "Rename config.txt to settings.txt"
  • "Create folder Projects"   • "Delete temp folder"{Colors.RESET}

{Colors.BOLD}ReAct:{Colors.RESET} {Colors.DIM}💭 Thought → 🎯 Action → 👁️ Observation{Colors.RESET}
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
    print(f"{Colors.GREEN}🗂️ Curator:{Colors.RESET}")
    print(f"{Colors.GREEN}{Colors.BOLD}═══════════════════════════════════════════════════════════════{Colors.RESET}")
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
            print_success("Conversation reset!")
            return True
        
        return False
    
    def run(self):
        print_banner()
        print(f"{Colors.DIM}Type 'help' for commands. Agent thinks step-by-step before acting.{Colors.RESET}")
        print(f"{Colors.DIM}─────────────────────────────────────────────────────────────────{Colors.RESET}")
        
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
