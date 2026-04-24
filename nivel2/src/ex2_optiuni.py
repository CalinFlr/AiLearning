"""
Nivel 2 — Ex 2: Optiuni ClaudeCodeOptions

Cele mai importante optiuni pentru automatizare personala:
- allowed_tools: ce tools poate folosi agentul
- system_prompt: personalitatea / rolul agentului
- cwd: directorul de lucru (de unde citeste/scrie fisiere relativ)

Ruleaza: python nivel2/src/ex2_optiuni.py
"""
import asyncio
from claude_code_sdk import query, ClaudeCodeOptions


async def colecteaza_text(gen) -> str:
    """Helper: colecteaza tot textul din stream."""
    from claude_code_sdk import AssistantMessage
    rezultat = []
    try:
        async for msg in gen:
            if isinstance(msg, AssistantMessage):
                for block in msg.content:
                    if hasattr(block, 'text'):
                        rezultat.append(block.text)
    except Exception as e:
        if "Unknown message type" not in str(e):
            raise
    return " ".join(rezultat).strip()


async def demo_allowed_tools():
    """
    allowed_tools controleaza ce poate face agentul.
    [] = doar gandeste, nu poate accesa fisiere sau rula comenzi.
    ["Read"] = poate citi fisiere.
    ["Read", "Bash"] = poate citi si rula comenzi shell.
    """
    print("=== 1. allowed_tools ===")

    # Fara tools — agentul nu poate citi fisierul, inventeaza
    r1 = await colecteaza_text(query(
        prompt="Ce functii are calculator.py? (fisier la C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py)",
        options=ClaudeCodeOptions(allowed_tools=[]),
    ))
    print(f"Fara tools (inventeaza): {r1[:120]}...")

    # Cu Read — agentul citeste fisierul real
    r2 = await colecteaza_text(query(
        prompt="Ce functii are fisierul C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py? Lista scurta.",
        options=ClaudeCodeOptions(allowed_tools=["Read"]),
    ))
    print(f"Cu Read (real):         {r2[:120]}...")
    print()


async def demo_system_prompt():
    """
    system_prompt defineste rolul agentului.
    Fara el: agent generic.
    Cu el: comportament specific, raspunsuri mai precise.
    """
    print("=== 2. system_prompt ===")

    r1 = await colecteaza_text(query(
        prompt="Ce parere ai despre acest cod: `return a + b`?",
        options=ClaudeCodeOptions(allowed_tools=[]),
    ))
    print(f"Fara system_prompt: {r1[:120]}...")

    r2 = await colecteaza_text(query(
        prompt="Ce parere ai despre acest cod: `return a + b`?",
        options=ClaudeCodeOptions(
            allowed_tools=[],
            system_prompt="Esti un code reviewer sarcastic si scurt. Maxim 1 propozitie."
        ),
    ))
    print(f"Cu system_prompt:   {r2[:120]}...")
    print()


async def demo_cwd():
    """
    cwd (current working directory) = de unde porneste agentul.
    Relevant cand agentul scrie fisiere cu path relativ.
    """
    print("=== 3. cwd ===")
    print(f"Default cwd: C:/Workspace/AI_Learning_SDK")
    print(f"Poti seta: cwd='C:/Workspace/AI_Learning' ca agentul sa lucreze acolo")
    print(f"Util cand agentul scrie fisiere cu path relativ (ex: 'output/raport.md')")
    print()


async def main():
    await demo_allowed_tools()
    await demo_system_prompt()
    await demo_cwd()
    print("=== Rezumat optiuni utile pentru automatizare ===")
    print("allowed_tools=['Read','Write','Bash','Glob','Grep']  # set complet")
    print("allowed_tools=['Read','Write']                        # citit + scris fisiere")
    print("allowed_tools=['Read']                               # read-only (safe)")
    print("system_prompt='Esti expert Python, raspunzi concis'  # rol specific")
    print("cwd='C:/proiect/'                                    # director de lucru")


if __name__ == "__main__":
    asyncio.run(main())
