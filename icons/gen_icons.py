from PIL import Image, ImageDraw, ImageFont
import os

sizes = [192, 512]
for size in sizes:
    img = Image.new('RGB', (size, size), '#1a1a1a')
    draw = ImageDraw.Draw(img)
    # Draw a simple calendar-like icon
    margin = size // 8
    r = size // 16
    # Background rounded rect feel - just solid
    # Draw grid lines representing a planner
    line_color = '#ffffff'
    accent = '#5DCAA5'
    lw = max(2, size // 64)
    # Header bar
    draw.rectangle([margin, margin, size-margin, margin + size//6], fill=accent)
    # Lines
    for i in range(3):
        y = margin + size//6 + (i+1)*(size - margin*2 - size//6)//4
        draw.rectangle([margin, y-lw, size-margin, y+lw], fill='#444444')
    # Dots on lines
    for i in range(3):
        y = margin + size//6 + (i+1)*(size - margin*2 - size//6)//4
        x = margin + size//10
        draw.ellipse([x-lw*3, y-lw*3, x+lw*3, y+lw*3], fill=accent)
    img.save(f'/home/claude/routine-planner/icons/icon-{size}.png')
    print(f"Created icon-{size}.png")
