from data_cleaner import CleanDataset
from database import Dataframe_to_Database

# artwork_data = CleanDataset(["title","artist_slug","year","image_url","rights_uri"])

event_data = CleanDataset(["biblical_themes", "scene_slugs", "medium", "biblical_characters"])

df = event_data.load_dataset("data/artworks.csv")

df = event_data.clean_dataframe(df)

#print(df)

# df.to_csv("artw.csv")

events_database = Dataframe_to_Database()

events_database.check_open()
events_database.drop_table("events")
events_database.drop_table("artwork_events")
events_database.create_artwork_events()

events_database.create_events(df)

events_database.close_connection()

events_database.check_open()
