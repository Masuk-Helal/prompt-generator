# 🍔 FoodPrompt AI — Restaurant Poster & Visual Prompt Generator

Convert restaurant data into **cinematic, high-converting AI image prompts** — optimised for **Midjourney**, **FLUX**, and **DALL·E**.

---

## 📁 Project Structure

```
prompt-genarator/
│
├── app.py                  ← Main Streamlit application
├── requirements.txt        ← Python dependencies
├── .env                    ← Your secret API keys (never commit this)
├── .env.example            ← Example env file template
├── .gitignore
│
├── config/
│   ├── __init__.py
│   └── settings.py         ← App constants, dropdown options
│
├── utils/
│   ├── __init__.py
│   ├── groq_client.py      ← Groq API calls + response parsing
│   ├── prompt_builder.py   ← System prompt + user message builder
│   └── ui_helpers.py       ← CSS loader, copy button, UI components
│
└── styles/
    └── custom.css          ← Premium dark SaaS UI styles
```

---

## ⚙️ Prerequisites

| Requirement | Version |
|-------------|---------|
| Python      | 3.9+    |
| pip         | latest  |

---

## 🚀 How to Run (Step by Step)

### Step 1 — Open a terminal in the project folder

```bash
cd "C:\Users\Diganta\Desktop\Projects\prompt-genarator"
```

---

### Step 2 — (Recommended) Create a virtual environment

```bash
# Create virtual environment
python -m venv venv

# Activate it — Windows CMD / PowerShell
venv\Scripts\activate

# Activate it — Git Bash / WSL
source venv/Scripts/activate
```

You should see `(venv)` at the start of your terminal prompt.

---

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `streamlit` — Web UI framework
- `groq` — Groq Python SDK
- `python-dotenv` — Loads `.env` file automatically

---

### Step 4 — Confirm your `.env` file exists

The `.env` file in the project root should look like this:

```env
GROQ_API_KEY=gsk_your_key_here
```

It is already configured. Do **not** commit this file to GitHub.

---

### Step 5 — Run the app

```bash
streamlit run app.py
```

Streamlit will print something like:

```
  Local URL:  http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

Open **http://localhost:8501** in your browser. The app is ready.

---

## 🎮 How to Use the App

1. **Paste your restaurant/food data** in the large input box.
   - Plain text, marketing copy, menu details, or JSON all work.

2. **Configure settings** in the left sidebar:
   - 🎨 Poster Style (Fast Food Ad, Luxury Restaurant, Ramadan Offer, etc.)
   - 📱 Platform Target (Instagram, Facebook Ad, Flyer, etc.)
   - 🎲 Creativity slider
   - 📝 Detail Level
   - 💡 Lighting, Camera, and Food Photography Style

3. Click **"🎬 Generate Restaurant Poster Prompt"**

4. The app returns:
   - ✦ **Main Prompt** — ready to paste into Midjourney / FLUX / DALL·E
   - 🚫 **Negative Prompt** — what to exclude
   - 🎨 **Recommended Design Style**
   - 📐 **Recommended Aspect Ratio**
   - ✍️ **Recommended Text Placement**
   - 💡 **Recommended Lighting Style**

5. Use the **⧉ Copy Prompt** button (top-right of the prompt box) to copy instantly.

---

## 🧪 Example JSON Input

```json
{
  "restaurant": "Burger House",
  "item": "Double Smash Burger",
  "price": "$9.99",
  "offer": "Buy 1 Get 1 Free – Fridays Only",
  "theme": "dark premium neon"
}
```

---

## 🌐 Supported AI Platforms

The generated prompts are tested and optimised for:

| Platform    | Usage |
|-------------|-------|
| Midjourney  | Paste directly as prompt |
| FLUX        | Use in Replicate / Fal.ai |
| DALL·E 3    | Use in ChatGPT or OpenAI API |

---

## 🛑 Stopping the App

Press `Ctrl + C` in the terminal where Streamlit is running.

---

## 🔄 Restarting After Closing Terminal

```bash
cd "C:\Users\Diganta\Desktop\Projects\prompt-genarator"
venv\Scripts\activate
streamlit run app.py
```

---

## 🔑 API Key

- Model used: `llama-3.3-70b-versatile` via **Groq**
- Manage your key at: https://console.groq.com
- Free tier is available with generous rate limits

---

## ❓ Troubleshooting

| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `GROQ_API_KEY not found` | Make sure `.env` file exists in the project root |
| Blank page in browser | Wait a few seconds and refresh; Streamlit may still be loading |
| Port 8501 already in use | Run `streamlit run app.py --server.port 8502` |
| `venv\Scripts\activate` not recognised | Use PowerShell or run `Set-ExecutionPolicy RemoteSigned` first |
