from PIL import Image
import pandas as pd
import urllib.request
from io import BytesIO      # In memory bytes buffer


#all_images_url = artworks["image_url"]

# img_url = artworks.at[46, "image_url"]

# img_req = urllib.request.Request(
#     img_url, 
#     headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
# )

# with urllib.request.urlopen(img_req) as response:
#     img_bytes = response.read()

# img = Image.open(BytesIO(img_bytes))

# img.show()