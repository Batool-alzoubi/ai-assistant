
import json
import os
import uuid
from datetime import date

MAX_MESSAGES = 20


def load_system_prompt():

    with open("data/company_info.json", "r", encoding="utf-8") as file:
        company_info = json.load(file)

    with open("prompts/system_v1.md", "r", encoding="utf-8") as file:
        prompt = file.read()

    prompt = prompt.replace(
        "{company_info}",
        json.dumps(company_info, ensure_ascii=False, indent=4)
    )

    prompt = prompt.replace(
        "{current_date}",
        date.today().isoformat()
    )

    return prompt


class ConversationMemory:

    def __init__(self, conversation_id=None):
        self.conversation_id = conversation_id or str(uuid.uuid4())
        self.messages = []

    def add_message(self, role, content):

        self.messages.append({
            "role": role,
            "content": content
        })

        if len(self.messages) > MAX_MESSAGES:
            self.messages = self.messages[-MAX_MESSAGES:]

        self.save()

    def get_messages(self):
        return self.messages

    def reset(self):
        self.messages = []
        self.conversation_id = str(uuid.uuid4())
        self.save()

    def save(self):

        os.makedirs("conversations", exist_ok=True)

        path = f"conversations/{self.conversation_id}.json"

        with open(path, "w", encoding="utf-8") as file:
            json.dump(
                self.messages,
                file,
                ensure_ascii=False,
                indent=4
            )

    def load(self, conversation_id):

        path = f"conversations/{conversation_id}.json"

        if not os.path.exists(path):
            return False

        with open(path, "r", encoding="utf-8") as file:
            self.messages = json.load(file)

        self.conversation_id = conversation_id

        return True
