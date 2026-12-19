from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

from config import TARGET_USERNAME, ARCHIVE_DIR, RESULTS_DIR
from modules.username_scanner import run_username_scan
from modules.image_finder import show_image_searches
from modules.archive_scanner import scan_archive
from modules.exif_extractor import extract_metadata
from modules.report import generate_report

console = Console()

def banner():
    console.print(Panel.fit(
        "[bold cyan]IG MEMORY FINDER[/bold cyan]\n"
        "[white]Digital Footprint & Local Archive Recovery[/white]\n"
        "[dim]Version 1.0 | Public sources + files you own[/dim]",
        border_style="cyan"
    ))

def menu():
    table = Table(show_header=False, box=None)
    table.add_row("[cyan]1[/cyan]", "Username footprint scanner (public pages)")
    table.add_row("[cyan]2[/cyan]", "Public image search links")
    table.add_row("[cyan]3[/cyan]", "Scan local photo/video archive")
    table.add_row("[cyan]4[/cyan]", "Extract EXIF metadata from local images")
    table.add_row("[cyan]5[/cyan]", "Generate JSON/TXT recovery report")
    table.add_row("[cyan]0[/cyan]", "Exit")
    console.print(table)

def main():
    username = TARGET_USERNAME.lstrip("@").strip()
    ARCHIVE_DIR.mkdir(exist_ok=True, parents=True)
    RESULTS_DIR.mkdir(exist_ok=True, parents=True)
    banner()
    console.print(f"Target username: [bold green]@{username}[/bold green]")
    console.print("[dim]This tool does not log in, bypass authentication, or access private Instagram data.[/dim]\n")

    while True:
        menu()
        choice = Prompt.ask("\nSelect option", choices=["0", "1", "2", "3", "4", "5"])
        if choice == "1":
            run_username_scan(username)
        elif choice == "2":
            show_image_searches(username)
        elif choice == "3":
            folder = Prompt.ask("Folder to scan", default=str(ARCHIVE_DIR))
            scan_archive(Path(folder), RESULTS_DIR)
        elif choice == "4":
            folder = Prompt.ask("Folder containing images", default=str(ARCHIVE_DIR))
            extract_metadata(Path(folder), RESULTS_DIR)
        elif choice == "5":
            generate_report(username, RESULTS_DIR)
        elif choice == "0":
            console.print("[green]Good luck recovering those memories. Goodbye![/green]")
            break
        Prompt.ask("\nPress Enter to return to menu", default="")

if __name__ == "__main__":
    main()
