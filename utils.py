import os
import json
from google import genai
from dotenv import load_dotenv
from prompts import build_prompt

# Load environment variables from .env file
load_dotenv()


def configure_gemini():
    """
    Reads the API key from the environment and configures
    the Gemini client. Called once when the app starts.
    """
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found. "
            "Please make sure your .env file exists and contains the key."
        )

    return genai.Client(api_key=api_key)


def clean_response_text(text: str) -> str:
    """
    Strips markdown code fences from the response in case
    Gemini wraps the JSON in ```json ... ``` blocks despite instructions.
    """
    text = text.strip()

    if text.startswith("```"):
        text = text.split("\n", 1)[-1]

    if text.endswith("```"):
        text = text.rsplit("```", 1)[0]

    return text.strip()


# Initialize the client once at module level
load_dotenv()
_client = None


def get_client():
    global _client
    if _client is None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found. "
                "Please make sure your .env file exists and contains the key."
            )
        _client = genai.Client(api_key=api_key)
    return _client


def analyze_claim(claim: str) -> dict:
    """
    Main function called by the Streamlit UI.
    Takes a claim string, sends it to Gemini, and returns
    the parsed JSON response as a Python dictionary.
    """

    # Build the structured prompt
    prompt = build_prompt(claim)

    # Get the configured client
    client = get_client()

    # Send the prompt to Gemini
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    # Extract the raw text from the response
    raw_text = response.text

    # Clean any markdown formatting Gemini may have added
    cleaned_text = clean_response_text(raw_text)

    # Parse the cleaned text as JSON
    result = json.loads(cleaned_text)

    return result