# ============================================================
# config/settings.py
# Application-wide constants and configuration for
# FoodPrompt AI — Restaurant Visual Generator
# ============================================================

APP_TITLE = "FoodPrompt AI"
APP_SUBTITLE = "Restaurant Poster & Visual Prompt Generator"

# Groq model
GROQ_MODEL = "llama-3.3-70b-versatile"

# ----- Dropdown options -----

PROMPT_STYLES = [
    "Fast Food Ad",
    "Restaurant Flyer",
    "Restaurant Menu Card",    
    "Luxury Restaurant",
    "Street Food",
    "Cafe Aesthetic",
    "Instagram Promo",
    "Facebook Poster",
    "Food Photography",
    "Cinematic Commercial",
    "Dark Moody Food Shot",
    "Neon Fast Food",
    "Minimal Premium",
    "Ramadan Offer Poster",
    "Eid Campaign",
    "Combo Offer Banner",
]

LIGHTING_STYLES = [
    "Studio Softbox",
    "Golden Hour Natural",
    "Dramatic Side Light",
    "Neon Backlight",
    "Candlelight Warm",
    "Dark Moody Low-Key",
    "Overhead Flat Lay",
    "Cinematic Rembrandt",
    "Ring Light",
    "Window Natural Diffused",
]

CAMERA_STYLES = [
    "Macro Close-Up",
    "45-Degree Angle",
    "Top-Down Flat Lay",
    "Eye-Level Hero Shot",
    "Low Angle Dramatic",
    "Tilted Lifestyle",
    "Wide Establishing",
    "Shallow Depth of Field",
    "Split Composition",
    "Symmetrical Center",
]

FOOD_PHOTOGRAPHY_STYLES = [
    "Dark & Moody",
    "Bright & Airy",
    "Rustic & Earthy",
    "Luxury Fine Dining",
    "Street / Casual",
    "Neon Cyberpunk",
    "Minimalist White",
    "Warm Cozy Bokeh",
    "Industrial Gritty",
    "Festive & Vibrant",
]

PLATFORM_TARGETS = [
    "Instagram Post (1:1)",
    "Instagram Story (9:16)",
    "Facebook Ad (4:5)",
    "YouTube Thumbnail (16:9)",
    "Food Delivery Banner (3:1)",
    "TikTok Promo (9:16)",
    "Restaurant Flyer (A4)",
    "Digital Menu Board (16:9)",
]

DETAIL_LEVELS = ["Standard", "Detailed", "Ultra-Detailed"]
