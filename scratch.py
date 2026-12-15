from data_cleaner import CleanDataset
from database import Dataframe_to_Database
import sqlite3 as sql3
import image_viewer as view
import pandas as pd
from sqlalchemy import create_engine


db = create_engine("sqlite:///IkoNet.db")
df = pd.read_sql_table("artworks_dataset", db)
length = len(df)
artworkID = [num + 1 for num in range (length)]
df["artworkID"] = artworkID

artworkIDs = df[df["scene_slugs"] == "ministry"]["artworkID"]

print(artworkIDs.tolist())