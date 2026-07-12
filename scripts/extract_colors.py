import os
import sys
import json
from PIL import Image

def get_dominant_colors(image_path, num_colors=6):
    try:
        img = Image.open(image_path)
        img = img.convert('RGB')
        # Resize to speed up and smooth out details
        img = img.resize((150, 150), Image.Resampling.LANCZOS)
        
        # Quantize the image to simplify colors
        quantized = img.quantize(colors=num_colors + 4, method=Image.Quantize.MAXCOVERAGE)
        palette = quantized.getpalette()
        
        # Get color counts
        color_counts = quantized.getcolors(150 * 150)
        if not color_counts:
            return []
            
        # Map back to RGB colors with their counts
        rgb_colors = []
        for count, idx in color_counts:
            r = palette[idx * 3]
            g = palette[idx * 3 + 1]
            b = palette[idx * 3 + 2]
            rgb_colors.append((count, (r, g, b)))
            
        # Sort by count descending
        rgb_colors.sort(reverse=True, key=lambda x: x[0])
        
        # Convert to hex strings and filter duplicates or very close colors
        hex_colors = []
        for count, rgb in rgb_colors:
            hex_str = '#{:02x}{:02x}{:02x}'.format(*rgb)
            # Avoid too close colors (simple Euclidean distance check)
            if not any(color_distance(rgb, hex_to_rgb(existing)) < 30 for existing in hex_colors):
                hex_colors.append(hex_str)
                if len(hex_colors) >= num_colors:
                    break
        return hex_colors
    except Exception as e:
        print(f"Error processing {image_path}: {e}", file=sys.stderr)
        return []

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def color_distance(c1, c2):
    return ((c1[0] - c2[0])**2 + (c1[1] - c2[1])**2 + (c1[2] - c2[2])**2)**0.5

def rgb_to_hsl(r, g, b):
    r /= 255.0
    g /= 255.0
    b /= 255.0
    max_c = max(r, g, b)
    min_c = min(r, g, b)
    diff = max_c - min_c
    h = 0.0
    if diff == 0:
        h = 0.0
    elif max_c == r:
        h = (60 * ((g - b) / diff) + 360) % 360
    elif max_c == g:
        h = (60 * ((b - r) / diff) + 120) % 360
    elif max_c == b:
        h = (60 * ((r - g) / diff) + 240) % 360
    l = (max_c + min_c) / 2.0
    s = 0.0
    if diff != 0:
        s = diff / (1.0 - abs(2.0 * l - 1.0))
    return h, s * 100, l * 100

def get_color_properties(hex_str):
    rgb = hex_to_rgb(hex_str)
    h, s, l = rgb_to_hsl(*rgb)
    
    # Determine if light, dark, neutral, or vibrant
    is_dark = l < 40
    is_light = l > 85
    is_neutral = s < 15
    is_vibrant = s > 50 and (30 <= l <= 75)
    
    return {
        "hex": hex_str,
        "hsl": [round(h), round(s), round(l)],
        "is_dark": is_dark,
        "is_light": is_light,
        "is_vibrant": is_vibrant,
        "is_neutral": is_neutral
    }

def analyze_folder(folder_path, output_json=None):
    if not os.path.isdir(folder_path):
        print(f"Error: {folder_path} is not a directory", file=sys.stderr)
        return None
        
    supported_extensions = ('.png', '.jpg', '.jpeg', '.webp')
    image_paths = [
        os.path.join(folder_path, f) for f in os.listdir(folder_path)
        if f.lower().endswith(supported_extensions)
    ]
    
    if not image_paths:
        print(f"No screenshots found in {folder_path}", file=sys.stderr)
        return {
            "colors": [],
            "palette": {
                "background": "#0f172a",
                "cardBackground": "#1e293b",
                "primary": "#3b82f6",
                "accent": "#10b981",
                "text": "#f8fafc"
            }
        }
        
    print(f"Found {len(image_paths)} images. Analyzing brand colors...", file=sys.stderr)
    
    all_colors = []
    for path in image_paths:
        colors = get_dominant_colors(path, num_colors=4)
        all_colors.extend(colors)
        
    # Find unique dominant colors across all images
    unique_colors = []
    for c in all_colors:
        rgb = hex_to_rgb(c)
        if not any(color_distance(rgb, hex_to_rgb(existing)) < 25 for existing in unique_colors):
            unique_colors.append(c)
            
    # Classify colors to build a palette
    classified = [get_color_properties(c) for c in unique_colors]
    
    # Default fallback palette
    palette = {
        "background": "#0f172a",
        "cardBackground": "#1e293b",
        "primary": "#3b82f6",
        "accent": "#f43f5e",
        "text": "#ffffff"
    }
    
    # Try to extract the best matching roles
    vibrants = [c for c in classified if c["is_vibrant"]]
    darks = [c for c in classified if c["is_dark"]]
    lights = [c for c in classified if c["is_light"]]
    neutrals = [c for c in classified if c["is_neutral"]]
    
    if vibrants:
        palette["primary"] = vibrants[0]["hex"]
        if len(vibrants) > 1:
            palette["accent"] = vibrants[1]["hex"]
        elif lights:
            palette["accent"] = lights[0]["hex"]
    elif classified:
        palette["primary"] = classified[0]["hex"]
        if len(classified) > 1:
            palette["accent"] = classified[1]["hex"]
            
    if darks:
        palette["background"] = darks[0]["hex"]
        # Generate card background slightly lighter
        rgb = hex_to_rgb(darks[0]["hex"])
        card_rgb = (min(rgb[0]+15, 255), min(rgb[1]+15, 255), min(rgb[2]+20, 255))
        palette["cardBackground"] = '#{:02x}{:02x}{:02x}'.format(*card_rgb)
    elif lights:
        # If light brand, invert defaults
        palette["background"] = "#f8fafc"
        palette["cardBackground"] = "#ffffff"
        palette["text"] = "#0f172a"
        
    result = {
        "detected_colors": unique_colors,
        "classified": classified,
        "palette": palette,
        "screenshots_count": len(image_paths)
    }
    
    if output_json:
        with open(output_json, 'w') as f:
            json.dump(result, f, indent=2)
            
    return result

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 extract_colors.py <folder_path> [output_json_path]")
        sys.exit(1)
        
    folder = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else None
    res = analyze_folder(folder, out)
    print(json.dumps(res, indent=2))
