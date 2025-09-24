import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
import requests
from PIL import Image
from io import BytesIO
import urllib.parse
import time

# Load environment variables from .env
load_dotenv()

# Get API key
groq_api_key = os.getenv("GROQ_API_KEY")

# Initialize Groq client
groq_client = Groq(api_key=groq_api_key)

st.set_page_config(
    page_title="MagicNarrator",
    page_icon="📖",
    layout="wide"
)

# Header with logo and title
try:
    # Center the logo and title
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("story.jpg", use_container_width=True)
        st.markdown("<h1 style='text-align: center; margin-top: -10px;'>🪄 MagicNarrator</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; font-style: italic; color: #666; margin-top: -15px;'>Where stories come alive with AI magic</p>", unsafe_allow_html=True)
except:
    # Fallback if image doesn't exist
    st.markdown("<h1 style='text-align: center;'>📖🪄 MagicNarrator</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-style: italic; color: #666;'>Where stories come alive with AI magic</p>", unsafe_allow_html=True)

st.markdown("---")

# Sidebar with branding
if os.path.exists("story.jpg"):
    st.sidebar.image("story.jpg", width=150, caption="MagicNarrator")
else:
    st.sidebar.markdown("## 🪄 MagicNarrator")

st.sidebar.markdown("*Create magical stories with AI*")
st.sidebar.markdown("---")

st.sidebar.header("🎨 Free Image Generation")
generate_image = st.sidebar.checkbox("Generate accompanying image", value=True)
image_provider = st.sidebar.selectbox(
    "Choose free image provider:",
    ["Pollinations AI", "Picsum Photos (Stock)", "Lorem Picsum (Abstract)"]
)

# User inputs
genre = st.selectbox("Choose a genre:", ["Fantasy", "Romance", "Horror", "Adventure", "Sci-Fi", "Poem"])
theme = st.text_input("Enter a theme (e.g., friendship, courage, magic):")
characters = st.text_area("Enter characters (comma-separated):", "Alice, a talking cat")
length = st.slider("Length (words approx.):", 50, 500, 200)

def generate_image_prompt(story_text, genre, theme, characters):
    """Generate an optimized prompt for image generation"""
    prompt = f"{genre} style illustration with {characters}, {theme} theme"
    
    # Add style modifiers
    if genre.lower() == "fantasy":
        prompt += ", magical, mystical, ethereal"
    elif genre.lower() == "horror":
        prompt += ", dark, spooky, atmospheric"
    elif genre.lower() == "sci-fi":
        prompt += ", futuristic, technological, space"
    elif genre.lower() == "romance":
        prompt += ", beautiful, romantic, soft lighting"
    elif genre.lower() == "adventure":
        prompt += ", dynamic, action, heroic"
    
    prompt += ", high quality, detailed, cinematic"
    return prompt

def generate_image_pollinations(prompt):
    """Generate image using Pollinations AI (Free)"""
    try:
        encoded_prompt = urllib.parse.quote(prompt)
        url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=1024&model=flux&enhance=true"
        
        st.info(f"🎨 Generating image with prompt: {prompt}")
        
        response = requests.get(url, timeout=30)
        if response.status_code == 200:
            return BytesIO(response.content)
        else:
            st.error(f"Pollinations error: Status {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Pollinations Error: {str(e)}")
        return None

def generate_picsum_image(width=1024, height=1024, blur_level=None):
    """Generate random stock photo from Picsum"""
    try:
        url = f"https://picsum.photos/{width}/{height}"
        if blur_level:
            url += f"?blur={blur_level}"
        
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return BytesIO(response.content)
        return None
    except Exception as e:
        st.error(f"Picsum Error: {str(e)}")
        return None

def generate_abstract_image():
    """Generate abstract placeholder image"""
    try:
        # Using a geometric pattern generator
        seed = hash(theme + genre) % 1000
        url = f"https://picsum.photos/seed/{seed}/1024/1024"
        
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return BytesIO(response.content)
        return None
    except Exception as e:
        st.error(f"Abstract image error: {str(e)}")
        return None

