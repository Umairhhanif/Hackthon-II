"""Rich console wrapper for styled output with animations.

Implements Task-ID: T017, T018, T019, T020, T022, T033, T034
Enhanced with beautiful animations and emojis.
"""

import time

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.align import Align
from rich.live import Live
from rich.spinner import Spinner

from src.models.task import Task, TaskStatus


# Beautiful ASCII Art Banner
BANNER = """
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║   ████████╗ ██████╗ ██████╗  ██████╗                       ║
║   ╚══██╔══╝██╔═══██╗██╔══██╗██╔═══██╗                      ║
║      ██║   ██║   ██║██║  ██║██║   ██║                      ║
║      ██║   ██║   ██║██║  ██║██║   ██║                      ║
║      ██║   ╚██████╔╝██████╔╝╚██████╔╝                      ║
║      ╚═╝    ╚═════╝ ╚═════╝  ╚═════╝                       ║
║                                                            ║
║          ✨ Task Manager Extraordinaire ✨                 ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
"""


class TodoConsole:
    """Wrapper for rich console with project-specific styling.

    Implements Task-ID: T017

    Provides styled output methods for success, error, warning messages
    and task display functionality with beautiful animations.
    """

    def __init__(self) -> None:
        """Initialize the rich console.

        Implements Task-ID: T017
        """
        self._console = Console()
        self._show_welcome()

    def _show_welcome(self) -> None:
        """Display animated welcome screen."""
        self._console.clear()
        
        # Gradient-like effect for banner
        banner_text = Text(BANNER)
        banner_text.stylize("bold cyan")
        
        self._console.print(banner_text)
        
        # Typing animation for welcome message
        welcome_msg = "🚀 Welcome to Todo Manager! Let's be productive today! 🎯"
        self._type_text(welcome_msg, style="bold magenta")
        self._console.print()
        time.sleep(0.5)

    def _type_text(self, text: str, style: str = "white", delay: float = 0.03) -> None:
        """Create typing animation effect.
        
        Args:
            text: The text to type out.
            style: Rich style to apply.
            delay: Delay between each character.
        """
        styled_text = Text(style=style)
        with Live(styled_text, console=self._console, refresh_per_second=30, transient=True):
            for char in text:
                styled_text.append(char)
                time.sleep(delay)
        self._console.print(styled_text)

    def success(self, message: str) -> None:
        """Display a success message with animation.

        Implements Task-ID: T018

        Args:
            message: The success message to display.
        """
        # Animated success with sparkles
        box = Panel(
            f"[bold green]✅ {message}[/bold green]",
            border_style="green",
            box=__import__('rich.box', fromlist=['ROUNDED']).ROUNDED,
        )
        self._console.print(box)

    def error(self, message: str) -> None:
        """Display an error message with animation.

        Implements Task-ID: T019

        Args:
            message: The error message to display.
        """
        box = Panel(
            f"[bold red]❌ {message}[/bold red]",
            border_style="red",
            box=__import__('rich.box', fromlist=['HEAVY']).HEAVY,
        )
        self._console.print(box)

    def warning(self, message: str) -> None:
        """Display a warning message with animation.

        Implements Task-ID: T020

        Args:
            message: The warning message to display.
        """
        box = Panel(
            f"[bold yellow]⚠️  {message}[/bold yellow]",
            border_style="yellow",
            box=__import__('rich.box', fromlist=['ROUNDED']).ROUNDED,
        )
        self._console.print(box)

    def display_menu(self) -> None:
        """Display the main menu in a beautiful animated panel.

        Implements Task-ID: T022
        """
        menu_text = """
[bold cyan]┌─────────────────────────────────┐[/bold cyan]
[bold cyan]│[/bold cyan]                                 [bold cyan]│[/bold cyan]
[bold cyan]│[/bold cyan]  [bold white]📝  1.[/bold white] [cyan]Add Task[/cyan]              [bold cyan]│[/bold cyan]
[bold cyan]│[/bold cyan]  [bold white]📋  2.[/bold white] [cyan]List Tasks[/cyan]            [bold cyan]│[/bold cyan]
[bold cyan]│[/bold cyan]  [bold white]✅  3.[/bold white] [green]Mark Complete[/green]         [bold cyan]│[/bold cyan]
[bold cyan]│[/bold cyan]  [bold white]🗑️   4.[/bold white] [yellow]Delete Task[/yellow]           [bold cyan]│[/bold cyan]
[bold cyan]│[/bold cyan]  [bold white]👋  5.[/bold white] [red]Exit[/red]                  [bold cyan]│[/bold cyan]
[bold cyan]│[/bold cyan]                                 [bold cyan]│[/bold cyan]
[bold cyan]└─────────────────────────────────┘[/bold cyan]
"""
        panel = Panel(
            Align.center(menu_text.strip()),
            title="[bold magenta]✨ Todo Manager ✨[/bold magenta]",
            subtitle="[dim italic]Choose an option[/dim italic]",
            border_style="magenta",
            box=__import__('rich.box', fromlist=['DOUBLE']).DOUBLE,
            padding=(1, 2),
        )
        self._console.print()
        self._console.print(panel)

    def display_tasks(self, tasks: list[Task]) -> None:
        """Display tasks in a beautiful formatted rich table.

        Implements Task-ID: T033, T034

        Args:
            tasks: List of Task objects to display.
        """
        table = Table(
            title="[bold cyan]📋 Your Tasks[/bold cyan]",
            title_style="bold cyan",
            border_style="cyan",
            box=__import__('rich.box', fromlist=['ROUNDED']).ROUNDED,
            show_header=True,
            header_style="bold magenta",
            row_styles=["", "dim"],  # Alternating row colors
        )
        
        table.add_column("🔢 ID", style="bold cyan", justify="center", width=6)
        table.add_column("📝 Title", style="white", min_width=20)
        table.add_column("📊 Status", justify="center", width=15)

        for task in tasks:
            # Apply status-based styling with emojis
            if task.status == TaskStatus.COMPLETED:
                title_style = f"[dim strikethrough green]{task.title}[/dim strikethrough green]"
                status_style = "[bold green]✅ Done[/bold green]"
            else:
                title_style = f"[bold white]{task.title}[/bold white]"
                status_style = "[bold yellow]⏳ Pending[/bold yellow]"

            table.add_row(str(task.id), title_style, status_style)

        self._console.print()
        self._console.print(table)
        self._console.print()

    def show_spinner(self, message: str, duration: float = 1.0) -> None:
        """Show a loading spinner animation.
        
        Args:
            message: The message to display with spinner.
            duration: How long to show the spinner.
        """
        with Live(
            Spinner("dots", text=f"[cyan]{message}[/cyan]"),
            console=self._console,
            transient=True,
        ):
            time.sleep(duration)

    def goodbye(self) -> None:
        """Display animated goodbye message."""
        self._console.print()
        goodbye_text = """
[bold magenta]╔════════════════════════════════════════╗[/bold magenta]
[bold magenta]║[/bold magenta]                                        [bold magenta]║[/bold magenta]
[bold magenta]║[/bold magenta]   [bold cyan]👋 Thanks for using Todo Manager![/bold cyan]   [bold magenta]║[/bold magenta]
[bold magenta]║[/bold magenta]                                        [bold magenta]║[/bold magenta]
[bold magenta]║[/bold magenta]      [yellow]Have a productive day! 🌟[/yellow]         [bold magenta]║[/bold magenta]
[bold magenta]║[/bold magenta]                                        [bold magenta]║[/bold magenta]
[bold magenta]╚════════════════════════════════════════╝[/bold magenta]
"""
        self._console.print(goodbye_text)
        time.sleep(0.5)

    def print(self, message: str) -> None:
        """Print a message to the console.

        Args:
            message: The message to print.
        """
        self._console.print(message)

    def input(self, prompt: str) -> str:
        """Get input from the user.

        Args:
            prompt: The prompt to display.

        Returns:
            The user's input as a string.
        """
        return self._console.input(prompt)

    def clear(self) -> None:
        """Clear the console screen."""
        self._console.clear()
