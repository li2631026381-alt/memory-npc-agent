"""Entrypoint for running the NPC agent from the command line."""

from agent.npc_agent import NPCAgent


def main() -> None:
    agent = NPCAgent()
    print("NPC Agent started. Type 'exit' or 'quit' to stop.")

    while True:
        user_text = input("You: ").strip()
        if user_text.lower() in {"exit", "quit"}:
            print("NPC: Goodbye!")
            break
        print(agent.respond(user_text))


if __name__ == "__main__":
    main()
