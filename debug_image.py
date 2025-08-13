from PIL import Image, ImageDraw, ImageFont
import random
import datetime
import os

def debug_create_placeholder_image(text, filename):
    """
    Debug version of placeholder image creation
    """
    print(f"🔍 Starting image creation for: {text}")
    print(f"📁 Filename: {filename}")
    
    try:
        # Create image dimensions (Instagram square format)
        width, height = 1080, 1080
        print(f"📐 Dimensions: {width}x{height}")

        # Create gradient background
        img = Image.new('RGB', (width, height), color='#667eea')
        draw = ImageDraw.Draw(img)
        print("✅ Created base image and draw object")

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
        print(f"🎨 Selected gradient: {start_color} -> {end_color}")

        # Draw gradient
        for i in range(0, height, 10):  # Skip lines for faster processing
            # Interpolate between start and end colors
            r = int(start_color[0] + (end_color[0] - start_color[0]) * i / height)
            g = int(start_color[1] + (end_color[1] - start_color[1]) * i / height)
            b = int(start_color[2] + (end_color[2] - start_color[2]) * i / height)
            
            # Draw multiple lines for thickness
            for j in range(10):
                if i + j < height:
                    draw.line([(0, i + j), (width, i + j)], fill=(r, g, b))
        
        print("✅ Drew gradient background")

        # Add fonts
        try:
            title_font = ImageFont.truetype("arial.ttf", 80)
            text_font = ImageFont.truetype("arial.ttf", 50)
            small_font = ImageFont.truetype("arial.ttf", 35)
            print("✅ Loaded custom fonts")
        except Exception as font_error:
            print(f"⚠️ Font loading failed: {font_error}")
            title_font = ImageFont.load_default()
            text_font = ImageFont.load_default()
            small_font = ImageFont.load_default()
            print("✅ Using default fonts")

        # Add brand logo text with shadow effect and better styling
        brand_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
        brand_color = random.choice(brand_colors)
        
        # Shadow
        draw.text((52, 52), "Zomato", font=title_font, fill=(0, 0, 0, 120))
        # Main text with color
        draw.text((50, 50), "Zomato", font=title_font, fill=brand_color)
        print("✅ Added Zomato branding")

        # Add main text
        words = text.split()
        lines = []
        current_line = []

        for word in words:
            current_line.append(word)
            line_text = ' '.join(current_line)
            try:
                bbox = draw.textbbox((0, 0), line_text, font=text_font)
                if bbox[2] > width - 120:  # Leave more margin
                    if len(current_line) > 1:
                        current_line.pop()
                        lines.append(' '.join(current_line))
                        current_line = [word]
                    else:
                        lines.append(word)
                        current_line = []
            except Exception as bbox_error:
                print(f"⚠️ Bbox error: {bbox_error}")
                lines.append(word)
                current_line = []

        if current_line:
            lines.append(' '.join(current_line))
        
        print(f"📝 Text split into {len(lines)} lines: {lines}")

        # Draw text lines
        y_start = height // 2 - (len(lines) * 30) // 2
        for i, line in enumerate(lines[:4]):  # Limit to 4 lines
            try:
                bbox = draw.textbbox((0, 0), line, font=text_font)
                x = (width - bbox[2]) // 2
                # Shadow
                draw.text((x+1, y_start+1), line, font=text_font, fill=(0, 0, 0, 100))
                # Main text
                draw.text((x, y_start), line, font=text_font, fill='white')
                y_start += 60
                print(f"✅ Drew line {i+1}: {line}")
            except Exception as text_error:
                print(f"⚠️ Text drawing error for line '{line}': {text_error}")

        # Add footer
        footer_text = "AI Generated Content"
        try:
            bbox = draw.textbbox((0, 0), footer_text, font=small_font)
            x = (width - bbox[2]) // 2
            draw.text((x, height - 100), footer_text, font=small_font, fill=(255, 255, 255, 200))
            print("✅ Added footer")
        except Exception as footer_error:
            print(f"⚠️ Footer error: {footer_error}")

        # Save image
        os.makedirs('static/images', exist_ok=True)
        image_path = f'static/images/{filename}'
        
        print(f"💾 Saving to: {image_path}")
        img.save(image_path, 'PNG', quality=95)
        
        # Verify file was created
        if os.path.exists(image_path):
            file_size = os.path.getsize(image_path)
            print(f"✅ Image saved successfully! Size: {file_size} bytes")
            return f'/static/images/{filename}'
        else:
            print("❌ File was not created!")
            return None

    except Exception as e:
        print(f"❌ Error creating image: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    print("🔍 DEBUG: Testing Image Generation")
    print("="*50)
    
    result = debug_create_placeholder_image("POV: You're debugging image generation", "debug_test.png")
    
    if result:
        print(f"🎉 SUCCESS: {result}")
    else:
        print("💥 FAILED: No image created")
