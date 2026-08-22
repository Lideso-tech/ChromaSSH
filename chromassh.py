#!/usr/bin/env python3
"""
ChromaSSH - A stylish terminal SSH client with animated chroma effects.
Connect to your servers in style.
"""

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.align import Align
from rich.text import Text
from rich.live import Live
import time
import subprocess
import os
import math
import sys

console = Console()

# ================== CONFIGURATION ==================
# Change these values or leave them empty to be prompted at runtime
HOST = ""                  # e.g. "192.168.1.100" or "myserver.example.com"
USER = "root"              # default username
PORT = "22"                # default SSH port
PRIVATE_KEY = r""           # e.g. r"C:\Users\YourName\.ssh\id_rsa" or "/home/user/.ssh/id_rsa"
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

    # Neon cyber color palette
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
                    
                    # Wave + diagonal + pulse for organic chroma movement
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


def get_config():
    """Get connection details – use config values or prompt the user"""
    host = HOST.strip() or console.input("[bold cyan]Host / IP:[/] ").strip()
    user = USER.strip() or console.input("[bold cyan]Username:[/] ").strip() or "root"
    port = PORT.strip() or console.input("[bold cyan]Port [22]:[/] ").strip() or "22"
    key  = PRIVATE_KEY.strip() or console.input("[bold cyan]Private key path (leave empty for password auth):[/] ").strip()

    if not host:
        console.print("[bold red]Error:[/] Host is required.")
        sys.exit(1)

    return host, user, port, key


def connect():
    chroma_banner()

    host, user, port, private_key = get_config()

    # Show connection summary
    key_display = private_key if private_key else "[dim]password authentication[/dim]"
    
    console.print(Panel.fit(
        f"[bold white]Target:[/]  [bright_cyan]{host}[/bright_cyan]\n"
        f"[bold white]User:[/]    [bright_green]{user}[/bright_green]\n"
        f"[bold white]Port:[/]    [bright_yellow]{port}[/bright_yellow]\n"
        f"[bold white]Key:[/]     [bright_magenta]{key_display}[/bright_magenta]",
        title="[bold bright_blue]◆ Connection Info ◆[/bold bright_blue]",
        border_style="bright_blue"
    ))
    console.print()

    # Connecting animation
    with Progress(
        SpinnerColumn(spinner_name="dots12"),
        TextColumn("[bold bright_cyan]Establishing secure connection..."),
        console=console,
        transient=True
    ) as progress:
        progress.add_task("connect", total=None)
        time.sleep(1.5)

    # Validate private key if provided
    if private_key and not os.path.exists(private_key):
        console.print(f"[bold red]✘ Private key not found:[/] {private_key}")
        sys.exit(1)

    console.print(Panel.fit(
        "[bold bright_green]✓ Ready — launching SSH session[/bold bright_green]",
        border_style="bright_green"
    ))
    console.print()

    # Build and run SSH command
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


if __name__ == "__main__":
    try:
        connect()
    except KeyboardInterrupt:
        console.print("\n[dim]Cancelled.[/dim]")
        sys.exit(0)
