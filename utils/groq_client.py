# ============================================================
# utils/groq_client.py
# Multi-provider AI client — supports Groq and DeepSeek
# Switch provider by setting AI_PROVIDER in your .env file
# ============================================================

import os
from groq import Groq
from openai import OpenAI
from utils.prompt_builder import build_system_prompt, build_user_message, build_menu_system_prompt

# Default models per provider
DEFAULT_MODELS = {
    "groq":     "llama-3.3-70b-versatile",
    "deepseek": "deepseek-chat",
}

# DeepSeek OpenAI-compatible base URL
DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"


def get_provider() -> str:
    """Read AI_PROVIDER from env. Defaults to 'groq'."""
    return os.environ.get("AI_PROVIDER", "groq").strip().lower()


def get_client():
    """
    Return the correct API client based on AI_PROVIDER.
    - 'groq'     → Groq SDK client
    - 'deepseek' → OpenAI SDK client pointed at DeepSeek base URL
    """
    provider = get_provider()

    if provider == "groq":
        api_key = os.environ.get("GROQ_API_KEY", "").strip()
        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is not set. "
                "Add it to your .env file."
            )
        return Groq(api_key=api_key)

    elif provider == "deepseek":
        api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
        if not api_key:
            raise ValueError(
                "DEEPSEEK_API_KEY is not set. "
                "Add it to your .env file."
            )
        return OpenAI(api_key=api_key, base_url=DEEPSEEK_BASE_URL)

    else:
        raise ValueError(
            f"Unknown AI_PROVIDER '{provider}'. "
            "Valid options: 'groq', 'deepseek'."
        )


def resolve_model(model_override: str) -> str:
    """
    If model_override is the old Groq default and the active provider
    is DeepSeek, swap it for the DeepSeek default automatically.
    Otherwise use whatever was passed in.
    """
    provider = get_provider()
    groq_default = DEFAULT_MODELS["groq"]
    if model_override == groq_default and provider == "deepseek":
        return DEFAULT_MODELS["deepseek"]
    return model_override


def generate_prompt(
    raw_input: str,
    style: str,
    lighting: str,
    camera: str,
    food_photo_style: str,
    platform: str,
    creativity: float,
    detail_level: str,
    model: str = "llama-3.3-70b-versatile",
) -> dict:
    """
    Call the active AI provider and return a structured dict with:
      - main_prompt
      - negative_prompt
      - design_style
      - aspect_ratio
      - text_placement
      - lighting_style
    """
    client = get_client()
    active_model = resolve_model(model)

    # Merge both system prompts into one — LLM APIs only honour a single
    # system role; sending two causes the second to be ignored.
    combined_system_prompt = (
        build_system_prompt()
        + "\n\n---\n\n"
        + build_menu_system_prompt()
    )

    user_message = build_user_message(
        raw_input=raw_input,
        style=style,
        lighting=lighting,
        camera=camera,
        food_photo_style=food_photo_style,
        platform=platform,
        detail_level=detail_level,
    )

    response = client.chat.completions.create(
        model=active_model,
        messages=[
            {"role": "system", "content": combined_system_prompt},
            {"role": "user", "content": user_message},
        ],
        temperature=creativity,
        max_tokens=2048,
    )

    raw_text = response.choices[0].message.content.strip()
    return parse_response(raw_text)


def parse_response(text: str) -> dict:
    """
    Parse the structured LLM response into individual fields.
    The model is instructed to use labelled sections, which we
    extract here.  Falls back gracefully if a section is missing.
    """
    sections = {
        "main_prompt": "",
        "negative_prompt": "",
        "design_style": "",
        "aspect_ratio": "",
        "text_placement": "",
        "lighting_style": "",
    }

    # Map section headers (lowercase) → dict key
    header_map = {
        "main prompt": "main_prompt",
        "negative prompt": "negative_prompt",
        "recommended design style": "design_style",
        "recommended aspect ratio": "aspect_ratio",
        "recommended text placement": "text_placement",
        "recommended lighting style": "lighting_style",
    }

    current_key = None
    buffer: list[str] = []

    for line in text.splitlines():
        stripped = line.strip()
        # Check if this line is a section header
        matched_key = None
        for header, key in header_map.items():
            if stripped.lower().startswith(header):
                matched_key = key
                break

        if matched_key:
            # Save previous buffer
            if current_key:
                sections[current_key] = "\n".join(buffer).strip()
            current_key = matched_key
            # Grab inline content after the colon / header text
            colon_idx = stripped.find(":")
            inline = stripped[colon_idx + 1:].strip() if colon_idx != -1 else ""
            buffer = [inline] if inline else []
        else:
            if current_key:
                buffer.append(line)

    # Flush the last buffer
    if current_key:
        sections[current_key] = "\n".join(buffer).strip()

    # If parsing fails entirely, treat the whole response as main_prompt
    if not sections["main_prompt"]:
        sections["main_prompt"] = text

    return sections
