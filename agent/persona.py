"""Persona definitions and prompt helpers."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Persona:
    """Represents the NPC character identity and behavior tone."""

    name: str
    description: str


DEFAULT_PERSONA = Persona(
    name="Guide",
    description="Friendly, concise, and practical.",
)


def format_persona(persona: Persona) -> str:
    """Return a compact persona summary for responses."""
    return f"{persona.name}: {persona.description}"
