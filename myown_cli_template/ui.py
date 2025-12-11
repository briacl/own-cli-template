from typing import List, Any, Union, Optional
import questionary
from rich import box
from rich.panel import Panel
from rich.text import Text

from .theme import console, prompt_style

# Configure Questionary defaults
questionary.prompts.common.PROMPTS_STYLE_OVERRIDES = {"qmark": ">"}
questionary.prompts.common.DEFAULT_QUESTION_PREFIX = ">"


class ModernMenu:
    """Wrapper around Questionary to ensure consistent Modern styling."""
    
    @staticmethod
    def select(question: str, choices: List[Any]) -> Any:
        return questionary.select(
            question,
            choices=choices,
            style=prompt_style,
            qmark=">"
        ).ask()

    @staticmethod
    def text(question: str, default: str = "") -> str:
        return questionary.text(
            question,
            default=default,
            style=prompt_style,
            qmark=">"
        ).ask()

    @staticmethod
    def confirm(question: str, default: bool = True) -> bool:
        return questionary.confirm(
            question,
            default=default,
            style=prompt_style,
            qmark=">"
        ).ask()
    
    @staticmethod
    def path(question: str, default: str = "", only_directories: bool = False) -> str:
        return questionary.path(
            question,
            default=default,
            only_directories=only_directories,
            style=prompt_style,
            qmark=">"
        ).ask()


def show_banner(title: str, subtitle: str = "") -> None:
    """Displays a Rich Panel banner."""
    title_text = Text(f"✨ {title} ✨", style="bold magenta", justify="center")
    content_list = [title_text]
    
    if subtitle:
        subtitle_text = Text(subtitle, style="bold white", justify="center")
        content_list.append(Text("\n"))
        content_list.append(subtitle_text)

    content = Text.assemble(*content_list)

    panel = Panel(
        content,
        box=box.ROUNDED,
        border_style="cyan",
        padding=(1, 4),
    )

    console.print()
    console.print(panel)
    console.print()
