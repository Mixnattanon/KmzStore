import os
import google.generativeai as genai

def configure_gemini(api_key: str = None) -> None:
    """
    Configures the Gemini client with an API key.

    Args:
        api_key: The API key for the Gemini API. If not provided, it will
                 be read from the GOOGLE_API_KEY environment variable.

    Raises:
        ValueError: If the API key is not provided or set as an environment variable.
    """
    if api_key:
        genai.configure(api_key=api_key)
    elif "GOOGLE_API_KEY" in os.environ:
        genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
    else:
        raise ValueError("API key must be provided or set as an environment variable.")