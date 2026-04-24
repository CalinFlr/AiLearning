"""
Nivel 1 — Primul agent SDK rulabil.

Ruleaza: python nivel1/src/primul_agent.py
"""
import asyncio
from claude_code_sdk import query, ClaudeCodeOptions


async def main():
    print("Agent pornit...\n")

    try:
        async for message in query(
            prompt="Citeste fisierul C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py si spune-mi ce functii are, intr-o lista scurta.",
            options=ClaudeCodeOptions(
                allowed_tools=["Read"],
            )
        ):
            print(message)
    except Exception as e:
        if "Unknown message type" in str(e):
            pass  # rate_limit_event sau alte tipuri noi — ignoram
        else:
            raise

    print("\nAgent terminat.")


if __name__ == "__main__":
    asyncio.run(main())
