# ============================================================
# app.py
# FoodPrompt AI — Restaurant Poster & Visual Prompt Generator
# Main Streamlit application entry point
# ============================================================

import os
import streamlit as st
from dotenv import load_dotenv

# Load .env before anything else
load_dotenv()

from config.settings import (
    APP_TITLE,
    APP_SUBTITLE,
    GROQ_MODEL,
    PROMPT_STYLES,
    LIGHTING_STYLES,
    CAMERA_STYLES,
    FOOD_PHOTOGRAPHY_STYLES,
    PLATFORM_TARGETS,
    DETAIL_LEVELS,
)
from utils.groq_client import generate_prompt
from utils.ui_helpers import (
    load_css,
    render_copy_button,
    render_output_card,
    render_header,
    render_section_title,
)

# ── Page Config ────────────────────────────────────────────
st.set_page_config(
    page_title=f"{APP_TITLE} — {APP_SUBTITLE}",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": (
            "**FoodPrompt AI** — Convert restaurant data into "
            "cinematic AI image prompts.\n\nPowered by Groq + LLaMA 3.3 70B."
        )
    },
)

# ── Inject CSS ─────────────────────────────────────────────
load_css()

# ── Session State ──────────────────────────────────────────
if "result" not in st.session_state:
    st.session_state.result = None
if "last_input" not in st.session_state:
    st.session_state.last_input = ""


