import os
from PIL import Image, ImageEnhance, ImageOps, ImageDraw

# Configuration
ASSETS_DIR = "assets"
OUTPUT_DIR = "output"

def load_brand_asset(filename):
    path = os.path.join(ASSETS_DIR, filename)
    return Image.open(path).convert("RGBA") if os.path.exists(path) else None

def process_image(input_path, output_path, title_text="THE GROWTH ARCHITECT"):
    # Load base image
    img = Image.open(input_path).convert("RGBA")
    
    # 1. Forensic Noir Filter (High Contrast + B&W)
    base_img = img.convert("L")
    enhancer = ImageEnhance.Contrast(base_img)
    base_img = enhancer.enhance(2.0).convert("RGBA")
    
    # 2. Compositing Assets (Grid, Grain, Logo)
    for asset_name in ["grid.png", "grain.png", "logo.png"]:
        asset = load_brand_asset(asset_name)
        if asset:
            # Resize asset to match base image if necessary
            asset = asset.resize(base_img.size)
            base_img = Image.alpha_composite(base_img, asset)
    
    # 3. Add Text Overlay
    draw = ImageDraw.Draw(base_img)
    # Note: Replace with actual path to a heavy sans-serif font
    # font = ImageFont.truetype("arial.ttf", 40)
    draw.text((50, 50), title_text, fill=(255, 0, 0)) # Red accent
    
    # Save as RGB
    final_img = base_img.convert("RGB")
    final_img.save(output_path, "JPEG", quality=90)
    print(f"Processed: {output_path}")

if __name__ == "__main__":
    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)
    print("Engine ready. Ensure assets/grid.png, assets/grain.png, assets/logo.png exist.")
    # Example:
    # process_image("assets/raw_portrait.jpg", "output/processed_portrait.jpg")
