from questionary import Style
from rich.console import Console

# Rich Console Shared Instance
console = Console()

# --- COLORS (Merged from npm_create_vite_clean and common Rich styles) ---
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
    
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    
    # Backgrounds can be added if needed
    BG_CYAN = '\033[46m'

# --- QUESTIONARY STYLE (From willkommen_v2) ---
# "Modern" style using Cyan/Magenta accents
prompt_style = Style([
    ("qmark", "fg:#06b6d4 bold"),  # Cyan '>'
    ("question", "bold fg:#ffffff"), # Bold White
    ("answer", "fg:#06b6d4 bold"),  # Cyan Answer
    ("pointer", "fg:#06b6d4 bold"), # Cyan Pointer
    ("highlighted", "fg:#06b6d4 bold"), # Cyan Highlight
    ("selected", "fg:#d946ef bold"), # Magenta Selected
    ("separator", "fg:#6c7086"),
    ("instruction", "fg:#94a3b8"),
    ("text", "fg:#ffffff"),
    ("disabled", "fg:#6c7086 italic"),
])
