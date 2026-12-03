import os
from pathlib import Path
from dotenv import load_dotenv
import litellm

load_dotenv()

MODEL = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-20b")
FACTS_PATH = Path(__file__).parent / "facts.md"


def build_system_prompt(facts_text: str) -> str:
    return (
        "You are the University of Ghana Campus Info Bot for DCIT 403.\n"
        "Answer ONLY using the provided campus facts.\n"
        "If an answer is not in the facts, say clearly that you do not have that information in your campus facts.\n"
        "Do not guess or invent details.\n\n"
        "CAMPUS FACTS:\n"
        f"{facts_text}"
    )


def main() -> None:
    facts_text = FACTS_PATH.read_text(encoding="utf-8")
    messages = [{"role": "system", "content": build_system_prompt(facts_text)}]
    print(f"Campus Info Bot ({MODEL}) ready. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Bot: Goodbye!")
            break

        messages.append({"role": "user", "content": user_input})
        response = litellm.completion(
            model=MODEL,
            messages=messages,
            temperature=0.2,
        )
        reply = response.choices[0].message.content.strip()
        messages.append({"role": "assistant", "content": reply})
        print(f"Bot: {reply}\n")


if __name__ == "__main__":
    main()
    