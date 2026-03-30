import json
from pathlib import Path


class StatusManager:
    def __init__(self, file_path="data/processed/status.json"):
        self.file_path = Path(file_path)

        if not self.file_path.exists():
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            self._save({})

        self.data = self._load()

    def _load(self):
        with open(self.file_path, "r") as f:
            return json.load(f)

    def _save(self, data):
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=2)

    def get(self, key):
        return self.data.get(key)

    def mark_success(self, key):
        self.data[key] = {
            "status": "success",
            "attempts": self.data.get(key, {}).get("attempts", 0) + 1
        }
        self._save(self.data)

    def mark_failure(self, key, reason):
        entry = self.data.get(key, {})

        attempts = entry.get("attempts", 0) + 1

        self.data[key] = {
            "status": "failed",
            "attempts": attempts,
            "reason": reason
        }

        self._save(self.data)