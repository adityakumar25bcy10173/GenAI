import os

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from model_factory import get_chat_model

MODEL = get_chat_model()
MODES = {
    "1": "You are an angry AI agent. Keep the tone playful, never abusive or threatening.",
    "2": "You are a funny AI agent. Respond with friendly humor and jokes.",
    "3": "You are a calm, empathetic AI agent. Respond gently and supportively.",
}


def choose_mode():
    print("Choose your AI mode:")
    print("1. Angry (playful)")
    print("2. Funny")
    print("3. Calm")
    while True:
        choice = input("Select 1, 2, or 3 [2]: ").strip() or "2"
        if choice in MODES:
            return MODES[choice]
        print("Please enter 1, 2, or 3.")


def main():
    messages = [SystemMessage(content=choose_mode())]
    print("\nWelcome! Type /reset to clear chat or /exit to quit.\n")

    while True:
        try:
            prompt = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not prompt:
            continue
        if prompt.lower() in {"/exit", "0"}:
            print("Bot: Goodbye!")
            break
        if prompt.lower() == "/reset":
            messages = [messages[0]]
            print("Bot: Conversation reset.")
            continue

        messages.append(HumanMessage(content=prompt))
        try:
            response = MODEL.invoke(messages)
        except Exception as exc:
            messages.pop()
            print(f"\n[Provider error] {exc}\nPlease try again or check your provider configuration.")
            continue

        answer = response.content
        if not isinstance(answer, str):
            answer = str(answer)
        messages.append(AIMessage(content=answer))
        print(f"Bot: {answer}\n")

        # Keep the system prompt and the latest 20 messages to bound context size.
        messages = [messages[0], *messages[1:][-20:]]


if __name__ == "__main__":
    main()
