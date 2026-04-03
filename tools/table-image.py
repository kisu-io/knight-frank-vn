#!/usr/bin/env python3
"""
table-image: Convert data tables to professional dark-theme PNG images
Usage: echo '{"headers": [...], "rows": [...]}' | table-image > output.png
       or: table-image --data '{"headers": [...], "rows": [...]}' -o output.png
"""

import json
import sys
import base64
from PIL import Image, ImageDraw, ImageFont
import io

def create_table_image(data, dark_theme=True):
    """Create a table image from JSON data"""
    headers = data.get('headers', [])
    rows = data.get('rows', [])
    title = data.get('title', '')
    
    # Colors
    if dark_theme:
        bg_color = '#1a1a2e'
        header_bg = '#2d2d44'
        text_color = '#ffffff'
        border_color = '#3d3d5c'
        alt_row = '#222233'
    else:
        bg_color = '#ffffff'
        header_bg = '#f0f0f0'
        text_color = '#000000'
        border_color = '#cccccc'
        alt_row = '#f8f8f8'
    
    # Calculate dimensions
    cell_padding = 15
    row_height = 40
    header_height = 50
    
    # Use default font
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
        header_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 13)
    except:
        font = ImageFont.load_default()
        header_font = font
    
    # Calculate column widths
    col_widths = []
    for i, header in enumerate(headers):
        max_width = font.getlength(str(header))
        for row in rows:
            if i < len(row):
                cell_width = font.getlength(str(row[i]))
                max_width = max(max_width, cell_width)
        col_widths.append(int(max_width) + cell_padding * 2)
    
    total_width = sum(col_widths) + (len(headers) + 1) * 2  # borders
    total_height = header_height + len(rows) * row_height + 40  # title space
    if title:
        total_height += 40
    
    # Create image
    img = Image.new('RGB', (total_width, total_height), bg_color)
    draw = ImageDraw.Draw(img)
    
    y = 20
    
    # Draw title
    if title:
        draw.text((total_width // 2, y), title, fill=text_color, font=header_font, anchor='mm')
        y += 40
    
    # Draw header
    x = 2
    for i, header in enumerate(headers):
        draw.rectangle([x, y, x + col_widths[i], y + header_height], fill=header_bg, outline=border_color)
        draw.text((x + col_widths[i] // 2, y + header_height // 2), str(header), 
                  fill=text_color, font=header_font, anchor='mm')
        x += col_widths[i]
    
    y += header_height
    
    # Draw rows
    for row_idx, row in enumerate(rows):
        x = 2
        row_bg = alt_row if row_idx % 2 else bg_color
        for i, cell in enumerate(row):
            if i < len(col_widths):
                draw.rectangle([x, y, x + col_widths[i], y + row_height], 
                             fill=row_bg, outline=border_color)
                draw.text((x + col_widths[i] // 2, y + row_height // 2), str(cell), 
                          fill=text_color, font=font, anchor='mm')
                x += col_widths[i]
        y += row_height
    
    return img

def main():
    # Read JSON from stdin or argument
    if len(sys.argv) > 1 and sys.argv[1] == '--data':
        data = json.loads(sys.argv[2])
    else:
        data = json.load(sys.stdin)
    
    img = create_table_image(data)
    
    # Output as base64 or save to file
    if '-o' in sys.argv:
        idx = sys.argv.index('-o')
        output_path = sys.argv[idx + 1]
        img.save(output_path)
        print(f"Saved to {output_path}")
    else:
        # Output base64 to stdout
        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        img_base64 = base64.b64encode(buffer.getvalue()).decode()
        print(f"data:image/png;base64,{img_base64}")

if __name__ == '__main__':
    main()