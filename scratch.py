import pandas as pd
from data_cleaner import CleanDataset

data = CleanDataset("ArtwoRk", ["title","artist_slug","year","image_url","rights_uri"])

df = data.load_dataset("data/artworks.csv")

df = data.clean_dataframe(df)

df.to_csv("artw.csv")