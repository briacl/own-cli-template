#!/usr/bin/env python3
import sys
import time

# Ensure we can import the local package
from pathlib import Path
sys.path.append(str(Path(__file__).parent))

from myown_cli_template import show_banner, ModernMenu, console
from myown_cli_template.animations import ViteScaffolder, DownloadSimulator

def main():
    # 1. Show "Willkommen" inspired banner
    show_banner("MYOWN CLI TEMPLATE", "The best of both worlds")

    # 2. Modern Menu Interaction (Willkommen Style)
    action = ModernMenu.select(
        "What would you like to demo?",
        choices=[
            "🚀 Full Project Setup (Scaffold + Download)",
            "📦 Just the Scaffolding Animation",
            "⬇️  Just the Download Animation",
            "❌ Exit"
        ]
    )

    if "Exit" in action:
        console.print("[yellow]Bye![/yellow]")
        return

    # 3. Download Simulation (if chosen)
    if "Download" in action or "Full" in action:
        console.print("\n[bold cyan]Step 1: Downloading resources...[/bold cyan]")
        dl_sim = DownloadSimulator(total_bytes=25_000_000)
        dl_sim.run(target_seconds=3.0)
    
    # 4. Vite Scaffolding Animation (if chosen)
    if "Scaffolding" in action or "Full" in action:
        if "Full" in action:
             console.print("\n[bold cyan]Step 2: Scaffolding project...[/bold cyan]")
        
        project_name = ModernMenu.text("Enter project name:", default="my-awesome-app")
        
        scaffolder = ViteScaffolder(project_name=project_name)
        scaffolder.run()

    console.print("\n[bold green]✨ All done! Enjoy your new CLI template.[/bold green]")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
