# import os

# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()

# api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
# if not api_key:
#     raise RuntimeError("Set GOOGLE_API_KEY or GEMINI_API_KEY in your .env file.")

# llm = ChatGoogleGenerativeAI(
#     model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite",temperature=0),
#     api_key=api_key,
# )

# result = llm.invoke("Suggest me 5 indian names")
# print(result.content)

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite',temperature=1.5)

result = model.invoke('give me 5 lines of cricket poem')

print(result.content)