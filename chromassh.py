#!/usr/bin/env python3
"""
ChromaSSH - A stylish terminal SSH client with animated chroma effects.
Connect to your servers in style. Supports multiple connection profiles.
"""

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.align import Align
from rich.text import Text
from rich.live import Live
from rich.table import Table
from rich.prompt import Prompt
import time
import subprocess
import os
import math
import sys

console = Console()

# ================== CONFIGURATION ==================
# Add as many connection profiles as you want.
# Leave fields empty ("") if you want to be prompted for that value.

PROFILES = {
    "1": {
        "name": "Production Server",
        "host": "192.168.1.100",
        "user": "root",
        "port": "22",
        "key": r"C:\Users\YourName\.ssh\id_ed25519",   # Windows example
        # "key": "/home/yourname/.ssh/id_ed25519",    # Linux / macOS example
    },
    "2": {
        "name": "Dev / Staging",
        "host": "dev.example.com",
        "user": "deploy",
        "port": "22",
        "key": "",
    },
    "3": {
        "name": "Home Lab",
        "host": "10.0.0.50",
        "user": "admin",
        "port": "2222",
        "key": "",
    },
    # Add more profiles here...
}

# ===================================================


def chroma_banner():
    """Ultra-smooth chroma / rainbow banner with wave + diagonal effects"""

    lines = [
        r"   ██████╗██╗  ██╗██████╗  ██████╗ ███╗   ███╗ █████╗ ",
        r"  ██╔════╝██║  ██║██╔══██╗██╔═══██╗████╗ ████║██╔══██╗",
        r"  ██║     ███████║██████╔╝██║   ██║██╔████╔██║███████║",
        r"  ██║     ██╔══██║██╔══██╗██║   ██║██║╚██╔╝██║██╔══██║",
        r"  ╚██████╗██║  ██║██║  ██║╚██████╔╝██║ ╚═╝ ██║██║  ██║",
        r"   ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝",
        r"",
        r"          ★  S T Y L I S H   S S H   C L I E N T  ★",
        r"                 ─  connect in color  ─"
    ]

    colors = [
        "#ff0080", "#ff0066", "#ff0040", "#ff4000", "#ff8000",
        "#ffbf00", "#ffff00", "#bfff00", "#80ff00", "#40ff00",
        "#00ff40", "#00ff80", "#00ffbf", "#00ffff", "#00bfff",
        "#0080ff", "#0040ff", "#4000ff", "#8000ff", "#bf00ff",
        "#ff00ff", "#ff00bf", "#ff0080"
    ]

    with Live(console=console, refresh_per_second=22, transient=True) as live:
        for frame in range(55):
            text = Text()

            for y, line in enumerate(lines):
                for x, char in enumerate(line):
                    if char == " ":
                        text.append(" ")
                        continue

                    wave = math.sin((x * 0.17) + (frame * 0.28)) * 3.2
                    diagonal = (x + y * 2.1) * 0.65
                    pulse = math.sin(frame * 0.14) * 1.8

                    index = int((diagonal + wave + pulse + frame) % len(colors))
                    color = colors[index]

                    text.append(char, style=color)

                text.append("\n")

            live.update(Align.center(text))
            time.sleep(0.038)

    console.print()


def show_profile_menu():
    """Display available connection profiles and let the user choose"""

    table = Table(
        title="[bold bright_cyan]Available Connections[/bold bright_cyan]",
        show_header=True,
        header_style="bold magenta",
        border_style="bright_blue",
        expand=False
    )
    table.add_column("#", style="bold yellow", justify="center", width=4)
    table.add_column("Name", style="bold white")
    table.add_column("User", style="green")
    table.add_column("Host", style="cyan")
    table.add_column("Port", style="yellow", justify="center")

    for key, profile in PROFILES.items():
        table.add_row(
            key,
            profile.get("name", "Unnamed"),
            profile.get("user", "—"),
            profile.get("host", "—"),
            profile.get("port", "22"),
        )

    table.add_row("c", "[italic]Custom connection[/italic]", "—", "—", "—")
    table.add_row("q", "[italic red]Quit[/italic red]", "—", "—", "—")

    console.print(table)
    console.print()

    choice = Prompt.ask(
        "[bold cyan]Select connection[/bold cyan]",
        choices=list(PROFILES.keys()) + ["c", "q"],
        default="1"
    )

    return choice


