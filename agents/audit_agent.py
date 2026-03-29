"""Simple logger for onboarding workflow steps."""

import json
import os
from datetime import datetime


class AuditAgent:
    """Writes workflow logs to logs/logs.json."""

    def __init__(self, log_file=None):
        base_path = os.path.join(os.path.dirname(__file__), "..", "logs", "logs.json")
        self.log_file = log_file or os.path.abspath(base_path)

    def _read_logs(self):
        """Load existing logs or return an empty list."""
        os.makedirs(os.path.dirname(self.log_file), exist_ok=True)

        if not os.path.exists(self.log_file):
            with open(self.log_file, "w", encoding="utf-8") as file:
                json.dump([], file)
            return []

        try:
            with open(self.log_file, "r", encoding="utf-8") as file:
                content = file.read().strip()
                if not content:
                    return []
                return json.loads(content)
        except (json.JSONDecodeError, OSError):
            return []

    def _write_logs(self, logs):
        """Write the full log list back to disk."""
        try:
            with open(self.log_file, "w", encoding="utf-8") as file:
                json.dump(logs, file, indent=2)
        except OSError:
            pass

    def log(self, step, action, status):
        """Append one log entry with the required fields."""
        entry = {
            "step": step,
            "action": action,
            "status": status,
            "timestamp": datetime.utcnow().isoformat(),
        }

        logs = self._read_logs()
        logs.append(entry)
        self._write_logs(logs)