if st.button("✨ Create Magic Story", type="primary", use_container_width=True):
    # Build prompt for story
    story_prompt = f"Write a {genre.lower()} piece based on the theme '{theme}'. "\
                  f"Include the following characters: {characters}. "\
                  f"Make it around {length} words."

    with st.spinner("🪄 Weaving your magical story..."):
        # Generate story
        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": story_prompt}],
            temperature=0.8
        )
        story_output = response.choices[0].message.content

    # Generate image if requested (show image first)
    if generate_image:
        with st.spinner("🎨 Painting your story's vision..."):
            
            if image_provider == "Pollinations AI":
                image_prompt = generate_image_prompt(story_output, genre, theme, characters)
                image_data = generate_image_pollinations(image_prompt)
                caption = "✨ Generated with Pollinations AI (Free)"
                
            elif image_provider == "Picsum Photos (Stock)":
                image_data = generate_picsum_image()
                caption = "📸 Stock photo from Picsum (Free)"
                
            elif image_provider == "Lorem Picsum (Abstract)":
                image_data = generate_abstract_image()
                caption = "🔮 Abstract image from Picsum (Free)"
            
            # Display image first
            if image_data:
                st.subheader("🖼️ Your Story's Vision")
                try:
                    image = Image.open(image_data)
                    st.image(image, caption=caption, use_container_width=True)
                    
                    # Offer download
                    img_buffer = BytesIO()
                    image.save(img_buffer, format='PNG')
                    st.download_button(
                        label="💾 Save Image",
                        data=img_buffer.getvalue(),
                        file_name=f"magicnarrator_{genre.lower()}_image.png",
                        mime="image/png"
                    )
                except Exception as e:
                    st.error(f"Error displaying image: {str(e)}")
            else:
                st.warning("Could not generate image. Try again or select a different provider.")

    # Display story after image
    st.subheader("📚 Your Magical Tale")
    st.write(story_output)
    
    # Add a save story option
    st.download_button(
        label="💾 Save Story",
        data=story_output,
        file_name=f"magicnarrator_{genre.lower()}_story.txt",
        mime="text/plain"
    )

# Information and tips section
with st.expander("💡 Free Image Generation Tips"):
    st.markdown("""
    ### Free Options Available:
    
    **🎨 Pollinations AI**
    - ✅ AI-generated images based on your story
    - ✅ No API key required
    - ⚠️ Has rate limits (wait if you get errors)
    - ⚠️ Quality varies
    
    **📸 Picsum Photos**
    - ✅ High-quality stock photos
    - ✅ Always works, no limits
    - ⚠️ Not story-specific
    
    **🔮 Abstract Images**
    - ✅ Unique geometric patterns
    - ✅ Generated based on your theme
    - ✅ Always available
    
    ### Tips for Better Results:
    - Try different providers if one fails
    - Pollinations works best with simple, clear descriptions
    - Be patient - free services can be slower
    - Save images you like using the download button
    """)

with st.expander("🚀 Want Better Image Quality?"):
    st.markdown("""
    ### Upgrade Options (When You're Ready):
    
    **For Learning/Practice:**
    - Hugging Face (many free models)
    - Replicate (small free tier)
    - Google Colab (run models yourself)
    
    **For Production:**
    - DALL-E 2/3 (OpenAI) - $0.02-0.04 per image
    - Midjourney - $10/month
    - Stability AI - $0.01 per image
    
    **Free Alternatives to Explore:**
    - Bing Image Creator (limited daily uses)
    - Google's ImageFX (waitlist)
    - Adobe Firefly (limited free tier)
    """)

# Footer
st.markdown("---")
st.markdown("🪄 **MagicNarrator** | *Where stories come alive with AI magic* | Built with ❤️ for storytellers")