import os
import argparse
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

model_name = "gemini-2.5-flash"
prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

