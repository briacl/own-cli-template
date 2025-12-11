import time
import shutil
import random
from ..theme import Colors

class DownloadSimulator:
    def __init__(self, total_bytes: int = 50_000_000):
        self.total_bytes = total_bytes

    def human_readable(self, nbytes):
        if nbytes < 1024:
            return f"{nbytes} B"
        for unit in ['KB', 'MB', 'GB', 'TB']:
            nbytes /= 1024.0
            if nbytes < 1024.0:
                return f"{nbytes:.2f} {unit}"
        return f"{nbytes:.2f} PB"

    def print_progress_bar(self, prefix, downloaded, total, speed, elapsed):
        term_width = shutil.get_terminal_size((80, 20)).columns
        # Limit bar width to prevent wrapping issues
        bar_width = max(10, min(60, term_width - 55)) 
        frac = downloaded / total if total > 0 else 0.0
        percent = frac * 100
        eta = (total - downloaded) / speed if speed > 0 else 0

        # Bar characters
        filled_char = '─'
        filled = int(bar_width * frac)
        empty = bar_width - filled
        bar = f"[{(filled_char * filled) + (' ' * empty)}]"
        
        line = (
            f"{prefix} {Colors.CYAN}{bar}{Colors.RESET} "
            f"{Colors.BOLD}{percent:6.2f}%{Colors.RESET} "
            f"{Colors.GREEN}{self.human_readable(downloaded)}/{self.human_readable(total)}{Colors.RESET} "
            f"{Colors.YELLOW}{self.human_readable(speed)}/s{Colors.RESET} "
            f"{Colors.BRIGHT_BLACK}ETA: {int(eta):3d}s{Colors.RESET}"
        )

        if len(line) > term_width:
            line = line[:term_width - 3] + '...'

        print('\r' + line, end='', flush=True)

    def run(self, target_seconds: float = 3.0):
        """Simulates the download."""
        downloaded = 0
        start = time.time()
        last = start
        speeds = []
        
        # Newline before starting
        print()

        try:
            while downloaded < self.total_bytes:
                now = time.time()
                elapsed = now - start

                remaining = self.total_bytes - downloaded
                remaining_time = max(0.01, target_seconds - elapsed)

                if elapsed >= target_seconds:
                    downloaded = self.total_bytes
                    avg_speed = remaining / max(0.0001, elapsed)
                    self.print_progress_bar(Colors.BOLD + 'Téléchargement:' + Colors.RESET, downloaded, self.total_bytes, avg_speed, elapsed)
                    break

                desired_speed = remaining / remaining_time
                jitter = random.uniform(0.96, 1.04)
                speed = max(1, int(desired_speed * jitter))

                dt = max(0.02, min(0.2, now - last))
                chunk = int(speed * dt)
                if chunk < 1:
                    chunk = 1

                downloaded += chunk
                if downloaded > self.total_bytes:
                    downloaded = self.total_bytes

                speeds.append(chunk / dt if dt > 0 else speed)
                if len(speeds) > 8:
                    speeds.pop(0)
                avg_speed = sum(speeds) / len(speeds) if speeds else speed

                self.print_progress_bar(Colors.BOLD + 'Téléchargement:' + Colors.RESET, downloaded, self.total_bytes, avg_speed, elapsed)

                last = now
                time.sleep(0.03)

            total_time = time.time() - start
            print('\n')
            print(f"{Colors.GREEN}Téléchargement terminé en {int(total_time)}s ({self.human_readable(self.total_bytes)}){Colors.RESET}")
            print()
            
        except KeyboardInterrupt:
            print('\n' + Colors.RED + 'Téléchargement annulé.' + Colors.RESET)
