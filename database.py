import sqlite3 as sql3

from sqlalchemy import create_engine

class Dataframe_to_Database():
    """
    Adds the cleaned dataset to the IkoNet database for ML.
    Assumes datframe is already cleaned, if not refer to the database.py script
    """
    def __init__(self):
        self.conn = sql3.connect('IkoNet.db')
        self.cursor = self.conn.cursor()

    def close_connection(self):
        self.conn.close()

    def create_artwork(self, dataframe):
        properties = dataframe.columns
        if len(properties) != 5:
            raise ValueError("Columns are not equal amounts.")
        self.cursor.execute(f"""CREATE TABLE IF NOT EXISTS artwork (
                    artworkID INTEGER PRIMARY KEY,
                    "{properties[0]}" TEXT NOT NULL,
                    "{properties[1]}" TEXT,
                    "{properties[2]}" TEXT,
                    "{properties[3]}" TEXT,
                    "{properties[4]}" TEXT
                    ) 
                """)

        self.conn.commit()

        dataframe.to_sql('artwork', self.conn, if_exists='append', index=False)  

        self.rename_artwork(dataframe)
        
    def rename_artwork(self, dataframe, rename_columns=None):
        properties = dataframe.columns
        artwork_properties = ["title", "artist", "date", "image_path", "rights"]
        if rename_columns != None:
            properties = [col if col in rename_columns else None for col in properties]

        for index, col in enumerate(properties):
            if col != artwork_properties[index]:
                self.cursor.execute(f"ALTER TABLE artwork RENAME {col} to {artwork_properties[index]}")

        self.conn.commit()

    def drop_table(self, name):
        self.cursor.execute(f"DROP TABLE IF EXISTS {name}")
        self.conn.commit()

    def check_open(self):
        try:
            self.conn.execute("SELECT 1")
            print("Connection is open")
        except sql3.ProgrammingError:
            print("Conection check failed")

        
                