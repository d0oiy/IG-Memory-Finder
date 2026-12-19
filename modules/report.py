from pathlib import Path
from datetime import datetime, timezone
import json
from rich.console import Console

console = Console()

def generate_report(username: str, results_dir: Path):
    results_dir.mkdir(exist_ok=True, parents=True)
    report = {
        "title": "IG Memory Finder - Recovery Research Report",
        "username": username,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Publicly indexed pages and user-provided local files only.",
        "limitations": [
            "This report does not establish account ownership.",
            "It cannot access private posts, DMs, stories, or account backups.",
            "Instagram page reachability does not mean login or data access is possible."
        ],
        "artifacts": {}
    }
    for name in ["username_footprint.json", "local_archive_scan.json", "exif_metadata.json"]:
        path = results_dir / name
        if path.exists():
            try:
                report["artifacts"][name] = json.loads(path.read_text(encoding="utf-8"))
            except Exception as exc:
                report["artifacts"][name] = {"error": str(exc)}
    json_path = results_dir / "recovery_report.json"
    txt_path = results_dir / "recovery_report.txt"
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    lines = [
        "IG MEMORY FINDER - RECOVERY RESEARCH REPORT",
        f"Target: @{username}",
        f"Generated: {report['generated_at_utc']}",
        "",
        "Scope: Publicly indexed pages and user-provided local files only.",
        "This report does not prove ownership and cannot access private Instagram data.",
        "",
        "Included artifacts:"
    ]
    lines += [f"- {name}" for name in report["artifacts"]] or ["- No scan artifacts yet. Run the relevant menu options first."]
    txt_path.write_text("\n".join(lines), encoding="utf-8")
    console.print(f"[green]Reports generated:[/green]\n{json_path}\n{txt_path}")
