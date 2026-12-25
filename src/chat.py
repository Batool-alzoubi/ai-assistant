
from src.llm_client import chat
from src.memory import ConversationMemory, load_system_prompt

import arabic_reshaper
from bidi.algorithm import get_display
class ChatAssistant:

    def __init__(self):
        self.memory = ConversationMemory()
        self.system_prompt = load_system_prompt()
        self.debug_mode = False
        self.total_messages = 0

    def send_message(self, user_message):

        if user_message == "/reset":
            self.memory.save()
            self.memory.reset()
            print("Conversation has been reset.")
            return

        if user_message == "/debug":
            self.debug_mode = not self.debug_mode
            print(f"Debug mode: {self.debug_mode}")
            return

        if user_message == "/stats":
            print(f"Total messages: {self.total_messages}")
            print(f"Stored messages: {len(self.memory.get_messages())}")
            return

        if user_message == "/exit":
            self.memory.save()
            print("Goodbye!")
            return "EXIT"

        self.memory.add_message("user", user_message)

        messages = [
            {
                "role": "system",
                "content": self.system_prompt
            }
        ]

        messages.extend(self.memory.get_messages())

        response = chat(messages)

        if response is not None:
            self.memory.add_message("assistant", response)
            self.memory.save()
            self.total_messages += 1

            if self.debug_mode:
                print("DEBUG: Message sent successfully.")

            return response

        return "عذرًا، حدث خطأ أثناء معالجة طلبك. يرجى المحاولة لاحقًا."


def main():

    assistant = ChatAssistant()

    print("Tech Solutions Customer Service Assistant")
    print("Type /reset, /debug, /stats or /exit")

    while True:

        user_message = input("\nYou: ")

        response = assistant.send_message(user_message)

        if response == "EXIT":
            break

        if response is not None:
            print("Assistant:", response)


if __name__ == "__main__":
    main()
