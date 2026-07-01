import os
from dotenv import load_dotenv
from google import genai
from huggingface_hub import InferenceClient

load_dotenv()


def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing in .env file")

    return genai.Client(api_key=api_key)


def get_huggingface_client():
    hf_token = os.getenv("HF_TOKEN")

    if not hf_token:
        raise ValueError("HF_TOKEN is missing in .env file")

    return InferenceClient(token=hf_token)