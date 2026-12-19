from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TARGET_USERNAME = "baiq_ermadania"
ARCHIVE_DIR = BASE_DIR / "archive"
RESULTS_DIR = BASE_DIR / "results"

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".heic"}
VIDEO_EXTENSIONS = {".mp4", ".mov", ".m4v", ".avi", ".mkv"}
