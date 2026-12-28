import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing.")

client = genai.Client(api_key=api_key)


def ask_gemini(prompt):

    max_retries = 3

    for attempt in range(max_retries):

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return response.text

        except Exception as e:

            error_message = str(e)

            if (
                "503" in error_message
                or "UNAVAILABLE" in error_message
            ) and attempt < max_retries - 1:

                wait_time = 2 ** (attempt + 1)

                print(
                    f"Gemini busy. Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:
                raise e