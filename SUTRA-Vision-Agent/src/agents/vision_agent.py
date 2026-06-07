"""
Vision Agent - Main orchestrator for SUTRA Vision Agent
सभी agents को coordinate करता है
"""

from typing import Dict, Optional, List, Callable
from src.agents.link_agent import LinkAgent
from src.agents.setup_agent import SetupAgent
from src.core.os_detector import OSDetector
from src.utils.logger import get_logger

class VisionAgent:
    """Main orchestrator agent for SUTRA Vision Agent system"""
    
    def __init__(self):
        self.link_agent = LinkAgent()
        self.setup_agent = SetupAgent()
        self.os_detector = OSDetector()
        self.logger = get_logger()
    
    def get_system_analysis(self) -> Dict:
        """
        Analyze user's system
        
        Returns:
            System analysis dictionary
        """
        self.logger.section("System Analysis")
        
        system_info = self.os_detector.get_system_info()
        
        analysis = {
            'system_info': system_info.to_dict(),
            'installed_tools': self.setup_agent.check_prerequisites(
                ['python', 'node', 'git', 'docker']
            )
        }
        
        return analysis
    
    def recommend_setup(self, use_case: str = "general") -> Dict[str, str]:
        """
        Get recommended setup for specific use case
        
        Args:
            use_case: 'general', 'web_dev', 'data_science', 'ml'
        
        Returns:
            Recommended tools and versions
        """
        recommendations = {
            'general': {
                'python': '3.12.0',
                'node': '20.10.0',
                'git': '2.42.0',
                'docker': '24.0.0'
            },
            'web_dev': {
                'node': '20.10.0',
                'git': '2.42.0',
                'docker': '24.0.0',
                'vscode': '1.85.0'
            },
            'data_science': {
                'python': '3.12.0',
                'anaconda': '2023.09',
                'git': '2.42.0',
                'docker': '24.0.0'
            },
            'ml': {
                'python': '3.12.0',
                'cuda': '12.3',
                'git': '2.42.0',
                'docker': '24.0.0'
            }
        }
        
        return recommendations.get(use_case, recommendations['general'])
    
    def start_interactive_setup(self) -> None:
        """Start interactive setup wizard"""
        self.logger.section("SUTRA Vision Agent - Interactive Setup")
        
        print("\n🚀 Welcome to SUTRA Vision Agent Setup Wizard\n")
        print("Select setup type:")
        print("1. Express Setup (recommended)")
        print("2. Custom Setup")
        print("3. Check System Only")
        
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == '1':
            self._express_setup()
        elif choice == '2':
            self._custom_setup()
        elif choice == '3':
            self._system_check()
        else:
            print("Invalid choice")
    
    def _express_setup(self) -> None:
        """Express setup with default settings"""
        self.logger.info("Starting Express Setup...")
        
        tools = [
            {'name': 'python', 'version': '3.12.0'},
            {'name': 'node', 'version': '20.10.0'},
            {'name': 'git', 'version': '2.42.0'},
        ]
        
        results = self.setup_agent.setup_environment(
            environment_name="SUTRA-Express",
            tools=tools
        )
        
        # Generate report
        report = self.setup_agent.generate_setup_report(results)
        print(f"\n{report}")
    
    def _custom_setup(self) -> None:
        """Custom setup with user selection"""
        self.logger.info("Starting Custom Setup...")
        
        print("\nSelect tools to install:")
        print("1. Python")
        print("2. Node.js")
        print("3. Git")
        print("4. Docker")
        
        selections = input("Enter choices (comma-separated, e.g., 1,2,3): ").strip().split(',')
        
        tool_map = {
            '1': {'name': 'python', 'version': '3.12.0'},
            '2': {'name': 'node', 'version': '20.10.0'},
            '3': {'name': 'git', 'version': '2.42.0'},
            '4': {'name': 'docker', 'version': '24.0.0'}
        }
        
        tools = [tool_map[s.strip()] for s in selections if s.strip() in tool_map]
        
        if tools:
            results = self.setup_agent.setup_environment(
                environment_name="SUTRA-Custom",
                tools=tools
            )
            report = self.setup_agent.generate_setup_report(results)
            print(f"\n{report}")
        else:
            print("No valid tools selected")
    
    def _system_check(self) -> None:
        """Check system only"""
        analysis = self.get_system_analysis()
        
        print("\n=== System Analysis ===\n")
        print(f"OS: {analysis['system_info']['os']} {analysis['system_info']['os_version']}")
        print(f"Architecture: {analysis['system_info']['architecture']}")
        print(f"RAM: {analysis['system_info']['ram_gb']:.1f} GB")
        print(f"Python: {analysis['system_info']['python_version']}")
        
        print("\n=== Installed Tools ===\n")
        for tool, version in analysis['installed_tools'].items():
            status = "✓" if version else "✗"
            print(f"{status} {tool}: {version or 'Not installed'}")
    
    def orchestrate_setup(
        self,
        tools: List[Dict],
        progress_callback: Optional[Callable] = None
    ) -> Dict[str, bool]:
        """
        Orchestrate complete setup process
        
        Args:
            tools: List of tools to setup
            progress_callback: Progress callback
        
        Returns:
            Setup results
        """
        self.logger.section("SUTRA Vision Agent - Complete Setup")
        
        # System analysis
        analysis = self.get_system_analysis()
        self.logger.info("System analysis complete")
        
        # Setup environment
        results = self.setup_agent.setup_environment(tools=tools)
        
        return results


if __name__ == "__main__":
    agent = VisionAgent()
    
    # Start interactive setup
    agent.start_interactive_setup()
