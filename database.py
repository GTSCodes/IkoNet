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

    def check_columns(self, properties, n):
        if len(properties) != n:
            return False
        return True

    def choose_properties(self, name):
        if name == "artwork":
            return ["title", "artist", "date", "image_path", "rights"]
        elif name == "events":
            return ["theme", "event", "description", "characters"]

    def create_artwork(self, dataframe):
        properties = dataframe.columns
        if not(self.check_columns(properties, 5)):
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

        self.rename_table(dataframe, name="artwork")

    def create_events(self, dataframe):
        properties = dataframe.columns
        if not(self.check_columns(properties, 4)):
            raise ValueError("Columns are not equal amounts.")
        self.cursor.execute(f"""CREATE TABLE IF NOT EXISTS events(
                    eventID INTEGER PRIMARY KEY,
                    "{properties[0]}" TEXT,
                    "{properties[1]}" TEXT,
                    "{properties[2]}" TEXT,
                    "{properties[3]}" TEXT
                    )
                """)

        self.conn.commit()

        dataframe.to_sql('events', self.conn, if_exists='append', index=False)

        self.rename_table(dataframe, name="events")

    def create_artwork_events(self):
        self.cursor.execute(f"""CREATE TABLE IF NOT EXISTS artwork_events(
                    artworkID INTEGER,
                    eventID INTEGER,
                    confidence FLOAT,
                    PRIMARY KEY (artworkID, eventID),
                    FOREIGN KEY (artworkID) REFERENCES artwork (artworkID)
                        ON DELETE CASCADE
                        ON UPDATE CASCADE,
                    FOREIGN KEY (eventID) REFERENCES events (eventID)
                        ON DELETE CASCADE
                        ON UPDATE CASCADE
                    );  
                """)

        self.conn.commit()
        
    def rename_table(self, dataframe, name, rename_columns=None):
        properties = dataframe.columns
        if rename_columns != None:
            properties = [col if col in rename_columns else None for col in properties]
        desired_properties = self.choose_properties(name)

        for index, col in enumerate(properties):
            if col != desired_properties[index]:
                self.cursor.execute(f"ALTER TABLE {name} RENAME {col} to {desired_properties[index]}")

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

        
                