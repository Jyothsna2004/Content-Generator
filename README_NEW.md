# 🚀 AI Social Media Content Generator

**Automated social media content generation using real trending topics, OpenAI, and SDXL image generation.**

## ✨ Features

- 🔍 **Real Trending Topics** - Scrapes Reddit for current trends
- 🤖 **OpenAI Integration** - Generates perfect prompts for image generation
- 🎨 **Professional Images** - SDXL image generation via Colab/Replicate
- 📱 **Social Media Ready** - Instagram/Twitter optimized content
- 🍕 **Brand Focused** - Converts any trend to Zomato-relevant content
- ⚡ **Automatic Integration** - No manual downloads or file copying

## 🎯 How It Works

### 3-Step Pipeline:
1. **Google Search** → Gets real trending topics from Reddit
2. **OpenAI** → Generates perfect SDXL prompts for the trending topics
3. **Colab/SDXL** → Creates professional images automatically

### Example:
- **Trending Topic:** "Birthday party planning stress"
- **Converted:** "POV: Birthday party planning stress but you're ordering food delivery"
- **OpenAI Prompt:** "Professional Zomato social media post featuring birthday party theme with food delivery elements..."
- **Result:** Professional SDXL image with Zomato branding

## 🚀 Quick Start

### Option 1: Local Generation (Basic)
```bash
# Clone repository
git clone https://github.com/Jyothsna2004/Content-Generator.git
cd Content-Generator

# Install dependencies
pip install flask requests beautifulsoup4 pillow

# Run the app
python app_simple.py

# Open browser
http://localhost:5000
```

### Option 2: Professional SDXL (Colab Integration)
1. **Setup Colab API:**
   - Copy `colab_simple_api.py` to Google Colab
   - Add your API keys (OpenAI, Replicate)
   - Run and get ngrok URL

2. **Connect VS Code:**
   ```python
   # In app_simple.py, add your Colab URL:
   COLAB_API_URL = "https://your-ngrok-url.ngrok.io"
   ```

3. **Generate Professional Content:**
   - Click "Generate Content"
   - Wait 30-60 seconds
   - Get professional SDXL images automatically!

## 📁 Project Structure

```
Content-Generator/
├── app_simple.py              # Main Flask application
├── colab_simple_api.py        # Colab API server (recommended)
├── colab_api_server.py        # Original Colab server
├── shared_config.py           # Shared configuration
├── direct_integration_app.py  # Direct integration version
├── templates/
│   └── index.html            # Web interface
├── static/
│   ├── images/               # Generated images folder
│   └── style.css            # Styling
├── COLAB_AUTO_SETUP.md       # Detailed setup instructions
├── DIRECT_SETUP.md           # Direct integration guide
└── README.md                 # This file
```

## 🔧 Configuration

### API Keys (Optional for better quality):
```python
# In app_simple.py or colab files:
OPENAI_API_KEY = "sk-your-openai-key"      # For better prompts
REPLICATE_API_KEY = "r8_your-replicate-key" # For professional SDXL
COLAB_API_URL = "https://your-ngrok-url"    # For Colab integration
```

## 🎨 Image Generation Options

### 1. **Colab SDXL** (Best Quality)
- Professional SDXL model
- OpenAI-optimized prompts
- Commercial quality results
- Requires Colab setup

### 2. **Replicate API** (Good Quality)
- Cloud SDXL generation
- ~$0.01 per image
- Fast and reliable
- No local setup needed

### 3. **Enhanced Fallback** (Always Works)
- Professional-looking graphics
- Zomato branding
- Instant generation
- No API keys needed

## 📱 Generated Content Examples

### Instagram Post:
```
Caption: "Current vibe: Birthday party planning stress ✨ But honestly, we're just here living our best life with good food! What's your current mood meal? Drop it below! 👇"

Hashtags: #ZomatoLife #FoodieVibes #TrendingNow #FoodFirst

Image: Professional SDXL-generated social media post with Zomato branding
```

### Twitter/X Post:
```
Caption: "POV: Birthday party planning stress but you're ordering food delivery 🍕 Sometimes the best solution is just good food delivered to your door."

Hashtags: #ZomatoMoment #FoodSolution #ComfortFood
```

## 🔄 Workflow

1. **User clicks "Generate Content"**
2. **System scrapes Reddit** for trending topics
3. **Converts to Zomato-relevant** content
4. **Calls OpenAI** for perfect image prompts
5. **Generates professional images** via Colab/Replicate
6. **Returns complete social media post** with image and captions

## 🛠️ Technical Details

### Backend:
- **Flask** - Web framework
- **BeautifulSoup** - Web scraping
- **OpenAI API** - Prompt generation
- **PIL/Pillow** - Image processing

### AI/ML:
- **SDXL** - Professional image generation
- **GPT-3.5-turbo** - Content optimization
- **Reddit API** - Real trending topics

### Deployment:
- **Google Colab** - GPU-powered image generation
- **ngrok** - Colab-to-VS Code integration
- **Replicate** - Cloud SDXL alternative

## 📋 Requirements

```
flask
requests
beautifulsoup4
pillow
openai (optional)
replicate (optional)
```

## 🚀 Advanced Features

- **Real-time trending topics** from Reddit
- **Smart content conversion** to brand-relevant posts
- **Multiple image generation methods** with fallbacks
- **Automatic file management** - no manual downloads
- **Professional SDXL integration** via Colab API
- **Social media optimization** for Instagram/Twitter

## 🎯 Use Cases

- **Social Media Managers** - Automated content creation
- **Marketing Teams** - Trend-based campaigns
- **Content Creators** - Quick professional posts
- **Brands** - Consistent social media presence
- **Agencies** - Scalable content generation

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **OpenAI** for GPT-3.5-turbo
- **Stability AI** for SDXL
- **Reddit** for trending topics data
- **Replicate** for cloud AI infrastructure
- **Google Colab** for free GPU access

---

**Made with ❤️ for automated social media content generation**
