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
| **Long-Form De-AI** | Full documents & articles — drop `.docx` / `.txt` / `.md` files or import a Google Doc link for automatic section-by-section De-AI |

---

## Features

- **Long-Form Document & Google Doc Import** — drag-and-drop `.docx` (Word / Google Docs export), `.txt`, `.md`, or `.html` files directly into the editor, or import shared Google Docs links; large documents automatically process section-by-section with a live progress bar while preserving structure
- **Pronounced Copy & Export Controls** — prominent **Copy Output** header button plus a dedicated bottom action bar with **Copy Rewrite**, **Copy "Keep My Voice"**, **↓ .txt** download, and **→ Input** chaining
- **Inline Diff View (`Clean` | `Diff`)** — highlights exact word-level additions and removals
- **Groq Model Selector** — switch between `GPT-OSS 120B`, `Llama 3.3 70B`, and `Llama 3.1 8B Fast`
- **One-Click Refinements** — quickly adjust any rewrite to be *Shorter*, *Warmer*, *More Direct*, or *More Formal*
- **"Keep My Voice" toggle** — generates a second minimally edited version with its own Copy button
- **QA/QC Summary** — appears after every rewrite across all modes
- **Local History Drawer** — saves your last 15 rewrites locally on your device
- **Dark Mode** — toggle between warm paper light mode and charcoal dark mode
- **Streaming output & Stop button** — real-time streaming with instant cancel support
- **Mobile & Android APK ready** — responsive touch controls, PWA support, and Capacitor Android builds

---

## Setup

### 1. Get a free Groq API key
Go to [console.groq.com](https://console.groq.com), sign up, and create an API key. It's free.

### 2. Open the app
Visit [spacecityx.github.io/humanizer](https://spacecityx.github.io/humanizer/), install the Android APK from GitHub Releases, or open `index.html` locally in any browser.

### 3. Enter your key
Paste your Groq API key (`gsk_...`) into the **Groq API Key** field at the top and click **Save Key**. The banner collapses into a compact **Key ✓** badge once saved. Your key is stored locally in your browser and sent only to Groq's API.

---

*Built for personal use by Shawn Spainhour.*
