import time
from ..theme import Colors
from ..ui import ModernMenu

class ViteScaffolder:
    def __init__(self, project_name: str = "my-project"):
        self.project_name = project_name

    def run(self):
        """Runs the full scaffolding simulation."""
        self._simulate_typing_command()
        self._show_scaffolding_header()
        
        # User Interaction (using ModernMenu as requested)
        framework = ModernMenu.select(
            "Select a framework:",
            choices=["Vanilla", "Vue", "React", "Preact", "Lit", "Svelte", "Solid", "Qwik", "Others"]
        )
        
        variant = ModernMenu.select(
            "Select a variant:",
            choices=["TypeScript", "TypeScript + SWC", "JavaScript", "JavaScript + SWC", "Remix ↗"]
        )
        
        # Resume Animation
        self._show_file_creation(framework, variant)
        self._show_footer()

    def _simulate_typing_command(self):
        print(f"\n{Colors.BRIGHT_CYAN}>{Colors.RESET} npm create vite@latest {self.project_name}")
        time.sleep(0.5)
        
        print(f"{Colors.BRIGHT_CYAN}>{Colors.RESET} npx")
        time.sleep(0.3)
        
        print(f"{Colors.BRIGHT_CYAN}>{Colors.RESET} create-vite {self.project_name}")
        time.sleep(0.4)

    def _show_scaffolding_header(self):
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")
        time.sleep(0.2)
        
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}   {Colors.BRIGHT_CYAN}{Colors.BOLD}Vite {Colors.BRIGHT_YELLOW}v5.4.2{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")
        time.sleep(0.3)
        
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}   {Colors.GREEN}Scaffolding project in{Colors.RESET} {Colors.CYAN}./{self.project_name}{Colors.RESET}...")
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")
        time.sleep(0.4)

    def _show_file_creation(self, framework, variant):
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")
        time.sleep(0.3)
        
        files = [
            "package.json", "tsconfig.json", "tsconfig.node.json",
            "vite.config.ts", "index.html", ".gitignore", "README.md",
            "public/vite.svg", "src/main.tsx", "src/App.tsx",
            "src/App.css", "src/index.css", "src/assets/react.svg",
            "src/vite-env.d.ts", ".eslintrc.cjs"
        ]
        
        for file in files:
            print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}   {Colors.GREEN}✓{Colors.RESET} {Colors.DIM}{file}{Colors.RESET}")
            time.sleep(0.05)
        
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")
        time.sleep(0.2)

    def _show_footer(self):
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}   {Colors.GREEN}Done. Now run:{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}     {Colors.CYAN}cd {self.project_name}{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}     {Colors.CYAN}npm install{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}     {Colors.CYAN}npm run dev{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")
        time.sleep(0.2)
        
        print(f"{Colors.BRIGHT_CYAN}╰──────────────────────────────────────────────────────────╯{Colors.RESET}")
        print()
