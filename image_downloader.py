from PIL import Image
import pandas as pd
import urllib.request, urllib.error
from io import BytesIO      # In memory bytes buffer
from pathlib import Path

def download_all_locally(df, img_url_col_name):
    img_url_col = df[img_url_col_name]
    length = len(img_url_col)
    for index, img_url in enumerate(img_url_col):
        print(index, img_url)