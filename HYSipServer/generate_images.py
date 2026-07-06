from PIL import Image, ImageDraw, ImageFont
import os

def create_poster():
    # Create a new image
    width, height = 1200, 800
    image = Image.new('RGB', (width, height), color='#1a3c6e')
    draw = ImageDraw.Draw(image)
    
    # Try to use a better font, fallback to default
    try:
        title_font = ImageFont.truetype("arial.ttf", 48)
        subtitle_font = ImageFont.truetype("arial.ttf", 24)
        body_font = ImageFont.truetype("arial.ttf", 18)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        body_font = ImageFont.load_default()
    
    # Draw header
    draw.rectangle([0, 0, width, 120], fill='#2a5a9e')
    
    # Draw title
    title = "HYVOICE SIP SIGNALING GATEWAY"
    title_bbox = draw.textbbox((0, 0), title, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    draw.text(((width - title_width) // 2, 40), title, fill='white', font=title_font)
    
    # Draw subtitle
    subtitle = "Professional Video Surveillance Platform Solution"
    subtitle_bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
    subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
    draw.text(((width - subtitle_width) // 2, 90), subtitle, fill='#a0c4ff', font=subtitle_font)
    
    # Draw feature boxes
    box_width, box_height = 350, 200
    left_box_x = 100
    right_box_x = width - 100 - box_width
    box_y = 180
    
    # Left feature box
    draw.rectangle([left_box_x, box_y, left_box_x + box_width, box_y + box_height], 
                   fill='#ffffff', outline='#1a3c6e', width=2)
    draw.text((left_box_x + 20, box_y + 20), "KEY FEATURES", fill='#1a3c6e', font=body_font)
    
    features = [
        "✓ Full GB/T 28181 Protocol",
        "✓ Multi-Vendor Integration", 
        "✓ High-Performance Media",
        "✓ Enterprise Security",
        "✓ Scalable Architecture"
    ]
    
    for i, feature in enumerate(features):
        draw.text((left_box_x + 30, box_y + 60 + i*25), feature, fill='#333333', font=body_font)
    
    # Right stats box
    stats_box_y = box_y + box_height + 30
    draw.rectangle([left_box_x, stats_box_y, left_box_x + box_width, stats_box_y + 150], 
                   fill='#2a5a9e')
    draw.text((left_box_x + 20, stats_box_y + 20), "PERFORMANCE", fill='white', font=body_font)
    
    stats = [
        ("20,000+", "Devices"),
        ("<1 Sec", "Response"),
        ("99.9%", "Uptime"),
        ("Multi-", "Stream")
    ]
    
    for i, (number, label) in enumerate(stats):
        col = i % 2
        row = i // 2
        x_pos = left_box_x + 30 + col * 150
        y_pos = stats_box_y + 60 + row * 40
        draw.text((x_pos, y_pos), number, fill='white', font=body_font)
        draw.text((x_pos, y_pos + 20), label, fill='white', font=body_font)
    
    # Save the image
    image.save('System_Poster.png')
    print("Poster created: System_Poster.png")

def create_feature_cards():
    width, height = 1000, 600
    image = Image.new('RGB', (width, height), color='#f5f5f5')
    draw = ImageDraw.Draw(image)
    
    try:
        title_font = ImageFont.truetype("arial.ttf", 20)
        body_font = ImageFont.truetype("arial.ttf", 14)
    except:
        title_font = ImageFont.load_default()
        body_font = ImageFont.load_default()
    
    cards = [
        {
            'title': 'PROTOCOL COMPLIANCE',
            'color': '#2196f3',
            'features': ['GB/T 28181 Standard', 'SIP Implementation', 'UDP/TCP Support'],
            'pos': (50, 50)
        },
        {
            'title': 'HIGH PERFORMANCE', 
            'color': '#4caf50',
            'features': ['20,000+ Connections', 'Sub-second Response', 'Multi-stream'],
            'pos': (360, 50)
        },
        {
            'title': 'ENTERPRISE SECURITY',
            'color': '#ff9800', 
            'features': ['Multi-level Auth', 'TLS/SSL Encryption', 'Access Control'],
            'pos': (670, 50)
        }
    ]
    
    for card in cards:
        x, y = card['pos']
        draw.rounded_rectangle([x, y, x + 280, y + 180], radius=15, fill=card['color'])
        draw.text((x + 140, y + 30), card['title'], fill='white', font=title_font, anchor='mm')
        
        for i, feature in enumerate(card['features']):
            draw.text((x + 20, y + 70 + i*30), f"✓ {feature}", fill='white', font=body_font)
    
    image.save('Feature_Cards.png')
    print("Feature cards created: Feature_Cards.png")

if __name__ == "__main__":
    try:
        create_poster()
        create_feature_cards()
        print("All images generated successfully!")
    except Exception as e:
        print(f"Error generating images: {e}")
        print("Please install Pillow: pip install Pillow")