from agent import agent
from config import settings


# ANSI color codes
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
DIM = "\033[2m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"

THREAD_CONFIG = {
    import uuid

THREAD_CONFIG = {
    "configurable": {"thread_id": f"research-session-{uuid.uuid4().hex[:8]}"},
    "recursion_limit": settings.max_iterations * 2,
}
    "recursion_limit": settings.max_iterations * 2,
}


def main():
    print(f"{BOLD}{RED}\U0001f50d Типу Агентік Який Рішає ВаПросІкі{RESET} {DIM}{RESET}")
    print(f"   {CYAN}Чувачок... Комітет шурупящих в пошуках та аналізи різних тємок - на готові !{RESET}")
    print(f"{DIM}{'-' * 50}{RESET}")

    while True:
        try:
            user_input = input(f"\n{BOLD}{GREEN}Писати сюди, чувачок: {RESET}").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{CYAN}Досвідосікі!{RESET}")
            break

        if not user_input:
            continue

        if user_input.lower() in ("exit", "quit"):
            print(f"{CYAN}Досвідосікі!{RESET}")
            break

        print(f"\n{BOLD}{YELLOW}Рєшало : {RESET}", end="", flush=True)

        try:
            for chunk in agent.stream(
                {"messages": [("user", user_input)]},
                config=THREAD_CONFIG,
            ):
                # Print agent's final text responses
                if "agent" in chunk and "messages" in chunk["agent"]:
                    for msg in chunk["agent"]["messages"]:
                        if hasattr(msg, "content") and msg.content:
                            print(f"{YELLOW}{msg.content}{RESET}")

                # Show tool calls for transparency
                if "tools" in chunk and "messages" in chunk["tools"]:
                    for msg in chunk["tools"]["messages"]:
                        tool_name = getattr(msg, "name", "tool")
                        print(f"\n  {DIM}\U0001f4ce [{tool_name}] done{RESET}", end="", flush=True)

        except Exception as e:
            print(f"\n{RED}\u274c Error: {e}{RESET}")


if __name__ == "__main__":
    main()
