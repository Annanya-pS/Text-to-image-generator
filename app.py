import streamlit as st
from dotenv import load_dotenv
import os
from PIL import Image
from io import BytesIO
import requests
import time
from urllib.parse import quote

from prompts import (
    REALISM_TEMPLATE,
    ANIME_TEMPLATE,
    SKETCH_TEMPLATE
)

load_dotenv()

st.set_page_config(page_title="AI Image Generator", page_icon="🎨")

st.title("🎨 Text-to-Image Generator")

subject = st.text_input(
    "Describe the subject",
    placeholder="e.g. a cat sitting on a rooftop at sunset"
)

style = st.selectbox("Choose style", ["Realism", "Anime", "Sketch"])

if style == "Realism":
    prompt = REALISM_TEMPLATE.format(subject=subject)
elif style == "Anime":
    prompt = ANIME_TEMPLATE.format(subject=subject)
else:
    prompt = SKETCH_TEMPLATE.format(subject=subject)

# Show prompt preview
with st.expander("📝 View Full Prompt"):
    st.code(prompt)

seed = st.sidebar.number_input("Seed", 0, 10000, 42)
width = st.sidebar.selectbox("Width", [512, 768, 1024], index=2)
height = st.sidebar.selectbox("Height", [512, 768, 1024], index=2)

if st.button("🎨 Generate Image", type="primary") and subject:
    with st.spinner("🎨 Generating your image..."):
        try:
            encoded_prompt = quote(prompt)
            image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?seed={seed}&width={width}&height={height}&nologo=true"
            
            response = requests.get(image_url, timeout=60)
            
            if response.status_code == 200:
                image = Image.open(BytesIO(response.content))
                st.image(image, width=width)
                
                # Download button
                buf = BytesIO()
                image.save(buf, format="PNG")
                st.download_button(
                    "⬇️ Download Image",
                    buf.getvalue(),
                    f"ai_image_{int(time.time())}.png",
                    "image/png"
                )
                st.success("✅ Image generated successfully!")
            else:
                st.error(f"❌ Failed to generate. Status: {response.status_code}")
                
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

st.markdown("---")
st.markdown("Built with ❤️ using Streamlit")