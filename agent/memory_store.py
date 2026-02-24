"""In-memory conversation memory for the NPC agent."""

from typing import List


class MemoryStore:
    """Very small in-memory log of interaction strings."""

    def __init__(self, max_entries: int = 100) -> None:
        self._entries: List[str] = []
        self._max_entries = max_entries

    def add(self, text: str) -> None:
        """Store one new memory entry, trimming oldest entries when full."""
        self._entries.append(text)
        if len(self._entries) > self._max_entries:
            self._entries.pop(0)

    def recent(self, limit: int = 5) -> List[str]:
        """Return up to the latest ``limit`` entries."""
        return self._entries[-limit:]

    def __len__(self) -> int:
        return len(self._entries)
