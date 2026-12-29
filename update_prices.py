import json
from datetime import datetime, timezone
from pathlib import Path

target = Path("prices.json")
if target.exists():
    data = json.loads(target.read_text(encoding="utf-8"))
    data["updatedAt"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
