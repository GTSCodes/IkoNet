from data_cleaner import CleanDataset
from database import Dataframe_to_Database

data = CleanDataset("ArtwoRk", ["title","artist_slug","year","image_url","rights_uri"])

df = data.load_dataset("data/artworks.csv")

df = data.clean_dataframe(df)

# df.to_csv("artw.csv")

artwork_database = Dataframe_to_Database()

# artwork_database.drop_table("artwork")

artwork_database.create_artwork(df)

artwork_database.check_open()

artwork_database.close_connection()

artwork_database.check_open()