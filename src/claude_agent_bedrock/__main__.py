"""
Entry point for running the CLI as a module: python -m claude_agent_bedrock
"""
import asyncio
import sys
from claude_agent_bedrock.cli import main, Colors

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Goodbye!{Colors.END}")
        sys.exit(0)

