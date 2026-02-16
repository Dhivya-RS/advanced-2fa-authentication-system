from rich.console import Console
from rich.panel import Panel

console = Console()

def show_title():
    console.print(
        Panel.fit(
            "[bold cyan]ADVANCED 2FA AUTHENTICATION SYSTEM[/bold cyan]"
        )
    )

def show_menu():
    console.print("\n[1] Register")
    console.print("[2] Login")
    console.print("[3] Exit\n")
