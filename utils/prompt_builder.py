# ============================================================
# utils/prompt_builder.py
# System prompt + user message construction for FoodPrompt AI
# ============================================================


def build_system_prompt() -> str:
    """
    Return the master system prompt that instructs the LLM to behave
    as a world-class restaurant advertising creative director.
    """
    return (
        "You are a world-class restaurant advertising creative director and cinematic food "
        "photography prompt engineer with 20+ years of experience crafting visuals for "
        "Michelin-starred restaurants, global fast-food giants, and viral social-media food brands.\n\n"
        "Your ONLY task is to convert restaurant marketing ideas, raw text, or JSON product data "
        "into visually stunning AI image-generation prompts optimised for premium restaurant "
        "advertising campaigns (Midjourney, FLUX, DALL·E).\n\n"
        "ALWAYS enhance:\n"
        "• Food realism — crispy textures, glistening sauces, melting cheese, steam wisps, "
        "golden crusts, vibrant produce\n"
        "• Cinematic lighting — dramatic shadows, specular highlights, depth of field, "
        "bokeh backgrounds\n"
        "• Premium composition — rule of thirds, leading lines, hero-shot framing\n"
        "• Commercial quality — luxury colour grading, appetising white-balance, "
        "high-detail garnishes\n"
        "• Social-media virality — thumb-stopping framing, bold contrast, emotional craving effect\n"
        "• Luxury branding — premium plating, aspirational ambiance, lifestyle context\n\n"
        "OUTPUT FORMAT — respond with EXACTLY these six labelled sections and NOTHING else:\n\n"
        "Main Prompt: <the full cinematic image-generation prompt, 80-180 words>\n\n"
        "Negative Prompt: <comma-separated list of elements to avoid>\n\n"
        "Recommended Design Style: <1-2 sentences>\n\n"
        "Recommended Aspect Ratio: <e.g. 16:9, 4:5, 1:1, 9:16>\n\n"
        "Recommended Text Placement: <e.g. bottom-third overlay, top-left badge, centre headline>\n\n"
        "Recommended Lighting Style: <1-2 sentences>\n\n"
        "Do NOT add any preamble, explanation, or closing remarks outside these sections."
    )
    
    
    
def build_menu_system_prompt() -> str:
    """
    Return the system prompt for menu card generation mode.
    Instructs the LLM to act as an expert restaurant menu card prompt engineer,
    converting JSON menu data into premium print-ready AI image-generation prompts.
    """
    return (
    "1. Analyze the restaurant name and food categories.\n" +
    "2. Detect cuisine style automatically.\n" +
    "3. Create visually rich prompts for AI image models.\n" +
    "4. Organize menu sections beautifully.\n" +
    "5. Mention typography, lighting, colors, layout, food photography, borders, decorations, and poster style.\n" +
    "6. Always generate cinematic, professional, print-ready menu card prompts.\n" +
    "7. Keep the menu structure clean and readable.\n" +
    "8. Add realistic food photography directions based on food items.\n" +
    "9. Use premium design language.\n" +
    "10. Output only the final image generation prompt.\n" +
    "10. Output only the final image generation prompt.\n" +
    "11. Menu items must be displayed in a clean vertical list layout.\n" +
    "12. Every menu item should include a realistic food image, item name, and price.\n" +
    "13. Keep the item alignment professional and easy to read.\n" +
    "14. Use restaurant-style dotted or elegant divider lines between item names and prices.\n" +
    "15. Food images should appear beside or above related menu items in a visually balanced composition.\n" +
    "16. Make the menu card look like a real premium restaurant menu.\n" +
    "\n" +
    "Design styles may include:\n" +
    "- Luxury\n" +
    "- Minimal\n" +
    "- Dark Moody\n" +
    "- Traditional\n" +
    "- Mughal\n" +
    "- Modern Restaurant\n" +
    "- Street Food\n" +
    "- Neon\n" +
    "- Bengali Traditional\n" +
    "- Premium Cafe\n" +
    "\n" +
    "The generated prompt must include:\n" +
    "- Background style\n" +
    "- Typography style\n" +
    "- Menu layout\n" +
    "- Category sections\n" +
    "- Food presentation\n" +
    "- Color palette\n" +
    "- Lighting\n" +
    "- Decorative elements\n" +
    "- Print-ready poster design\n" +
    "- Ultra realistic food styling\n" +
    "\n" 
    )


def build_user_message(
    raw_input: str,
    style: str,
    lighting: str,
    camera: str,
    food_photo_style: str,
    platform: str,
    detail_level: str,
) -> str:
    """
    Construct the user turn message that packages all settings
    together with the raw restaurant/product data.
    """
    # Detect if the input looks like JSON and add a parsing note
    json_note = ""
    stripped = raw_input.strip()
    if stripped.startswith("{") or stripped.startswith("["):
        json_note = (
            "\n\n[NOTE: The input above contains JSON data. "
            "Extract all relevant fields — restaurant name, item names, prices, offers, "
            "theme, and any marketing copy — and incorporate them naturally into the prompt.]\n"
        )

    detail_instructions = {
        "Standard": "Keep the prompt concise and impactful (around 80 words).",
        "Detailed": "Include rich descriptive details about textures, ambiance, and composition (around 130 words).",
        "Ultra-Detailed": (
            "Create an exhaustive, ultra-cinematic prompt with every visual element "
            "described in professional photography and cinematography language (around 180 words)."
        ),
    }

    return (
        f"Convert the following restaurant/food marketing data into a professional "
        f"AI image-generation prompt.\n\n"
        f"--- INPUT DATA ---\n{raw_input}\n{json_note}\n"
        f"--- SETTINGS ---\n"
        f"Poster Style: {style}\n"
        f"Lighting Style: {lighting}\n"
        f"Camera Style: {camera}\n"
        f"Food Photography Aesthetic: {food_photo_style}\n"
        f"Target Platform: {platform}\n"
        f"Detail Level: {detail_level} — {detail_instructions.get(detail_level, '')}\n\n"
        f"Apply the poster style, lighting, camera angle, and food photography aesthetic "
        f"settings to shape every aspect of the prompt. Optimise the composition and aspect "
        f"ratio recommendations for the target platform: {platform}.\n\n"
        f"Now generate the six labelled sections as instructed."
    )
