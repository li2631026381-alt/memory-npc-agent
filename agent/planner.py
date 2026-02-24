"""Simple planning support for user requests."""

from typing import List


def make_plan(user_text: str) -> List[str]:
    """Return a small, actionable multi-step plan based on user input."""
    cleaned = user_text.strip() or "the task"
    return [
        f"Understand the request: '{cleaned}'.",
        "Use available memory/context to ground the answer.",
        "Return a concise and useful response.",
    ]
