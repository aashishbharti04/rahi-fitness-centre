"""Terminal UI helpers built on `rich`.

This is the "presentation layer". It renders banners, menus, tables, spinners
(loading states), empty/error states and the project footer. Rich automatically
adapts colours to the terminal's light or dark theme, giving us the CLI
equivalent of dark/light-mode support.

All `rich` usage is isolated here so the rest of the codebase stays free of
presentation concerns and remains testable without a terminal.
"""

from __future__ import annotations

import sys
import time
from collections.abc import Iterator, Sequence
from contextlib import contextmanager, suppress

from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from rich.text import Text
from rich.theme import Theme

from . import __version__

_THEME = Theme(
    {
        "brand": "bold cyan",
        "accent": "magenta",
        "success": "bold green",
        "error": "bold red",
        "warning": "yellow",
        "muted": "dim",
        "heading": "bold white",
    }
)

# Footer contact / social details (single source of truth).
AUTHOR = "Aashish Bharti"
EMAIL = "aashish@marketdoctorsonline.com"
LINKS = {
    "LinkedIn": "https://in.linkedin.com/in/aashana1012",
    "GitHub": "https://github.com/aashishbharti04",
    "YouTube": "https://www.youtube.com/@CodeWithAsur",
    "Instagram": "https://www.instagram.com/asurwave1012",
}


def _ensure_utf8_output() -> None:
    """Make stdout/stderr UTF-8 so Unicode glyphs render on every platform.

    Windows consoles often default to a legacy code page (e.g. cp1252) that
    cannot encode characters like ``✔`` or ``•``, which would crash output.
    Reconfiguring to UTF-8 with ``errors='replace'`` guarantees we never raise.
    """
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            with suppress(ValueError, OSError):  # pragma: no cover
                reconfigure(encoding="utf-8", errors="replace")


class UI:
    """A high-level wrapper around a Rich console."""

    def __init__(self, centre_name: str = "RAHI Fitness Centre") -> None:
        self.centre_name = centre_name
        _ensure_utf8_output()
        self.console = Console(theme=_THEME)

    # -- output ---------------------------------------------------------------

    def banner(self) -> None:
        title = Text(self.centre_name.upper(), style="brand", justify="center")
        subtitle = Text(
            f"Gym Management System  •  v{__version__}",
            style="muted",
            justify="center",
        )
        body = Align.center(Text.assemble(title, "\n", subtitle))
        self.console.print(Panel(body, border_style="accent", padding=(1, 4)))

    def heading(self, text: str) -> None:
        self.console.print(f"\n[heading]{text}[/heading]")

    def success(self, message: str) -> None:
        self.console.print(f"[success]✔ {message}[/success]")

    def error(self, message: str) -> None:
        self.console.print(f"[error]✘ {message}[/error]")

    def warning(self, message: str) -> None:
        self.console.print(f"[warning]! {message}[/warning]")

    def info(self, message: str) -> None:
        self.console.print(f"[muted]{message}[/muted]")

    def empty_state(self, message: str) -> None:
        """Render a friendly empty state instead of printing nothing."""
        self.console.print(
            Panel(
                Align.center(Text(f"📭  {message}", style="muted")),
                border_style="muted",
                padding=(1, 2),
            )
        )

    def menu(self, title: str, options: Sequence[tuple[str, str]]) -> None:
        table = Table(show_header=False, box=None, padding=(0, 2))
        table.add_column(justify="right", style="accent", no_wrap=True)
        table.add_column(style="heading")
        for key, label in options:
            table.add_row(key, label)
        self.console.print(
            Panel(
                table,
                title=f"[brand]{title}[/brand]",
                border_style="accent",
                padding=(1, 2),
            )
        )

    def table(
        self, title: str, columns: Sequence[str], rows: Sequence[Sequence[object]]
    ) -> None:
        table = Table(
            title=title, header_style="brand", border_style="muted", expand=True
        )
        for column in columns:
            table.add_column(column)
        for row in rows:
            table.add_row(*(str(cell) for cell in row))
        self.console.print(table)

    @contextmanager
    def loading(self, message: str = "Working") -> Iterator[None]:
        """Spinner-based loading state for slower operations."""
        with self.console.status(f"[accent]{message}…", spinner="dots"):
            yield

    def footer(self) -> None:
        """Professional footer shown on exit — contact, socials, copyright."""
        links = "   ".join(
            f"[accent]{name}[/accent] {url}" for name, url in LINKS.items()
        )
        body = Text.from_markup(
            f"[brand]{self.centre_name}[/brand]\n"
            f"[muted]Maintained by {AUTHOR}  •  {EMAIL}[/muted]\n\n"
            f"{links}\n\n"
            f"[muted]© {self.centre_name}. All rights reserved.[/muted]\n"
            f"[muted]Open source — free for educational, learning and "
            f"community contributions.[/muted]"
        )
        self.console.print(
            Panel(Align.center(body), border_style="accent", padding=(1, 2))
        )

    # -- input ----------------------------------------------------------------

    def ask(
        self, prompt: str, *, password: bool = False, default: str | None = None
    ) -> str:
        # Rich masks passwords by reading the terminal char-by-char, which hangs
        # on piped / non-interactive stdin (e.g. tests, CI, scripts). When stdin
        # is not a TTY, fall back to a plain line read so the app stays scriptable.
        mask = password and sys.stdin.isatty()
        return Prompt.ask(
            f"[heading]{prompt}[/heading]",
            password=mask,
            default=default,
            console=self.console,
        )

    def pause(self, seconds: float = 0.4) -> None:
        """Tiny deliberate pause so success/loading states are perceivable."""
        time.sleep(seconds)
