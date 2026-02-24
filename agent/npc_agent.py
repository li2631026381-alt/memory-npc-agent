"""Core NPC agent implementation."""

from agent.config import AgentConfig, DEFAULT_CONFIG
from agent.memory_store import MemoryStore
from agent.persona import Persona, format_persona
from agent.planner import make_plan
from agent.tools import Toolbelt


class NPCAgent:
    """Minimal NPC agent with in-memory context and simple planning."""

    def __init__(self, config: AgentConfig = DEFAULT_CONFIG) -> None:
        self.config = config
        self.persona = Persona(config.persona_name, config.persona_description)
        self.memory = MemoryStore(max_entries=max(10, config.memory_limit * 4))
        self.tools = Toolbelt()

    def respond(self, user_text: str) -> str:
        """Generate a response with persona, memory preview, and a tiny plan."""
        cleaned = user_text.strip()
        if not cleaned:
            cleaned = "(empty input)"

        self.memory.add(cleaned)
        history = self.memory.recent(limit=self.config.memory_limit)
        plan_steps = make_plan(cleaned)

        return (
            f"[{self.tools.now_utc_iso()}] {self.config.name}\n"
            f"Persona: {format_persona(self.persona)}\n"
            f"Recent memory ({len(history)}):\n{self.tools.bullet_list(history)}\n"
            f"Plan:\n{self.tools.bullet_list(plan_steps)}"
        )
