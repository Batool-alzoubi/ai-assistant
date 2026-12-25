
import json
from datetime import date
from typing import List, Optional, Literal

from pydantic import BaseModel
from src.llm_client import chat


class Entities(BaseModel):
    service: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None
    phone: Optional[str] = None
    order_id: Optional[str] = None


class ClassificationResult(BaseModel):
    intents: List[Literal[
        "service_inquiry",
        "price_inquiry",
        "book_appointment",
        "cancel_appointment",
        "complaint",
        "general_question",
        "human_handoff",
        "order_status",
        "reschedule_appointment",
        "unclear"
    ]]
    entities: Entities
    language: str
    sentiment: Literal["positive", "neutral", "negative"]
    needs_clarification: bool


def classify_message(message, version="v1"):

    if version not in ["v1", "v2"]:
        raise ValueError("Version must be v1 or v2")

    prompt_file = f"prompts/classifier_{version}.md"

    with open(prompt_file, "r", encoding="utf-8") as file:
        prompt = file.read()

    prompt += f"\nToday's date: {date.today().isoformat()}"

    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": message}
    ]

    for attempt in range(2):

        response = chat(messages, temperature=0)

        if response is None:
            continue

        try:
            cleaned_response = response.strip()

            if cleaned_response.startswith("```"):
                cleaned_response = cleaned_response.replace(
                    "```json", ""
                ).replace("```", "").strip()

            data = json.loads(cleaned_response)
            result = ClassificationResult(**data)

            return result.model_dump()

        except Exception:
            messages.append({
                "role": "user",
                "content": "Return corrected valid JSON only."
            })

    return {
        "intents": ["unclear"],
        "entities": {
            "service": None,
            "date": None,
            "time": None,
            "phone": None,
            "order_id": None
        },
        "language": "unknown",
        "sentiment": "neutral",
        "needs_clarification": True
    }
