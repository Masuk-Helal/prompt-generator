# ============================================================
# utils/ui_helpers.py
# UI utility functions for FoodPrompt AI
# ============================================================

import os
import streamlit as st
import streamlit.components.v1 as components


def load_css() -> None:
    """Inject the custom CSS stylesheet into the Streamlit app."""
    css_path = os.path.join(os.path.dirname(__file__), "..", "styles", "custom.css")
    css_path = os.path.normpath(css_path)
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            css_content = f.read()
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)


def render_copy_button(text: str, button_key: str) -> None:
    """
    Render a floating copy-to-clipboard button (top-right of the
    enclosing container) using an injected HTML/JS component.
    The button uses the browser Clipboard API — no server round-trip.
    """
    # Escape backticks and backslashes so the string is safe inside
    # a JS template literal.
    safe_text = text.replace("\\", "\\\\").replace("`", "\\`").replace("$", "\\$")

    html_code = f"""
    <div style="display:flex; justify-content:flex-end; margin-bottom:-8px;">
      <button
        id="copy-btn-{button_key}"
        onclick="(function(){{
          navigator.clipboard.writeText(`{safe_text}`)
            .then(function(){{
              var btn = document.getElementById('copy-btn-{button_key}');
              btn.innerText = '✓ Copied!';
              btn.style.background = 'linear-gradient(135deg,#22c55e,#16a34a)';
              setTimeout(function(){{
                btn.innerText = '⧉ Copy Prompt';
                btn.style.background = 'linear-gradient(135deg,#ff6b00,#ff3d00)';
              }}, 2000);
            }})
            .catch(function(){{
              var btn = document.getElementById('copy-btn-{button_key}');
              btn.innerText = '✗ Failed';
              setTimeout(function(){{
                btn.innerText = '⧉ Copy Prompt';
              }}, 2000);
            }});
        }})()"
        style="
          background: linear-gradient(135deg, #ff6b00, #ff3d00);
          color: #ffffff;
          border: none;
          border-radius: 8px;
          padding: 6px 16px;
          font-size: 13px;
          font-weight: 600;
          letter-spacing: 0.4px;
          cursor: pointer;
          transition: all 0.2s ease;
          box-shadow: 0 0 12px rgba(255,107,0,0.45);
        "
        onmouseover="this.style.boxShadow='0 0 20px rgba(255,107,0,0.75)'"
        onmouseout="this.style.boxShadow='0 0 12px rgba(255,107,0,0.45)'"
      >
        ⧉ Copy Prompt
      </button>
    </div>
    """
    components.html(html_code, height=44)


def render_output_card(label: str, value: str, accent: str = "#ff6b00") -> None:
    """Render a styled output card for secondary fields."""
    st.markdown(
        f"""
        <div class="output-card">
          <div class="output-card-label" style="color:{accent};">{label}</div>
          <div class="output-card-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    """Render the app hero header section."""
    st.markdown(
        """
        <div class="hero-header">
          <div class="hero-badge">🍔 AI-Powered</div>
          <h1 class="hero-title">
            Food<span class="gradient-text">Prompt</span> AI
          </h1>
          <p class="hero-subtitle">
            Convert restaurant data into cinematic, high-converting AI image prompts —
            optimised for Midjourney, FLUX &amp; DALL·E
          </p>
          <div class="hero-tags">
            <span class="tag">🎬 Cinematic</span>
            <span class="tag">📸 Commercial</span>
            <span class="tag">🌟 Premium</span>
            <span class="tag">⚡ Instant</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_title(title: str, subtitle: str = "") -> None:
    """Render a styled section heading."""
    sub_html = f'<p class="section-subtitle">{subtitle}</p>' if subtitle else ""
    st.markdown(
        f'<div class="section-title">{title}{sub_html}</div>',
        unsafe_allow_html=True,
    )
