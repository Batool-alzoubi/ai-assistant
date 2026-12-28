
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from src.memory import load_system_prompt, ConversationMemory
from tools.tool_registry import TOOLS


load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "gemini-3.5-flash-lite")
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=API_KEY)

memory = None
chat = None


def start_conversation(conversation_id=None):
    global memory, chat

    memory = ConversationMemory(conversation_id=conversation_id)

    if conversation_id:
        memory.load(conversation_id)

    history = [
        types.Content(
            role="user" if message["role"] == "user" else "model",
            parts=[types.Part(text=message["content"])]
        )
        for message in memory.get_messages()
    ]

    chat = client.chats.create(
        model=MODEL_NAME,
        history=history,
        config=types.GenerateContentConfig(
            system_instruction=load_system_prompt(),
            tools=CUSTOMER_TOOLS,
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                maximum_remote_calls=10
            )
        )
    )

    return memory.conversation_id


def book_appointment(customer_id: str, service_id: str, date: str, time: str):
    answer = input(
        f"\nConfirm booking on {date} at {time}? (yes/no): "
    )

    if answer.strip().lower() not in ["yes", "y", "نعم"]:
        return {"success": False, "message": "Booking cancelled by customer."}

    return TOOLS["book_appointment"](
        customer_id=customer_id,
        service_id=service_id,
        date=date,
        time=time
    )


def reschedule_appointment(
    appointment_id: str,
    new_date: str,
    new_time: str
):
    answer = input(
        f"\nConfirm rescheduling to {new_date} at {new_time}? (yes/no): "
    )

    if answer.strip().lower() not in ["yes", "y", "نعم"]:
        return {"success": False, "message": "Rescheduling cancelled by customer."}

    return TOOLS["reschedule_appointment"](
        appointment_id=appointment_id,
        new_date=new_date,
        new_time=new_time
    )


def cancel_appointment(appointment_id: str):
    answer = input(
        f"\nAre you sure you want to cancel appointment {appointment_id}? (yes/no): "
    )

    if answer.strip().lower() not in ["yes", "y", "نعم"]:
        return {"success": False, "message": "Cancellation not confirmed."}

    return TOOLS["cancel_appointment"](
        appointment_id=appointment_id,
        confirmed=True
    )


CUSTOMER_TOOLS = [
    function
    for name, function in TOOLS.items()
    if name not in [
        "book_appointment",
        "reschedule_appointment",
        "cancel_appointment"
    ]
]

CUSTOMER_TOOLS.extend([
    book_appointment,
    reschedule_appointment,
    cancel_appointment
])


def send_message(user_message):
    try:
        if memory is None or chat is None:
            start_conversation()

        memory.add_message("user", user_message)

        response = chat.send_message(user_message)

        answer = response.text or ""

        memory.add_message("assistant", answer)

        return answer

    except Exception as error:
        print("Agent error:", error)
        return "Sorry, something went wrong. Please try again."
