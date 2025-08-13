from PIL import Image, ImageDraw, ImageFont
import random
import datetime
import os

def create_test_placeholder_image(text, filename):
    """
    Test the improved placeholder image generation
    """
    try:
        # Create image dimensions (Instagram square format)
        width, height = 1080, 1080
        
        # Create beautiful gradient effect (multiple gradient options)
        gradient_styles = [
            # Sunset gradient
            [(255, 94, 77), (255, 154, 0)],
            # Ocean gradient  
            [(64, 224, 208), (70, 130, 180)],
            # Purple gradient
            [(102, 126, 234), (118, 75, 162)],
            # Pink gradient
            [(255, 105, 180), (255, 20, 147)],
            # Green gradient
            [(34, 193, 195), (253, 187, 45)]
        ]
        
        # Select random gradient
        start_color, end_color = random.choice(gradient_styles)
        
        # Create image with gradient
        img = Image.new('RGB', (width, height), color=start_color)
        draw = ImageDraw.Draw(img)
        
        for i in range(height):
            # Interpolate between start and end colors
            r = int(start_color[0] + (end_color[0] - start_color[0]) * i / height)
            g = int(start_color[1] + (end_color[1] - start_color[1]) * i / height)
            b = int(start_color[2] + (end_color[2] - start_color[2]) * i / height)
            draw.line([(0, i), (width, i)], fill=(r, g, b))

        # Add fonts
        try:
            title_font = ImageFont.truetype("arial.ttf", 80)
            text_font = ImageFont.truetype("arial.ttf", 50)
            small_font = ImageFont.truetype("arial.ttf", 35)
        except:
            title_font = ImageFont.load_default()
            text_font = ImageFont.load_default()
            small_font = ImageFont.load_default()

        # Add brand logo text with shadow effect and better styling
        brand_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
        brand_color = random.choice(brand_colors)
        
        # Shadow
        draw.text((52, 52), "Zomato", font=title_font, fill=(0, 0, 0, 120))
        # Main text with color
        draw.text((50, 50), "Zomato", font=title_font, fill=brand_color)

        # Create appealing text overlay
        if len(text) > 50:
            # Extract key phrases for better visual impact
            key_phrases = []
            if "POV:" in text:
                key_phrases.append("POV:")
                remaining_text = text.replace("POV:", "").strip()
            elif "Plot twist:" in text:
                key_phrases.append("Plot twist:")
                remaining_text = text.replace("Plot twist:", "").strip()
            elif "Main character" in text:
                key_phrases.append("Main character")
                remaining_text = text.replace("Main character", "").strip()
            else:
                remaining_text = text
                
            # Split remaining text into manageable chunks
            words = remaining_text.split()
            lines = []
            current_line = []

            for word in words:
                current_line.append(word)
                line_text = ' '.join(current_line)
                bbox = draw.textbbox((0, 0), line_text, font=text_font)
                if bbox[2] > width - 120:  # Leave more margin
                    if len(current_line) > 1:
                        current_line.pop()
                        lines.append(' '.join(current_line))
                        current_line = [word]
                    else:
                        lines.append(word)
                        current_line = []

            if current_line:
                lines.append(' '.join(current_line))
            
            # Draw key phrase prominently if exists
            y_start = height // 2 - (len(lines) * 35) // 2 - 50
            if key_phrases:
                key_phrase = key_phrases[0]
                bbox = draw.textbbox((0, 0), key_phrase, font=title_font)
                x = (width - bbox[2]) // 2
                # Shadow
                draw.text((x+2, y_start+2), key_phrase, font=title_font, fill=(0, 0, 0, 150))
                # Main text
                draw.text((x, y_start), key_phrase, font=title_font, fill='#FF6B6B')
                y_start += 100
            
            # Draw wrapped text with better spacing
            for line in lines[:4]:  # Limit to 4 lines for better readability
                bbox = draw.textbbox((0, 0), line, font=text_font)
                x = (width - bbox[2]) // 2
                # Shadow
                draw.text((x+1, y_start+1), line, font=text_font, fill=(0, 0, 0, 100))
                # Main text
                draw.text((x, y_start), line, font=text_font, fill='white')
                y_start += 60
        else:
            # For shorter text, center it nicely
            bbox = draw.textbbox((0, 0), text, font=text_font)
            x = (width - bbox[2]) // 2
            y = height // 2 - 25
            # Shadow
            draw.text((x+2, y+2), text, font=text_font, fill=(0, 0, 0, 150))
            # Main text
            draw.text((x, y), text, font=text_font, fill='white')

        # Add decorative elements for better visual appeal
        # Add some circles for decoration
        circle_colors = [(255, 255, 255, 50), (255, 255, 255, 30), (255, 255, 255, 70)]
        for i in range(3):
            x_circle = random.randint(50, width - 100)
            y_circle = random.randint(50, height - 150)
            radius = random.randint(20, 50)
            color = random.choice(circle_colors)
            draw.ellipse([x_circle-radius, y_circle-radius, x_circle+radius, y_circle+radius], fill=color)

        # Add footer
        footer_text = "AI Generated Content"
        bbox = draw.textbbox((0, 0), footer_text, font=small_font)
        x = (width - bbox[2]) // 2
        draw.text((x, height - 100), footer_text, font=small_font, fill=(255, 255, 255, 200))

        # Save image
        os.makedirs('static/images', exist_ok=True)
        image_path = f'static/images/{filename}'
        img.save(image_path, 'PNG', quality=95)

        print(f"✅ Beautiful test image created: {filename}")
        return f'/static/images/{filename}'

    except Exception as e:
        print(f"Error creating test image: {e}")
        return None

if __name__ == "__main__":
    print("Testing Improved Image Generation...")
    print("="*50)
    
    # Test with different trending topics
    test_trends = [
        "POV: You're living your best life",
        "Plot twist: it's actually good",
        "Main character energy activated",
        "Weekend energy vs Monday reality",
        "That biryani era was unmatched"
    ]
    
    for i, trend in enumerate(test_trends, 1):
        filename = f"test_image_{i}.png"
        result = create_test_placeholder_image(trend, filename)
        if result:
            print(f"✅ Created: {filename} for trend: {trend}")
        else:
            print(f"❌ Failed: {filename}")
    
    print("\n" + "="*50)
    print("Check the 'static/images/' folder for generated images!")
    print("These are beautiful placeholder images with:")
    print("- Random gradient backgrounds")
    print("- Colorful branding")
    print("- Professional text styling")
    print("- Decorative elements")
    print("- Perfect for social media!")
