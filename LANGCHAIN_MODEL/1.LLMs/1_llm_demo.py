

import os

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not api_key:
  raise RuntimeError("Set GOOGLE_API_KEY or GEMINI_API_KEY in your .env file.")

llm = GoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
    google_api_key=api_key,
)

result = llm.invoke("Who is the Badshah of Bollywood?")
print(result)