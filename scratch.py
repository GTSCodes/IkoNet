from data_cleaner import CleanDataset
from database import Dataframe_to_Database
import sqlite3 as sql3
import image_viewer as view
import pandas as pd
from sqlalchemy import create_engine
import requests
import io

import image_downloader as dwnl

# db = create_engine("sqlite:///IkoNet.db")
# df = pd.read_sql_table("artworks_dataset", db)
# length = len(df)
# artworkID = [num + 1 for num in range (length)]
# df["artworkID"] = artworkID

# artworkIDs = df[df["scene_slugs"] == "ministry"]["artworkID"]

# print(artworkIDs.tolist())

# url = "https://iiif.micr.io/PznRK/full/max/0/default.jpg"

headers = {"User-Agent": "IkoNet/1.0 (kieron.andrews123@gmail.com)"}

test_url = "https://commons.wikimedia.org/wiki/Special:FilePath/Blake%20ancient%20of%20days.jpg"
# db = create_engine("sqlite:///IkoNet.db")
# df = pd.read_sql_table("artwork", db)
# df = df[0:7]

# dwnl.download_all_locally(df, "image_path")

response = requests.get(test_url, headers=headers)

print("Status Code:", response.status_code)
print("Retry-After Header:", response.headers.get("Retry-After"))
print("All Rate-Limit Headers:", {
    k: v for k, v in response.headers.items() 
    if "retry" in k.lower() or "rate" in k.lower()
})