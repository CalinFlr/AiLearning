"""
Nivel 2 — Ex 1: Tipuri de mesaje din query()

query() returneaza un stream de mesaje de mai multe tipuri.
Acest script le printeaza pe fiecare formatat, ca sa vezi exact ce primesti.

Ruleaza: python nivel2/src/ex1_mesaje.py
"""
import asyncio
from claude_code_sdk import query, ClaudeCodeOptions
from claude_code_sdk import (
    SystemMessage,
    AssistantMessage,
    UserMessage,
    ResultMessage,
)
from claude_code_sdk._errors import MessageParseError


async def main():
    print("=== Stream de mesaje de la query() ===\n")

    try:
        async for msg in query(
            prompt="Calculeaza 2 + 2 si spune rezultatul.",
            options=ClaudeCodeOptions(allowed_tools=[]),  # fara tools — raspuns direct
        ):
            if isinstance(msg, SystemMessage):
                print(f"[SYSTEM] sesiune: {msg.data.get('session_id', '?')[:8]}...")
                print(f"         model:   {msg.data.get('model', '?')}")
                print(f"         tools:   {len(msg.data.get('tools', []))} disponibile\n")

            elif isinstance(msg, AssistantMessage):
                for block in msg.content:
                    tip = type(block).__name__
                    if hasattr(block, 'text'):
                        print(f"[ASSISTANT/{tip}] {block.text}")
                    elif hasattr(block, 'name'):
                        print(f"[ASSISTANT/{tip}] tool: {block.name}, input: {block.input}")
                    elif hasattr(block, 'thinking'):
                        print(f"[ASSISTANT/Thinking] {block.thinking[:80]}...")
                    else:
                        print(f"[ASSISTANT/{tip}]")

            elif isinstance(msg, UserMessage):
                print(f"[USER] (tool result trimis inapoi agentului)")

            elif isinstance(msg, ResultMessage):
                print(f"\n[RESULT] cost: ${msg.cost_usd:.6f}" if msg.cost_usd else "\n[RESULT]")
                print(f"         durata: {msg.duration_ms}ms" if msg.duration_ms else "")
                print(f"         turns:  {msg.num_turns}")

    except Exception as e:
        if "Unknown message type" in str(e):
            pass
        else:
            raise

    print("\nDone.")


if __name__ == "__main__":
    asyncio.run(main())