def get_custom_connection():
    """Prompt user for a one-time custom connection"""
    console.print(Panel.fit(
        "[bold]Custom Connection[/bold]",
        border_style="bright_blue"
    ))

    host = Prompt.ask("[cyan]Host / IP[/cyan]").strip()
    if not host:
        console.print("[bold red]Host is required.[/bold red]")
        sys.exit(1)

    user = Prompt.ask("[cyan]Username[/cyan]", default="root").strip()
    port = Prompt.ask("[cyan]Port[/cyan]", default="22").strip()
    key  = Prompt.ask("[cyan]Private key path (leave empty for password)[/cyan]", default="").strip()

    return {
        "name": "Custom",
        "host": host,
        "user": user,
        "port": port,
        "key": key
    }


def connect_to(profile: dict):
    """Connect using the given profile"""

    host = profile.get("host", "").strip()
    user = profile.get("user", "").strip() or "root"
    port = profile.get("port", "").strip() or "22"
    private_key = profile.get("key", "").strip()

    if not host:
        console.print("[bold red]Error:[/] Host is missing in this profile.")
        sys.exit(1)

    key_display = private_key if private_key else "[dim]password authentication[/dim]"

    console.print(Panel.fit(
        f"[bold white]Profile:[/] [bright_magenta]{profile.get('name', 'Unnamed')}[/bright_magenta]\n"
        f"[bold white]Target:[/]  [bright_cyan]{host}[/bright_cyan]\n"
        f"[bold white]User:[/]    [bright_green]{user}[/bright_green]\n"
        f"[bold white]Port:[/]    [bright_yellow]{port}[/bright_yellow]\n"
        f"[bold white]Key:[/]     [bright_magenta]{key_display}[/bright_magenta]",
        title="[bold bright_blue]◆ Connection Info ◆[/bold bright_blue]",
        border_style="bright_blue"
    ))
    console.print()

    with Progress(
        SpinnerColumn(spinner_name="dots12"),
        TextColumn("[bold bright_cyan]Establishing secure connection..."),
        console=console,
        transient=True
    ) as progress:
        progress.add_task("connect", total=None)
        time.sleep(1.4)

    if private_key and not os.path.exists(private_key):
        console.print(f"[bold red]✘ Private key not found:[/] {private_key}")
        sys.exit(1)

    console.print(Panel.fit(
        "[bold bright_green]✓ Ready — launching SSH session[/bold bright_green]",
        border_style="bright_green"
    ))
    console.print()

    cmd = ["ssh", "-p", port, f"{user}@{host}"]
    if private_key:
        cmd.extend(["-i", private_key])

    try:
        subprocess.run(cmd)
    except FileNotFoundError:
        console.print("[bold red]Error:[/] 'ssh' command not found. Please install OpenSSH.")
        console.print("On Windows: Settings → Apps → Optional Features → OpenSSH Client")
        sys.exit(1)
    except KeyboardInterrupt:
        console.print("\n[dim]Connection closed.[/dim]")


def main():
    try:
        chroma_banner()

        if not PROFILES:
            # No profiles defined → go straight to custom
            profile = get_custom_connection()
            connect_to(profile)
            return

        choice = show_profile_menu()

        if choice == "q":
            console.print("[dim]Bye.[/dim]")
            return
        elif choice == "c":
            profile = get_custom_connection()
        else:
            profile = PROFILES[choice]

        connect_to(profile)

    except KeyboardInterrupt:
        console.print("\n[dim]Cancelled.[/dim]")
        sys.exit(0)


if __name__ == "__main__":
    main()
