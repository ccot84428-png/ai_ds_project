"""
SUTRA Vision Agent - Main Entry Point
Run the complete application
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

def main():
    """Main entry point"""
    import argparse
    from src.agents.vision_agent import VisionAgent
    from src.api.routes import app
    import uvicorn
    
    parser = argparse.ArgumentParser(
        description="SUTRA Vision Agent - Smart Setup System"
    )
    parser.add_argument(
        'command',
        nargs='?',
        default='help',
        choices=['setup', 'api', 'detect', 'help'],
        help='Command to run'
    )
    parser.add_argument(
        '--port',
        type=int,
        default=8000,
        help='API port (for api command)'
    )
    parser.add_argument(
        '--host',
        default='0.0.0.0',
        help='API host (for api command)'
    )
    
    args = parser.parse_args()
    
    if args.command == 'setup':
        # Run interactive setup
        agent = VisionAgent()
        agent.start_interactive_setup()
    
    elif args.command == 'api':
        # Start API server
        print(f"🚀 Starting SUTRA Vision Agent API on {args.host}:{args.port}")
        print(f"📚 API Docs: http://{args.host}:{args.port}/docs")
        print(f"🌐 Web UI: http://{args.host}:{args.port}")
        uvicorn.run(
            app,
            host=args.host,
            port=args.port,
            log_level="info"
        )
    
    elif args.command == 'detect':
        # Run system detection
        agent = VisionAgent()
        analysis = agent.get_system_analysis()
        print("\n=== System Analysis ===\n")
        for key, value in analysis['system_info'].items():
            print(f"{key}: {value}")
        print("\n=== Installed Tools ===\n")
        for tool, version in analysis['installed_tools'].items():
            status = "✓" if version else "✗"
            print(f"{status} {tool}: {version or 'Not installed'}")
    
    else:
        # Show help
        parser.print_help()


if __name__ == "__main__":
    main()
