from pathlib import Path
import re
from config.config import UPLOAD_K


def save_uploaded_file(uploaded_file) -> str:
    """Save a Streamlit UploadedFile and return its local path."""
    Path(UPLOAD_K).mkdir(parents=True, exist_ok=True)
    safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", uploaded_file.name)
    destination = Path(UPLOAD_K) / safe_name
    destination.write_bytes(uploaded_file.getbuffer())
    return str(destination)


def format_sources(sources):
    if not sources:
        return "No source pages were returned."
    lines = []
    for item in sources:
        page = f"Page {item['page']}" if item["page"] else "Page unknown"
        lines.append(f"- **{item['file']} — {page}**\n  - {item['preview']}")
    return "\n".join(lines)