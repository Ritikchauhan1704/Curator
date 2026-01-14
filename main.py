from dotenv import load_dotenv
from src.agent import CoworkAgent
from src.cli import CLI, print_error

load_dotenv()

def main():
    try:
        agent = CoworkAgent()
        cli = CLI(agent)
        cli.run()
    except ValueError as e:
        print_error(str(e))
        print("\nPlease create a .env file with your GEMINI_API_KEY:")
        print("  GEMINI_API_KEY=your_api_key_here")
        exit(1)
    except KeyboardInterrupt:
        print("\n\nGoodbye! 👋")
        exit(0)

if __name__ == "__main__":
    main()