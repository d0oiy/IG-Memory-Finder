from urllib.parse import quote
import webbrowser
from rich.console import Console
from rich.prompt import Confirm

console = Console()

def show_image_searches(username: str):
    q = quote(f'"{username}" Instagram')
    searches = [
        ("Google Images", f"https://www.google.com/search?tbm=isch&q={q}"),
        ("Bing Images", f"https://www.bing.com/images/search?q={q}"),
        ("Google exact username", f"https://www.google.com/search?q=%22{quote(username)}%22"),
    ]
    console.print("\n[bold]Public image search links[/bold]")
    console.print("These searches only show material indexed publicly by search engines.")
    for i, (name, url) in enumerate(searches, 1):
        console.print(f"[cyan]{i}.[/cyan] {name}: {url}")
    if Confirm.ask("Open these searches in your browser?", default=False):
        for _, url in searches:
            webbrowser.open_new_tab(url)
