from datetime import datetime, timezone
from pathlib import Path
import json
import requests
from rich.console import Console
from rich.table import Table

console = Console()
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; IGMemoryFinder/1.0; public-page-check)"}

def run_username_scan(username: str):
    """Checks only publicly reachable profile URLs; does not attempt login."""
    urls = {
        "Instagram profile": f"https://www.instagram.com/{username}/",
        "Google search": f"https://www.google.com/search?q=%22{username}%22",
        "Bing search": f"https://www.bing.com/search?q=%22{username}%22",
        "DuckDuckGo search": f"https://html.duckduckgo.com/html/?q=%22{username}%22",
    }
    table = Table(title=f"Public footprint: @{username}")
    table.add_column("Source")
    table.add_column("Result")
    table.add_column("URL")
    results = []
    for label, url in urls.items():
        if label == "Instagram profile":
            try:
                response = requests.get(url, headers=HEADERS, timeout=12, allow_redirects=True)
                status = f"HTTP {response.status_code} (page reachable; not proof of ownership)"
            except requests.RequestException as exc:
                status = f"Could not check: {type(exc).__name__}"
        else:
            status = "Search link ready (open manually)"
        table.add_row(label, status, url)
        results.append({"source": label, "url": url, "result": status})
    console.print(table)
    save = Path(__file__).resolve().parents[1] / "results"
    save.mkdir(exist_ok=True)
    payload = {"username": username, "checked_at_utc": datetime.now(timezone.utc).isoformat(), "results": results}
    (save / "username_footprint.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    console.print("[green]Saved results/username_footprint.json[/green]")
