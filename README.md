# 🎨 Text-to-Image Generator

## Overview
This project is a **text-to-image generation web app** built using **Streamlit**.  
It allows users to generate images from natural language prompts using a free, hosted image generation API.

The app demonstrates how prompt engineering and basic generation parameters influence image outputs.

---

## Features
- Convert text prompts into images
- Built-in **prompt templates**:
  - Realism
  - Anime
  - Sketch
- Seed control for reproducibility
- Adjustable image resolution (width & height)
- Preview of the full generated prompt
- Download generated images as PNG
- Clean and simple Streamlit UI

---

## How It Works
User Text Input -> Prompt Template Selection-> Final Prompt Construction-> Image Generation API Call ->Image Display & Download


---

## Prompt Templates
The app uses predefined prompt templates to guide image generation:

- **Realism**: focuses on photographic details
- **Anime**: focuses on illustration and anime-style rendering
- **Sketch**: focuses on hand-drawn, pencil-style images

This demonstrates **prompt engineering for image generation**.

---

## Parameters Explained
- **Seed**: Controls randomness. Same seed + same prompt → similar output.
- **Width / Height**: Controls output image resolution.
- **Style**: Selects the prompt template used for generation.

---

## Tech Stack
- Python
- Streamlit
- Pillow (PIL)
- Requests
- Dotenv

---

## API Note
This project uses a **free image generation API** accessed via HTTP requests.  
The backend service is externally hosted and may have:
- Rate limits
- Occasional latency
- No guaranteed determinism

This project does **not** run diffusion models locally.

---

## How to Run Locally

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd <repo-folder>
