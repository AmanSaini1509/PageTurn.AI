import os
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model = os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
    temperature = 0.2
)