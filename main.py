from PIL import Image
import pandas as pd
import urllib.request
from io import BytesIO      # In memory bytes buffer

import sqlite3 as sql3

from sqlalchemy import create_engine

artworks = pd.read_csv("data/artworks.csv")

artworks_cleaned = artworks[["title", "artist_name", "year", "image_url", "rights_uri"]]

#all_images_url = artworks["image_url"]

# img_url = artworks.at[46, "image_url"]

# img_req = urllib.request.Request(
#     img_url, 
#     headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
# )

# with urllib.request.urlopen(img_req) as response:
#     img_bytes = response.read()

# img = Image.open(BytesIO(img_bytes))

#img.show()

conn = sql3.connect('IkoNet.db')
cursor = conn.cursor()

# cursor.execute("DROP TABLE IF EXISTS artwork")

cursor.execute("""CREATE TABLE IF NOT EXISTS artwork (
                    artworkID INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    artist_name TEXT,
                    year TEXT,
                    image_url TEXT,
                    rights_uri TEXT
                    ) 
                """)

# cursor.execute("ALTER TABLE artwork RENAME artist_name to artist")
# cursor.execute("ALTER TABLE artwork RENAME year to date")
# cursor.execute("ALTER TABLE artwork RENAME rights_uri to rights")

conn.commit()     # To save

# artworks_cleaned.to_sql('artwork', conn, if_exists='append', index=False)





conn.close()

