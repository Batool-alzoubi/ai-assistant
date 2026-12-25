
import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "gemini-3.5-flash-lite")

client = None


def chat(messages, temperature=None):
    global client

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("Error: Gemini API Key not found in .env")
        return None

    if client is None:
        client = genai.Client(api_key=api_key)

    prompt = "\n".join(
        f"{message['role']}: {message['content']}"
        for message in messages
    )

    for attempt in range(3):
        try:
            start_time = time.time()

            config = None
            if temperature is not None:
                config = types.GenerateContentConfig(
                    temperature=temperature
                )

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=config
            )

            duration = time.time() - start_time

            print(f"Model: {MODEL_NAME}")
            print(f"Response time: {duration:.2f} seconds")

            if response.usage_metadata:
                print(
                    f"Input tokens: "
                    f"{response.usage_metadata.prompt_token_count}"
                )
                print(
                    f"Output tokens: "
                    f"{response.usage_metadata.candidates_token_count}"
                )

            return response.text

        except Exception as error:
            if attempt == 2:
                print("Gemini connection error:")
                print(error)
                return None

            time.sleep(2 ** attempt)
