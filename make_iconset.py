import os
import subprocess
from PIL import Image

def create_iconset(source_img_path, iconset_dir):
    if not os.path.exists(iconset_dir):
        os.makedirs(iconset_dir)
    
    img = Image.open(source_img_path)
    
    # helper for resizing and saving
    def save_icon(size, filename):
        resized_img = img.resize((size, size), Image.Resampling.LANCZOS)
        resized_img.save(os.path.join(iconset_dir, filename))

    # Standard sizes
    save_icon(16, "icon_16x16.png")
    save_icon(32, "icon_16x16@2x.png")
    save_icon(32, "icon_32x32.png")
    save_icon(64, "icon_32x32@2x.png")
    save_icon(128, "icon_128x128.png")
    save_icon(256, "icon_128x128@2x.png")
    save_icon(256, "icon_256x256.png")
    save_icon(512, "icon_256x256@2x.png")
    save_icon(512, "icon_512x512.png")
    save_icon(1024, "icon_512x512@2x.png")

if __name__ == "__main__":
    create_iconset("icon.png", "Incidentes.iconset")
    subprocess.run(["iconutil", "-c", "icns", "Incidentes.iconset"])
    print("Incidentes.icns created.")
