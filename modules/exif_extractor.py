from pathlib import Path
from datetime import datetime, timezone
import json
from PIL import Image, ExifTags
from rich.console import Console
from rich.table import Table
from config import IMAGE_EXTENSIONS

console = Console()
TAG_NAMES = {v: k for k, v in ExifTags.TAGS.items()}

def _gps_to_decimal(value):
    try:
        d, m, s = [float(x) for x in value]
        return d + m / 60 + s / 3600
    except Exception:
        return None

def read_exif(path: Path):
    record = {"path": str(path.resolve()), "filename": path.name, "metadata": {}}
    try:
        with Image.open(path) as img:
            exif = img.getexif()
            for tag_id, value in exif.items():
                name = ExifTags.TAGS.get(tag_id, str(tag_id))
                if name == "GPSInfo":
                    continue
                if isinstance(value, bytes):
                    value = value.decode("utf-8", errors="replace")
                record["metadata"][name] = str(value)[:500]
            gps = exif.get_ifd(ExifTags.IFD.GPSInfo) if hasattr(ExifTags, "IFD") else {}
            if gps:
                gps_named = {ExifTags.GPSTAGS.get(k, str(k)): v for k, v in gps.items()}
                lat = _gps_to_decimal(gps_named.get("GPSLatitude", []))
                lon = _gps_to_decimal(gps_named.get("GPSLongitude", []))
                if lat is not None and lon is not None:
                    if gps_named.get("GPSLatitudeRef") == "S": lat = -lat
                    if gps_named.get("GPSLongitudeRef") == "W": lon = -lon
                    record["metadata"]["GPSLatitude"] = lat
                    record["metadata"]["GPSLongitude"] = lon
    except Exception as exc:
        record["error"] = f"{type(exc).__name__}: {exc}"
    return record

def extract_metadata(folder: Path, results_dir: Path):
    if not folder.exists() or not folder.is_dir():
        console.print(f"[red]Folder not found: {folder}[/red]")
        return
    records = [read_exif(p) for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS]
    results_dir.mkdir(exist_ok=True, parents=True)
    output = results_dir / "exif_metadata.json"
    output.write_text(json.dumps({
        "extracted_at_utc": datetime.now(timezone.utc).isoformat(),
        "count": len(records), "images": records
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    table = Table(title="EXIF extraction")
    table.add_column("File"); table.add_column("Date taken"); table.add_column("GPS")
    for rec in records[:30]:
        meta = rec.get("metadata", {})
        date = meta.get("DateTimeOriginal") or meta.get("DateTimeDigitized") or "-"
        gps = "Yes" if "GPSLatitude" in meta and "GPSLongitude" in meta else "No"
        table.add_row(rec["filename"], str(date), gps)
    console.print(table)
    console.print(f"[green]Processed {len(records)} images. Saved: {output}[/green]")
