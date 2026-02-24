"""Minimal tool interface for the NPC agent."""

from datetime import datetime, timezone
from typing import Iterable


class Toolbelt:
    """Collection of small utility tools."""

    @staticmethod
    def now_utc_iso() -> str:
        return datetime.now(tz=timezone.utc).isoformat()

    @staticmethod
    def bullet_list(items: Iterable[str]) -> str:
        return "\n".join(f"- {item}" for item in items)
