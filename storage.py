import json
from pathlib import Path
from datetime import datetime

DB_PATH = Path("moods.json")

def load_entries():
    if not DB_PATH.exists():
        return []
    return json.loads(DB_PATH.read_text(encoding="utf-8"))

def add_entry(text: str, label: str, scores: dict):
    entries = load_entries()
    entries.append({
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "text": text,
        "label": label,
        "scores": scores
    })
    DB_PATH.write_text(json.dumps(entries, indent=2, ensure_ascii=False), encoding="utf-8")

def stats():
    entries = load_entries()
    total = len(entries)
    counts = {}
    for e in entries:
        counts[e["label"]] = counts.get(e["label"], 0) + 1
    return total, counts, (entries[-5:] if total else [])
