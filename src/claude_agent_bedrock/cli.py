#!/usr/bin/env python3
"""
Simple CLI chat interface for Claude Agent SDK
"""
import asyncio
import sys
from typing import Optional
from claude_agent_sdk import (
    ClaudeSDKClient,
    ClaudeAgentOptions,
    AssistantMessage,
    TextBlock,
    ThinkingBlock,
    ToolUseBlock,
    ToolResultBlock,
    CLINotFoundError,
    ProcessError,
)


class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'


class ChatCLI:
    def __init__(self, options: Optional[ClaudeAgentOptions] = None):
        self.options = options or ClaudeAgentOptions(
            allowed_tools=["Read", "Write", "Bash", "Edit", "Grep", "Glob"],
            permission_mode="default",  # Options: default, acceptEdits, bypassPermissions, plan
        )
        self.client: Optional[ClaudeSDKClient] = None
    
    def print_banner(self):
        """Print welcome banner"""
        print(f"\n{Colors.BOLD}{Colors.CYAN}╔═══════════════════════════════════════╗")
        print("║   Claude Agent SDK - CLI Chat        ║")
        print(f"╚═══════════════════════════════════════╝{Colors.END}\n")
        print(f"{Colors.YELLOW}Type 'exit' or 'quit' to end the conversation")
        print("Type 'clear' to clear the screen")
        print(f"Press Ctrl+C to interrupt{Colors.END}\n")
    
    def print_separator(self):
        """Print a separator line"""
        print(f"{Colors.CYAN}{'─' * 60}{Colors.END}")
    
    async def get_user_input(self) -> Optional[str]:
        """Get input from user"""
        try:
            # Run input in executor to avoid blocking
            loop = asyncio.get_event_loop()
            user_input = await loop.run_in_executor(
                None,
                lambda: input(f"{Colors.GREEN}{Colors.BOLD}You: {Colors.END}")
            )
            return user_input.strip()
        except EOFError:
            return None
        except KeyboardInterrupt:
            return None
    
    async def process_message(self, message):
        """Process and display a message from Claude"""
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(f"{Colors.BLUE}{Colors.BOLD}Claude: {Colors.END}{block.text}")
                
                elif isinstance(block, ThinkingBlock):
                    # Show thinking process in dimmed color
                    print(f"{Colors.CYAN}💭 [Thinking]: {block.thinking[:100]}...{Colors.END}")
                
                elif isinstance(block, ToolUseBlock):
                    # Show tool usage
                    print(f"{Colors.YELLOW}🔧 Using tool: {block.name}{Colors.END}")
                    if block.name == "Bash":
                        cmd = block.input.get("command", "")
                        print(f"{Colors.YELLOW}   Command: {cmd}{Colors.END}")
                    elif block.name in ["Write", "Edit"]:
                        file_path = block.input.get("file_path", "")
                        print(f"{Colors.YELLOW}   File: {file_path}{Colors.END}")
                
                elif isinstance(block, ToolResultBlock):
                    # Show tool results (truncated for readability)
                    if hasattr(block, 'content') and block.content:
                        content_text = str(block.content[0].get('text', ''))[:200]
                        if len(content_text) > 0:
                            print(f"{Colors.CYAN}   ✓ Result: {content_text}...{Colors.END}")
        
        # Check if this is the end of the response
        if hasattr(message, 'subtype'):
            if message.subtype == 'success':
                print(f"{Colors.GREEN}✓ Task completed{Colors.END}")
            elif message.subtype == 'error':
                print(f"{Colors.RED}✗ Task failed{Colors.END}")
    
    async def chat_loop(self):
        """Main chat loop"""
        self.print_banner()
        
        try:
            async with ClaudeSDKClient(options=self.options) as client:
                self.client = client
                
                while True:
                    # Get user input
                    user_input = await self.get_user_input()
                    
                    if user_input is None:
                        print(f"\n{Colors.YELLOW}Goodbye!{Colors.END}")
                        break
                    
                    # Handle special commands
                    if user_input.lower() in ['exit', 'quit']:
                        print(f"\n{Colors.YELLOW}Goodbye!{Colors.END}")
                        break
                    
                    if user_input.lower() == 'clear':
                        print('\033[2J\033[H')  # Clear screen
                        self.print_banner()
                        continue
                    
                    if not user_input:
                        continue
                    
                    # Send query to Claude
                    try:
                        self.print_separator()
                        await client.query(user_input)
                        
                        # Receive and display responses
                        async for message in client.receive_response():
                            await self.process_message(message)
                        
                        self.print_separator()
                        print()  # Add blank line for readability
                    
                    except KeyboardInterrupt:
                        print(f"\n{Colors.YELLOW}⚠ Interrupted. Type 'exit' to quit or continue chatting.{Colors.END}\n")
                        continue
                    
                    except Exception as e:
                        print(f"{Colors.RED}Error: {str(e)}{Colors.END}\n")
                        continue
        
        except CLINotFoundError:
            print(f"{Colors.RED}Error: Claude Code CLI not found.{Colors.END}")
            print(f"{Colors.YELLOW}Please install it with: npm install -g @anthropic-ai/claude-code{Colors.END}")
            sys.exit(1)
        
        except ProcessError as e:
            print(f"{Colors.RED}Process error: {str(e)}{Colors.END}")
            sys.exit(1)
        
        except Exception as e:
            print(f"{Colors.RED}Unexpected error: {str(e)}{Colors.END}")
            sys.exit(1)


async def main():
    """Entry point"""
    # You can customize options here
    options = ClaudeAgentOptions(
        # Allowed tools that Claude can use
        allowed_tools=["Read", "Write", "Bash", "Edit", "Grep", "Glob", "TodoWrite"],
        
        # Permission mode options:
        # - "default": Default permission behavior
        # - "acceptEdits": Auto-accept file edits
        # - "bypassPermissions": Bypass all permission checks
        # - "plan": Use plan mode
        permission_mode="default",
        
        # Optional: Set working directory
        # cwd="/path/to/your/project",
        
        # Optional: Add system prompt
        # system_prompt="You are a helpful coding assistant specialized in Python.",
    )
    
    chat = ChatCLI(options=options)
    await chat.chat_loop()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Goodbye!{Colors.END}")
        sys.exit(0)

