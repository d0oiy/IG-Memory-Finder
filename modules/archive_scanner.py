from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
from rich.console import Console
from rich.table import Table
from config import IMAGE_EXTENSIONS, VIDEO_EXTENSIONS

console = Console()

def sha256_file(path: Path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def scan_archive(folder: Path, results_dir: Path):
    if not folder.exists() or not folder.is_dir():
        console.print(f"[red]Folder not found: {folder}[/red]")
        return
    items = []
    for path in folder.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in IMAGE_EXTENSIONS | VIDEO_EXTENSIONS:
            continue
        try:
            stat = path.stat()
            items.append({
                "path": str(path.resolve()),
                "filename": path.name,
                "type": "image" if path.suffix.lower() in IMAGE_EXTENSIONS else "video",
                "extension": path.suffix.lower(),
                "size_bytes": stat.st_size,
                "modified_local": datetime.fromtimestamp(stat.st_mtime).astimezone().isoformat(),
                "sha256": sha256_file(path),
            })
        except (OSError, PermissionError) as exc:
            console.print(f"[yellow]Skipped {path}: {exc}[/yellow]")
    results_dir.mkdir(exist_ok=True, parents=True)
    output = results_dir / "local_archive_scan.json"
    output.write_text(json.dumps({
        "scanned_folder": str(folder.resolve()),
        "scanned_at_utc": datetime.now(timezone.utc).isoformat(),
        "count": len(items), "files": items
    }, indent=2), encoding="utf-8")
    table = Table(title="Local archive scan")
    table.add_column("Type"); table.add_column("File"); table.add_column("Size", justify="right")
    for item in items[:30]:
        table.add_row(item["type"], item["filename"], f'{item["size_bytes"]:,} B')
    console.print(table)
    console.print(f"[green]Found {len(items)} media files. Saved: {output}[/green]")
    if len(items) > 30:
        console.print("[dim]Only first 30 files displayed; all files are in JSON.[/dim]")
