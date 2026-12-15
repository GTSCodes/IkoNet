from data_cleaner import CleanDataset
from database import Dataframe_to_Database
import sqlite3 as sql3
import image_viewer as view
import pandas as pd
from sqlalchemy import create_engine

# artwork_data = CleanDataset(["title","artist_slug","year","image_url","rights_uri"])

# event_data = CleanDataset(["scene_slugs"])

# df = event_data.load_dataset("data/artworks.csv")

# df = event_data.clean_dataframe(df)

## print(df)


# df.to_csv("artw.csv")

# events_database = Dataframe_to_Database()

# events_database.check_open()
# events_database.drop_table("events")
# events_database.drop_table("artwork_events")
# events_database.create_artwork_events()

# events_database.create_events(df)
# events_database.drop_table("artwork_events")

# events_database.create_artwork_events()

# events_database.close_connection()



# events_database.check_open()

db = create_engine("sqlite:///IkoNet.db")
df = pd.read_sql_table("artworks_dataset", db)
length = len(df)
artworkID = [num + 1 for num in range (length)]
df["artworkID"] = artworkID

# # print(df)

n = 107

view.view_image(df, n, name=f"{n}", print_column="scene_slugs")

# conn = sql3.connect("IkoNet.db")

# cursor = conn.cursor()

# cursor.execute("DROP TABLE artworks_dataset_w_pk;")

# df.to_sql("artworks_dataset", conn, if_exists='replace', index=False)
# # event = "judgment"



# conn.close()

# view.save_event_images(df, f"{event}", event_col="scene_slugs", image_col="image_url", folder=f"{event}_Labels")