
from src.agent import send_message, start_conversation


def main():
    print("Tech Solutions AI Customer Service Agent")

    conversation_id = input(
        "Enter conversation ID to continue, or press Enter for a new conversation: "
    ).strip()

    if not conversation_id:
        conversation_id = None

    current_id = start_conversation(conversation_id)

    print("\nYour conversation ID:", current_id)
    print("Type /exit to quit.")

    while True:
        user_message = input("\nYou: ").strip()

        if user_message.lower() == "/exit":
            print("Goodbye!")
            break

        if not user_message:
            continue

        response = send_message(user_message)

        print("\nAssistant:", response)


if __name__ == "__main__":
    main()
