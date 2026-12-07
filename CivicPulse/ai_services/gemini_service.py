from decouple import config

from google import genai

from pathlib import Path

from google.genai import types

import time

import json

import mimetypes

# Load Gemini API key from .env
GEMINI_API_KEY = config('GEMINI_API_KEY')

# Create Gemini client
client = genai.Client(
    api_key=GEMINI_API_KEY,
    http_options={
        "timeout": 30000
    }
)

def generate_gemini_response(contents):
    for attempt in range(3):
        try:
            return client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=contents,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )

        except Exception as error:
            if attempt == 2:
                raise

            print(f"Gemini request failed: {error}")
            print("Retrying in 5 seconds...")

            time.sleep(5)

def test_gemini_connection():

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Say hello to CivicPulse AI in one sentence."
    )

    return response.text


def analyze_complete_complaint(title, description, image_path=None) :

    prompt = f"""
    You are an AI assistant for CivicPulse AI,
    a civic infrastructure monitoring system.

    Analyze the citizen's complaint and the uploaded
    photograph, if provided.

    TITLE: {title}
    DESCRIPTION: {description}

    Return a JSON object with exactly these fields:

    {{
        "category": "road_damage, garbage, water_leakage, streetlight, drainage, or other",
        "summary": "Short summary of the complaint",
        "priority": "low, medium, or high",
        "recommended_service_category": "roads, sanitation, water_supply, electrical, drainage, or null",
        "image_observations": "Describe visible evidence or mention no image provided"
    }}

    Rules:
    - Consider both the description and photograph.
    - Do not invent facts.
    - If image evidence conflicts with the description,
      mention the discrepancy in image_observations.
    - Recommend only one service category from the listed options.
    - If the appropriate service category is unclear, return null.
    - Do not identify or guess the responsible government authority.
    - AI recommendations are suggestions for human review.
    - Return only valid JSON.
    """

    contents = [prompt]

    if image_path :

        image_file = Path(image_path)

        if not image_file.is_file() :

            raise FileNotFoundError(
                f"Image file not found: {image_path}"
            )

        mime_type, _ = mimetypes.guess_type(image_path)

        allowed_types = ['image/jpeg', 'image/png', 'image/webp']

        if mime_type not in allowed_types :
            
            raise ValueError("Only JPEG, PNG and WebP images are supported.")

        image = types.Part.from_bytes(
            data=image_file.read_bytes(),
            mime_type=mime_type
        )

        contents.append(image)

    response = generate_gemini_response(contents)

    response_text = response.text

    if response.candidates :

        print("Gemini finish reason:", response.candidates[0].finish_reason)

    if not response_text or not response_text.strip() :

        raise RuntimeError(
            f"Gemini returned an empty response. "
            f"Prompt feedback: {response.prompt_feedback}"
        )

    try :

        return json.loads(response_text)

    except json.JSONDecodeError as error :

        raise ValueError(
            f"Gemini returned invalid JSON: {response_text}"
        ) from error




# def list_available_models():
#     for model in client.models.list():
#         if 'generateContent' in (model.supported_actions or []):
#             print(model.name)