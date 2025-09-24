# 🪄 MagicNarrator

*Where stories come alive with AI magic*

MagicNarrator is a free AI-powered storytelling application that generates creative stories and accompanying images. Built with Streamlit and powered by Groq's lightning-fast AI models, it's perfect for writers, educators, and anyone who loves creative storytelling.

![MagicNarrator Demo](story.jpg)

## ✨ Features

- 🎭 **Multiple Genres**: Fantasy, Romance, Horror, Adventure, Sci-Fi, and Poetry
- 🎨 **AI Image Generation**: Multiple free image providers
- 🪄 **Smart Story Creation**: Powered by Groq's Llama 3.1 model
- 💾 **Save & Download**: Export both stories and images
- 🆓 **Completely Free**: No paid APIs required for basic usage
- 📱 **Responsive Design**: Works on desktop and mobile

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- Groq API Key (free from [console.groq.com](https://console.groq.com))

### Installation

1. **Clone or download the project**
   ```bash
   git clone <your-repo-url>
   cd magicnarrator
   ```

2. **Install dependencies**
   ```bash
   pip install streamlit groq python-dotenv pillow requests
   ```

3. **Set up your API key**
   Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Add your logo (optional)**
   Place `story.jpg` in the project root for a custom logo

5. **Run the app**
   ```bash
   streamlit run app.py
   ```

## 🎨 Image Generation Options

### Free Options (No API Key Required)
- **Pollinations AI**: Real AI-generated images based on your story
- **Picsum Photos**: High-quality stock photography
- **Lorem Picsum**: Abstract geometric patterns

### Upgrade Options (When Ready)
- **DALL-E 2/3** (OpenAI): Premium AI art generation
- **Stability AI**: High-quality diffusion models
- **Midjourney**: Professional-grade AI artwork

## 📁 Project Structure

```
magicnarrator/
├── app.py                 # Main Streamlit application
├── story.jpg             # Logo image (optional)
├── .env                  # Environment variables (create this)
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🛠️ Configuration

### Environment Variables
Create a `.env` file with:
```env
# Required
GROQ_API_KEY=your_groq_api_key_here

# Optional (for premium image generation)
OPENAI_API_KEY=your_openai_key_here
STABILITY_API_KEY=your_stability_key_here
```

### Getting API Keys

1. **Groq API Key** (Required & Free)
   - Visit [console.groq.com](https://console.groq.com)
   - Sign up for free account
   - Generate API key

2. **OpenAI API Key** (Optional)
   - Visit [platform.openai.com](https://platform.openai.com)
   - Create account and add billing
   - Generate API key

## 📖 How to Use

1. **Choose Your Settings**
   - Select a genre (Fantasy, Romance, Horror, etc.)
   - Enter a theme (friendship, adventure, magic, etc.)
   - Add characters (comma-separated)
   - Set story length (50-500 words)

2. **Generate Content**
   - Click "✨ Create Magic Story"
   - Watch as your story and image are generated
   - Download both story and image files

3. **Customize**
   - Try different image providers
   - Experiment with themes and characters
   - Adjust story length for different formats

## 🎯 Use Cases

- **Creative Writing**: Generate story ideas and inspiration
- **Education**: Create engaging stories for students
- **Social Media**: Generate content with accompanying visuals
- **Game Development**: Create lore and character backstories
- **Children's Stories**: Generate age-appropriate tales
- **Writing Prompts**: Break through writer's block

## 🔧 Troubleshooting

### Common Issues

**"API Key not found"**
- Check your `.env` file exists in the project root
- Ensure `GROQ_API_KEY=` has your actual key
- Restart the Streamlit app after adding the key

**"Image generation failed"**
- Try a different image provider (Pollinations can be slow)
- Check your internet connection
- Wait a few seconds and try again

**"Module not found"**
- Run `pip install -r requirements.txt`
- Ensure you're using the correct Python environment

### Performance Tips

- **Pollinations AI**: Sometimes has rate limits, try again if it fails
- **Story Length**: Shorter stories (100-200 words) generate faster
- **Theme Clarity**: Simple, clear themes work better for image generation

## 🚀 Advanced Features

### Custom Prompting
The app automatically creates optimized prompts for both story and image generation based on your inputs.

### Batch Generation
While not built-in, you can run the app multiple times with different parameters to create a series of related stories.

### Integration
The modular design makes it easy to integrate into other Python projects or web applications.

## 🤝 Contributing

This is a learning project! Feel free to:
- Report bugs or issues
- Suggest new features
- Add new image providers
- Improve the UI/UX
- Add new story genres

## 📜 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Groq**: For providing fast, free AI text generation
- **Pollinations**: For free AI image generation
- **Streamlit**: For the amazing web app framework
- **Picsum**: For beautiful stock photography

## 📞 Support

Having issues? Here are some resources:
- Check the troubleshooting section above
- Review the [Streamlit documentation](https://docs.streamlit.io)
- Visit [Groq's documentation](https://console.groq.com/docs)

---

*Built with ❤️ for storytellers everywhere*

**MagicNarrator** - *Where stories come alive with AI magic* ✨
