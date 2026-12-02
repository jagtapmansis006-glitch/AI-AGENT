import os, time
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
def ask(prompt, system=None, retries=4):
    for attempt in range(retries):
        try:
            r = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(system_instruction=system),
            )
            return r.text
        except Exception as e:
            msg = str(e)
            retryable = "429" in msg or "503" in msg or "500" in msg
            if retryable and attempt < retries - 1:
                time.sleep(2 ** (attempt + 1))  # waits 2s, 4s, 8s
                continue
            raise
