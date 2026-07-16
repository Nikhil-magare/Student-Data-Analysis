import pandas as pd
import os


class DataLoader:

    def __init__(self, file_path):
        self.file_path = file_path

#load File
    def load_data(self):

        if not os.path.exists(self.file_path):
            raise FileNotFoundError(
                f"Dataset not found : {self.file_path}"
            )

        extension = self.file_path.split(".")[-1].lower()

        if extension == "csv":
            df = pd.read_csv(self.file_path)

        elif extension in ["xlsx", "xls"]:
            df = pd.read_excel(self.file_path)

        else:
            raise Exception("Unsupported File Format")

        print("Dataset Loaded Successfully")
        print("=" * 50)

        return df

    @staticmethod
    def dataset_info(df):

        print("\nDataset Shape")
        print(df.shape)

        print("\nColumn Names")
        print(df.columns.tolist())

        print("\nData Types")
        print(df.dtypes)

        print("\nFirst Five Records")
        print(df.head())

        print("\nLast Five Records")
        print(df.tail())

        print("\nSummary Statistics")
        print(df.describe(include="all"))