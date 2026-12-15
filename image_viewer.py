from PIL import Image
import pandas as pd
import urllib.request
from io import BytesIO      # In memory bytes buffer


def view_image(df, n, name=None, print_column=None):
    n -= 1
    img_url = df.at[n, "image_url"]

    img_req = urllib.request.Request(
        img_url, 
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    )

    with urllib.request.urlopen(img_req) as response:
        img_bytes = response.read()

    img = Image.open(BytesIO(img_bytes))

    img.show()

    if print_column != None: print(f"{df.at[n, print_column]} - for row {n}")

    if name != None: img.save(f"{name}.jpg")
    
# all_images_url = artworks["image_url"]

