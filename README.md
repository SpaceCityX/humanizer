# Humanizer by Shawn Spainhour

A lightweight, AI-powered copy tool that proofreads and rewrites text with channel-specific tone — built for fast, human-sounding communication across email, Slack, text, and long-form documents.

---

## Modes

| Mode | Best For |
|---|---|
| **Auto-detect** | Paste anything — it figures out the channel |
| **Text / DM** | Short, casual, phone-typed messages |
| **Slack / Teams** | Internal chat, polished but conversational |
| **Email** | Professional emails with proper structure and sign-off |
| **Formal Proofread** | Reports, slides, and documents — fixes errors without rewriting |
| **De-AI** | Strips common AI phrasing & punctuation tells while preserving exact structure |

---

## Features

- **Long-Form Document Mode (Toggle)** — flip the toggle right below *"Include 'Keep My Voice' version"* to transform the Input workspace into **Paste Text**, **Upload File** (`.docx` Word / Google Docs export, `.txt`, `.md`, `.html`), or **Google Doc** URL import, with automatic section-by-section De-AI processing and a live progress bar
- **Pronounced Copy & Export Controls** — prominent **Copy Output** header button plus a dedicated bottom action bar with **Copy Rewrite**, **Copy "Keep My Voice"**, **↓ .txt** download, and **→ Input** chaining
- **Multi-Provider BYOK (Bring Your Own Key)** — every user enters and stores their own key privately in their browser (`localStorage`), with support for **Groq**, **Google Gemini**, **OpenAI**, and **OpenRouter**, plus **Test Key**, **Clear**, and optional **Your Name** (for Email sign-offs)
- **Inline Diff View (`Clean` | `Diff`)** — highlights exact word-level additions and removals
- **One-Click Refinements** — quickly adjust any rewrite to be *Shorter*, *Warmer*, *More Direct*, or *More Formal*
- **"Keep My Voice" toggle** — generates a second minimally edited version with its own Copy button
- **QA/QC Summary** — appears after every rewrite across all modes
- **Local History Drawer** — saves your last 15 rewrites locally on your device
- **Dark Mode** — toggle between warm paper light mode and charcoal dark mode
- **Streaming output, Stop button & auto rate-limit recovery** — real-time streaming with instant cancel and automatic retry countdowns on free-tier TPM pauses
- **Mobile & Android APK ready** — responsive touch controls, PWA support, and Capacitor Android builds

---

## Setup (Bring Your Own API Key)

Each user provides their own API key — stored locally in their browser (`localStorage`) and sent only to their chosen provider.

| Provider | Free / Standard API Key | Dedicated / Paid Tier (Higher Limits) |
|---|---|---|
| **Groq** *(default)* | [console.groq.com/keys](https://console.groq.com/keys) | [Groq Dev Tier / Billing](https://console.groq.com/settings/billing) |
| **Google Gemini** | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) | [Google AI Studio Billing](https://aistudio.google.com/spend) |
| **OpenAI** | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) | [OpenAI Billing & Usage Tiers](https://platform.openai.com/settings/organization/billing/overview) |
| **OpenRouter** *(Claude, GPT, Llama)* | [openrouter.ai/keys](https://openrouter.ai/keys) | [OpenRouter Credits](https://openrouter.ai/settings/credits) |

1. Open [spacecityx.github.io/humanizer](https://spacecityx.github.io/humanizer/) (or install the Android APK from GitHub Releases).
2. Choose your **Provider** at the top, paste your API key, and click **Test Key** or **Save Key**.
3. Optionally enter **Your Name** to personalize Email sign-offs.

---

*Built for personal use by Shawn Spainhour.*
