"""Configuration values for the NPC agent."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentConfig:
    """Runtime configuration for NPCAgent."""

    name: str = "Guide"
    persona_name: str = "Guide"
    persona_description: str = "Friendly, concise, and practical."
    memory_limit: int = 5


DEFAULT_CONFIG = AgentConfig()