# ══════════════════════════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════════════════════════
with st.sidebar:
    # Sidebar logo / title
    st.markdown(
        """
        <div style="text-align:center; padding: 0.5rem 0 1.2rem;">
          <div style="font-size:2.4rem;">🍔</div>
          <div style="font-family:'Space Grotesk',sans-serif; font-size:1.15rem;
                      font-weight:700; color:#f1f1f3; margin-top:0.2rem;">
            FoodPrompt <span style="color:#ff6b00;">AI</span>
          </div>
          <div style="font-size:0.75rem; color:#6b7280; margin-top:2px;">
            Restaurant Visual Generator
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    # ── Prompt Style ───────────────────────────────────────
    st.markdown('<div class="sidebar-section-label">🎨 Poster Style</div>', unsafe_allow_html=True)
    selected_style = st.selectbox(
        "Poster Style",
        PROMPT_STYLES,
        index=0,
        label_visibility="collapsed",
        help="Visual aesthetic for the generated poster prompt.",
    )

    # ── Platform Target ────────────────────────────────────
    st.markdown('<div class="sidebar-section-label">📱 Platform Target</div>', unsafe_allow_html=True)
    selected_platform = st.selectbox(
        "Platform Target",
        PLATFORM_TARGETS,
        index=0,
        label_visibility="collapsed",
        help="Optimise aspect ratio and composition for this platform.",
    )

    st.divider()

    # ── Creativity Slider ──────────────────────────────────
    st.markdown('<div class="sidebar-section-label">🎲 Creativity Level</div>', unsafe_allow_html=True)
    creativity = st.slider(
        "Creativity",
        min_value=0.1,
        max_value=1.4,
        value=0.85,
        step=0.05,
        label_visibility="collapsed",
        help="Higher = more creative & surprising prompts. Lower = more predictable.",
    )
    col_lo, col_hi = st.columns(2)
    col_lo.caption("🎯 Precise")
    col_hi.markdown(
        '<div style="text-align:right; font-size:0.75rem; color:#6b7280;">🔥 Creative</div>',
        unsafe_allow_html=True,
    )

    # ── Prompt Detail Level ────────────────────────────────
    st.markdown('<div class="sidebar-section-label">📝 Detail Level</div>', unsafe_allow_html=True)
    detail_level = st.selectbox(
        "Detail Level",
        DETAIL_LEVELS,
        index=1,
        label_visibility="collapsed",
        help="Controls how long and descriptive the generated prompt will be.",
    )

    st.divider()

    # ── Lighting Style ─────────────────────────────────────
    st.markdown('<div class="sidebar-section-label">💡 Lighting Style</div>', unsafe_allow_html=True)
    selected_lighting = st.selectbox(
        "Lighting Style",
        LIGHTING_STYLES,
        index=0,
        label_visibility="collapsed",
    )

    # ── Camera Style ───────────────────────────────────────
    st.markdown('<div class="sidebar-section-label">📷 Camera Style</div>', unsafe_allow_html=True)
    selected_camera = st.selectbox(
        "Camera Style",
        CAMERA_STYLES,
        index=1,
        label_visibility="collapsed",
    )

    # ── Food Photography Style ─────────────────────────────
    st.markdown('<div class="sidebar-section-label">🍽️ Food Photography Style</div>', unsafe_allow_html=True)
    selected_photo_style = st.selectbox(
        "Food Photography Style",
        FOOD_PHOTOGRAPHY_STYLES,
        index=0,
        label_visibility="collapsed",
    )

    st.divider()

    # ── API Key info ───────────────────────────────────────
    st.markdown(
        """
        <div style="font-size:0.78rem; color:#6b7280; line-height:1.6;">
          🔑 Set <code style="color:#ff6b00;">GROQ_API_KEY</code>
          in your <code>.env</code> file or environment variables.<br><br>
          Model: <span style="color:#9ca3af;">llama-3.3-70b-versatile</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════════════════
#  MAIN CONTENT
# ══════════════════════════════════════════════════════════
render_header()

st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

# ── Input Section ──────────────────────────────────────────
st.markdown(
    """
    <div class="glass-card">
    """,
    unsafe_allow_html=True,
)

render_section_title(
    "📋 Restaurant & Product Data",
    "Paste any text, menu details, offer info, or JSON product data below.",
)

user_input = st.text_area(
    label="Input Data",
    label_visibility="collapsed",
    placeholder=(
        'Paste your restaurant/food data here...\n\n'
        'Examples:\n'
        '• "Crispy Fried Chicken Burger – golden sesame bun, smoky BBQ sauce, lettuce, '
        'tomato. $7.99. Limited Friday offer. Dark premium theme."\n\n'
        '• { "restaurant": "Pizza Palace", "item": "Pepperoni Supreme", '
        '"price": "$12", "offer": "20% off weekends", "theme": "luxury" }\n\n'
        '• Campaign text, menu copy, branding notes, ingredient highlights...'
    ),
    height=240,
    key="user_input",
)

st.markdown("</div>", unsafe_allow_html=True)

# ── Generate Button ────────────────────────────────────────
col_btn, col_info = st.columns([2, 3])

with col_btn:
    generate_clicked = st.button(
        "🎬  Generate Prompt",
        key="generate_btn",
        use_container_width=True,
    )

with col_info:
    st.markdown(
        f"""
        <div style="padding:0.6rem 0; font-size:0.82rem; color:#6b7280; line-height:1.7;">
          Style: <strong style="color:#ff6b00;">{selected_style}</strong> &nbsp;·&nbsp;
          Platform: <strong style="color:#ff6b00;">{selected_platform.split("(")[0].strip()}</strong>
          &nbsp;·&nbsp;
          Detail: <strong style="color:#ff6b00;">{detail_level}</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── API Key Guard ──────────────────────────────────────────
if generate_clicked:
    if not os.environ.get("GROQ_API_KEY", "").strip():
        st.error(
            "⚠️  **GROQ_API_KEY not found.**  "
            "Add it to your `.env` file: `GROQ_API_KEY=your_key_here`"
        )
    elif not user_input.strip():
        st.warning("✏️  Please enter some restaurant or food data before generating.")
    else:
        with st.spinner("✨  Crafting your cinematic food prompt…"):
            try:
                result = generate_prompt(
                    raw_input=user_input,
                    style=selected_style,
                    lighting=selected_lighting,
                    camera=selected_camera,
                    food_photo_style=selected_photo_style,
                    platform=selected_platform,
                    creativity=creativity,
                    detail_level=detail_level,
                    model=GROQ_MODEL,
                )
                st.session_state.result = result
                st.session_state.last_input = user_input
            except ValueError as e:
                st.error(f"⚠️  Configuration error: {e}")
            except Exception as e:
                st.error(f"🔴  An error occurred while calling the Groq API:\n\n`{e}`")


# ══════════════════════════════════════════════════════════
#  OUTPUT SECTION
# ══════════════════════════════════════════════════════════
if st.session_state.result:
    result = st.session_state.result

    st.markdown("<div style='height:1.2rem'></div>", unsafe_allow_html=True)
    st.markdown(
        """
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:1rem;">
          <div style="width:4px; height:28px; background:linear-gradient(#ff6b00,#ff3d00);
                      border-radius:4px;"></div>
          <span style="font-family:'Space Grotesk',sans-serif; font-size:1.2rem;
                       font-weight:700; color:#f1f1f3;">Generated Prompt</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Main Prompt ────────────────────────────────────────
    st.markdown(
        '<div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:4px;">'
        '<span style="font-size:0.8rem; font-weight:600; color:#ff6b00; '
        'letter-spacing:1px; text-transform:uppercase;">✦ Main Prompt</span>'
        '</div>',
        unsafe_allow_html=True,
    )

    # Copy button top-right of the prompt section
    render_copy_button(result["main_prompt"], "main_prompt")

    st.markdown(
        f'<div class="prompt-box">{result["main_prompt"]}</div>',
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)

    # ── Negative Prompt ────────────────────────────────────
    with st.expander("🚫  Negative Prompt  (expand to view)", expanded=False):
        render_copy_button(result["negative_prompt"], "neg_prompt")
        st.markdown(
            f'<div class="neg-prompt-box">{result["negative_prompt"]}</div>',
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)

    # ── Design Recommendations Grid ────────────────────────
    st.markdown(
        """
        <div style="font-size:0.8rem; font-weight:600; color:#ff6b00;
                    letter-spacing:1px; text-transform:uppercase; margin-bottom:0.6rem;">
          ✦ Design Recommendations
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        render_output_card(
            "🎨 Recommended Design Style",
            result.get("design_style") or "—",
            accent="#ff6b00",
        )
        render_output_card(
            "📐 Recommended Aspect Ratio",
            result.get("aspect_ratio") or "—",
            accent="#ffb300",
        )

    with col2:
        render_output_card(
            "✍️ Recommended Text Placement",
            result.get("text_placement") or "—",
            accent="#ff6b00",
        )
        render_output_card(
            "💡 Recommended Lighting Style",
            result.get("lighting_style") or "—",
            accent="#ffb300",
        )

    st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)

    # ── Footer badges ──────────────────────────────────────
    st.markdown(
        f"""
        <div style="display:flex; gap:8px; flex-wrap:wrap; margin-top:0.5rem;">
          <span style="background:rgba(255,107,0,0.12); border:1px solid rgba(255,107,0,0.25);
                       color:#ff6b00; font-size:0.73rem; font-weight:600; padding:4px 12px;
                       border-radius:50px;">🎬 {selected_style}</span>
          <span style="background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.08);
                       color:#9ca3af; font-size:0.73rem; padding:4px 12px;
                       border-radius:50px;">📱 {selected_platform.split("(")[0].strip()}</span>
          <span style="background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.08);
                       color:#9ca3af; font-size:0.73rem; padding:4px 12px;
                       border-radius:50px;">💡 {selected_lighting}</span>
          <span style="background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.08);
                       color:#9ca3af; font-size:0.73rem; padding:4px 12px;
                       border-radius:50px;">📷 {selected_camera}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)


# ── Empty State ────────────────────────────────────────────
elif not generate_clicked:
    st.markdown(
        """
        <div style="text-align:center; padding:3.5rem 1rem; opacity:0.55;">
          <div style="font-size:3rem; margin-bottom:0.8rem;">🍽️</div>
          <div style="font-family:'Space Grotesk',sans-serif; font-size:1rem;
                      font-weight:600; color:#6b7280;">
            Your generated prompt will appear here
          </div>
          <div style="font-size:0.82rem; color:#4b5563; margin-top:0.4rem;">
            Paste your restaurant data above and hit the generate button
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
