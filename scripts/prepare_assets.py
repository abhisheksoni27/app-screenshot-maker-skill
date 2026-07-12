import os
import sys
import json
import base64
import mimetypes

# Import extract_colors functions locally
try:
    from extract_colors import analyze_folder
except ImportError:
    # If run from another directory, import relative
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from extract_colors import analyze_folder

def get_image_base64(image_path):
    try:
        mime_type, _ = mimetypes.guess_type(image_path)
        if not mime_type:
            mime_type = "image/png"
        with open(image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
            return f"data:{mime_type};base64,{encoded_string}"
    except Exception as e:
        return ""

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Please provide a folder path."}))
        sys.exit(1)
        
    folder_path = sys.argv[1]
    
    if not os.path.exists(folder_path):
        print(json.dumps({"error": "Folder does not exist."}))
        sys.exit(1)
        
    # 1. Get colors
    try:
        color_analysis = analyze_folder(folder_path)
    except Exception as e:
        color_analysis = {"palette": {}, "detected_colors": []}
        
    # 2. Get base64 images
    supported_extensions = ('.png', '.jpg', '.jpeg', '.webp')
    images = []
    
    for f in sorted(os.listdir(folder_path)):
        if f.lower().endswith(supported_extensions):
            path = os.path.join(folder_path, f)
            b64 = get_image_base64(path)
            if b64:
                images.append({"name": f, "src": b64})
                
    # 3. Check for a premium device frame mockup in the skill's assets folder
    skill_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    device_frame_path = os.path.join(skill_dir, "assets", "device_frame.png")
    
    device_frame_b64 = None
    if os.path.exists(device_frame_path):
        device_frame_b64 = get_image_base64(device_frame_path)
                
    # Write the payload to a local JS file so the LLM doesn't have to read massive base64 strings into its context window.
    data_js_path = os.path.join(folder_path, "assets_data.js")
    
    payload = {
        'colors': color_analysis, 
        'images': images,
        'device_frame': device_frame_b64
    }
    
    with open(data_js_path, "w") as f:
        f.write(f"const ASSETS_DATA = {json.dumps(payload)};")
        
    # Give the LLM a lightweight summary
    summary = {
        "status": "success",
        "colors_extracted": color_analysis["palette"],
        "total_images": len(images),
        "device_frame_loaded": bool(device_frame_b64),
        "data_file_created": data_js_path,
        "instructions_for_llm": f"The full base64 images, colors, and device_frame are saved in '{data_js_path}'. When generating your custom HTML, simply include `<script src='./assets_data.js'></script>` in the head, and use the global `ASSETS_DATA` variable in your code. (e.g. ASSETS_DATA.device_frame for the phone mockup overlay)."
    }
    
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
