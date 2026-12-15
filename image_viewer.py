from PIL import Image
import pandas as pd
import urllib.request
from io import BytesIO      # In memory bytes buffer
from pathlib import Path

def convert(img_url):
    img_req = urllib.request.Request(
            img_url, 
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        )
    
    with urllib.request.urlopen(img_req) as response:
        img_bytes = response.read()

    img = Image.open(BytesIO(img_bytes))

    return img


def view_image(df, n, name=None, print_column=None):
    n -= 1
    img_url = df.at[n, "image_url"]

    img = convert(img_url)

    img.show()

    if print_column != None: print(f"{df.at[n, print_column]} - for row {n}")

    if name != None: img.save(f"{name}.jpg")
    
# all_images_url = artworks["image_url"]

def save_event_images(df, event, event_col='event', image_col='image_path', folder=None):
    img_col = df[df[event_col] == event][image_col]
    #img_col = dataframe_at_event[image_col]
    img_col = img_col.tolist()
    artworkIDs = df[df[event_col] == event]["artworkID"]
    artworkIDs = artworkIDs.tolist()

    repo_root = Path(__file__).resolve().parent
    output_dir = repo_root / folder if folder is not None else repo_root
    output_dir.mkdir(parents=True, exist_ok=True)

    for index, img_url in enumerate(img_col):
        img = convert(img_url)
        
        img.save(output_dir / f"{artworkIDs[index]}.jpg") if folder != None else img.save()

