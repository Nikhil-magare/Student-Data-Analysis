import pandas as pd


class DataCleaner:

    @staticmethod
    def clean(df):

        print("Cleaning Dataset...")
        print("-" * 50)
#Remove duplicate
        duplicate_count = df.duplicated().sum()

        print(f"Duplicate Records Found : {duplicate_count}")

        df = df.drop_duplicates()

        # Check Missing Values

        print("\nMissing Values")

        print(df.isnull().sum())

        # Fill Missing Values

        df.fillna({

            "Student_Name": "Unknown",

            "Subject": "Unknown",

            "Marks": 0,

            "Attendance_Percentage": 0,

            "Semester": 0,

            "Department": "Unknown",

            "Result": "Unknown"

        }, inplace=True)

        # Remove Extra Spaces
        
        df.columns = df.columns.str.strip()

        df["Student_Name"] = df["Student_Name"].str.strip()

        df["Subject"] = df["Subject"].str.strip()

        df["Department"] = df["Department"].str.strip()

        
        # Convert Data Types

        df["Student_ID"] = df["Student_ID"].astype(int)

        df["Marks"] = df["Marks"].astype(int)

        df["Attendance_Percentage"] = df["Attendance_Percentage"].astype(int)

        df["Semester"] = df["Semester"].astype(int)

        
        # Validate Marks
        
        df.loc[df["Marks"] < 0, "Marks"] = 0

        df.loc[df["Marks"] > 100, "Marks"] = 100

        
        # Validate Attendance
        
        df.loc[df["Attendance_Percentage"] < 0,
               "Attendance_Percentage"] = 0

        df.loc[df["Attendance_Percentage"] > 100,
               "Attendance_Percentage"] = 100

        
        # Recalculate Result
        
        df["Result"] = df["Marks"].apply(

            lambda mark: "Pass" if mark >= 35 else "Fail"

        )

        print("\nDataset Cleaned Successfully")

        print(f"Total Records : {len(df)}")

        return df

    @staticmethod
    def save(df, output_path):

        df.to_csv(output_path, index=False)

        print(f"\nClean Dataset Saved To : {output_path}")