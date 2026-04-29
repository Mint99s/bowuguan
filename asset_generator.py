import os
from PIL import Image, ImageDraw, ImageFont
from config import *

def ensure_assets_dir():
    if not os.path.exists(ASSETS_DIR):
        os.makedirs(ASSETS_DIR)

def generate_player_sprite(color, filename, size=(32, 32)):
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    center_x = size[0] // 2
    center_y = size[1] // 2
    
    draw.ellipse([center_x - 10, center_y - 12, center_x + 10, center_y + 2], 
                 fill=color, outline=BLACK)
    
    draw.rectangle([center_x - 8, center_y - 2, center_x + 8, center_y + 12], 
                   fill=color, outline=BLACK)
    
    eye_color = WHITE if sum(color) < 400 else BLACK
    draw.ellipse([center_x - 6, center_y - 8, center_x - 3, center_y - 5], 
                 fill=eye_color)
    draw.ellipse([center_x + 3, center_y - 8, center_x + 6, center_y - 5], 
                 fill=eye_color)
    
    draw.rectangle([center_x - 10, center_y - 3, center_x + 10, center_y + 3], 
                   fill=DARK_GRAY, outline=BLACK)
    
    img.save(filename)
    print(f"Generated: {filename}")

def generate_guard_sprite(filename, size=(32, 32)):
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    center_x = size[0] // 2
    center_y = size[1] // 2
    
    draw.rectangle([center_x - 12, center_y - 14, center_x + 12, center_y - 8], 
                   fill=DARK_BLUE, outline=BLACK)
    
    draw.ellipse([center_x - 10, center_y - 10, center_x + 10, center_y + 4], 
                 fill=LIGHT_BROWN, outline=BLACK)
    
    draw.rectangle([center_x - 8, center_y, center_x + 8, center_y + 14], 
                   fill=DARK_BLUE, outline=BLACK)
    
    draw.ellipse([center_x - 6, center_y - 6, center_x - 3, center_y - 3], 
                 fill=BLACK)
    draw.ellipse([center_x + 3, center_y - 6, center_x + 6, center_y - 3], 
                 fill=BLACK)
    
    img.save(filename)
    print(f"Generated: {filename}")

def generate_display_case_sprite(filename, size=(50, 50)):
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    border = 3
    inner_border = 6
    
    draw.rectangle([border, border, size[0] - border, size[1] - border], 
                   fill=GLASS_COLOR, outline=BLACK, width=2)
    
    draw.rectangle([inner_border, inner_border, size[0] - inner_border, size[1] - inner_border], 
                   fill=TRANSPARENT_GLASS, outline=SILVER, width=1)
    
    draw.rectangle([0, size[1] - 8, size[0], size[1]], 
                   fill=DARK_BROWN, outline=BLACK)
    
    img.save(filename)
    print(f"Generated: {filename}")

def generate_gem_sprite(filename, size=(25, 25)):
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    center_x = size[0] // 2
    center_y = size[1] // 2
    
    points = [
        (center_x, center_y - 12),
        (center_x + 10, center_y),
        (center_x, center_y + 12),
        (center_x - 10, center_y)
    ]
    
    draw.polygon(points, fill=PURPLE, outline=BLACK)
    
    highlight_points = [
        (center_x, center_y - 10),
        (center_x + 5, center_y - 2),
        (center_x, center_y + 2)
    ]
    draw.polygon(highlight_points, fill=LIGHT_PURPLE)
    
    img.save(filename)
    print(f"Generated: {filename}")

def generate_wall_sprite(filename, size=(40, 40)):
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 0, size[0], size[1]], fill=DARK_GRAY, outline=BLACK)
    
    brick_height = size[1] // 4
    brick_width = size[0] // 2
    
    for row in range(4):
        offset = brick_width // 2 if row % 2 == 1 else 0
        for col in range(3):
            x = col * brick_width - offset
            y = row * brick_height
            if x < size[0] and x + brick_width > 0:
                draw.rectangle([x, y, x + brick_width, y + brick_height], 
                               outline=MEDIUM_GRAY, width=1)
    
    img.save(filename)
    print(f"Generated: {filename}")

def generate_laser_sprite(filename, size=(4, 100)):
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for i in range(size[1]):
        alpha = int(200 + 55 * (i / size[1]))
        draw.rectangle([0, i, size[0], i + 1], fill=(RED[0], RED[1], RED[2], alpha))
    
    img.save(filename)
    print(f"Generated: {filename}")

def generate_all_assets():
    ensure_assets_dir()
    
    generate_player_sprite(BLUE, PLAYER1_SPRITE)
    generate_player_sprite(RED, PLAYER2_SPRITE)
    
    generate_guard_sprite(GUARD_SPRITE)
    
    generate_display_case_sprite(DISPLAY_CASE_SPRITE)
    
    generate_gem_sprite(GEM_SPRITE)
    
    generate_wall_sprite(MAP_SPRITE)
    
    generate_laser_sprite(LASER_SPRITE)
    
    print("\nAll assets generated successfully!")

if __name__ == "__main__":
    generate_all_assets()
