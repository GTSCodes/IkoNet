from PIL import Image
import pandas as pd
from io import BytesIO      # In memory bytes buffer

class CleanDataset():
    """
    The ETL (Extract, Transform, Load) pipeline. Loads dataset and cleans it to fit the desired table (artwork or reference)
    """
    def __init__(self, desired_table, column_names=None):
        if desired_table != None: desired_table.lower()
        self.desired_table = desired_table      # The Table the user wishes to get [Artwork or Reference]
        self.column_names = column_names    # Column names of current dataset

    def load_dataset(self, dataset_path):
        return pd.read_csv(dataset_path)

    def clean_dataframe(self, df):
        table = self.desired_table
        properties = self.column_names
        if table is None:
            return "Enter the table name you wish to clean into"
        elif properties is None:
            return "Enter the properties that correspond to the desired table"
        return df[properties]

        