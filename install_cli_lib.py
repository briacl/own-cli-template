#!/usr/bin/env python3
import sys
import os
import time
import shutil
import subprocess
from pathlib import Path

# --- ANSI Colors (Self-contained) ---
class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    RED = '\033[31m'
    GREY = '\033[90m'
    BRIGHT_CYAN = '\033[96m'

print(f"DEBUG: Colors has: {dir(Colors)}")

# --- Animation Helpers ---
def human_readable(nbytes):
    if nbytes < 1024:
        return f"{nbytes} B"
    for unit in ['KB', 'MB', 'GB', 'TB']:
        nbytes /= 1024.0
        if nbytes < 1024.0:
            return f"{nbytes:.2f} {unit}"
    return f"{nbytes:.2f} PB"

def print_progress_bar(prefix, downloaded, total, speed, elapsed):
    term_width = shutil.get_terminal_size((80, 20)).columns
    bar_width = max(10, min(60, term_width - 55))
    frac = downloaded / total if total > 0 else 0.0
    percent = frac * 100
    eta = (total - downloaded) / speed if speed > 0 else 0
    
    filled_char = '─'
    filled = int(bar_width * frac)
    empty = bar_width - filled
    bar = f"[{(filled_char * filled) + (' ' * empty)}]"
    
    line = (
        f"{prefix} {Colors.CYAN}{bar}{Colors.RESET} "
        f"{Colors.BOLD}{percent:6.2f}%{Colors.RESET} "
        f"{Colors.GREEN}{human_readable(downloaded)}/{human_readable(total)}{Colors.RESET} "
        f"{Colors.YELLOW}{human_readable(speed)}/s{Colors.RESET} "
        f"{Colors.GREY}ETA: {int(eta):3d}s{Colors.RESET}"
    )
    if len(line) > term_width:
        line = line[:term_width - 3] + '...'
    print('\r' + line, end='', flush=True)

def simulate_download():
    print(f"\n{Colors.BOLD}Step 1: Downloading Library Sources...{Colors.RESET}")
    total_bytes = 12_500_000 # Fake size
    downloaded = 0
    start = time.time()
    last = start
    target_seconds = 2.5
    
    while downloaded < total_bytes:
        now = time.time()
        elapsed = now - start
        if elapsed >= target_seconds:
            downloaded = total_bytes
        else:
            remaining = total_bytes - downloaded
            remaining_time = target_seconds - elapsed
            speed = remaining / remaining_time
            dt = now - last
            chunk = int(speed * dt)
            downloaded += chunk
            if downloaded > total_bytes: downloaded = total_bytes
            
        print_progress_bar("Fetching:", downloaded, total_bytes, total_bytes/target_seconds, elapsed)
        if downloaded >= total_bytes: break
        
        last = now
        time.sleep(0.04)
    print("\n")

def simulate_scaffold_and_copy(source_path: Path, target_path: Path):
    print(f"{Colors.BOLD}Step 2: Installing 'myown_cli_template'...{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")
    time.sleep(0.2)
    
    # Files to copy/create
    files_to_install = []
    
    # Real copy logic
    src_dir = source_path / "myown_cli_template"
    dst_dir = target_path / "myown_cli_template"
    
    if not src_dir.exists():
        print(f"{Colors.RED}Error: Source library not found at {src_dir}{Colors.RESET}")
        return

    # Delete existing if any
    if dst_dir.exists():
        shutil.rmtree(dst_dir)
    
    # Create destination
    dst_dir.mkdir(parents=True, exist_ok=True)
    
    # Walk and Copy
    for root, dirs, files in os.walk(src_dir):
        # ignore __pycache__
        if "__pycache__" in dirs:
            dirs.remove("__pycache__")
            
        rel_root = Path(root).relative_to(src_dir)
        target_root = dst_dir / rel_root
        target_root.mkdir(parents=True, exist_ok=True)
        
        for f in files:
            if f == "__init__.py" or f.endswith(".py"):
                files_to_install.append(rel_root / f)
                shutil.copy2(Path(root) / f, target_root / f)

    # Animation
    for f in files_to_install:
        print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}   {Colors.GREEN}✓{Colors.RESET} {Colors.DIM}myown_cli_template/{f}{Colors.RESET}")
        time.sleep(0.05)

    print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}   {Colors.GREEN}Library code installed.{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}|{Colors.RESET}")


def install_dependencies():
    print(f"{Colors.BOLD}Step 3: Installing Dependencies (rich, questionary, ollama)...{Colors.RESET}")
    required = ["rich", "questionary", "ollama"]
    
    for pkg in required:
        print(f"{Colors.BRIGHT_CYAN}>{Colors.RESET} pip install {pkg}")
        try:
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", pkg, "--quiet", "--disable-pip-version-check"],
                stdout=subprocess.DEVNULL
            )
            print(f"{Colors.GREEN}✓ Installed {pkg}{Colors.RESET}")
        except subprocess.CalledProcessError:
             print(f"{Colors.RED}✗ Failed to install {pkg}{Colors.RESET}")
    
    print()

def main():
    # Setup paths
    # Assuming this script is at the root of 'own-cli-template'
    script_location = Path(__file__).parent.resolve()
    current_working_dir = Path.cwd()
    
    print(f"\n{Colors.MAGENTA}✨ MYOWN CLI TEMPLATE INSTALLER ✨{Colors.RESET}\n")
    print(f"Source: {script_location}")
    print(f"Target: {current_working_dir}")
    
    simulate_download()
    simulate_scaffold_and_copy(script_location, current_working_dir)
    install_dependencies()
    
    print(f"{Colors.BOLD}{Colors.GREEN}✨ Installation Complete!{Colors.RESET}")
    print(f"You can now use {Colors.CYAN}from myown_cli_template import ...{Colors.RESET} in your scripts here.")
    print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
