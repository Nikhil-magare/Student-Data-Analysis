import pandas as pd


class DataAnalysis:

    @staticmethod
    def total_students(df):
        return len(df)

    @staticmethod
    def average_marks(df):
        return round(df["Marks"].mean(), 2)

    @staticmethod
    def highest_marks(df):
        return df["Marks"].max()

    @staticmethod
    def lowest_marks(df):
        return df["Marks"].min()

    @staticmethod
    def subject_wise_average(df):
        return (
            df.groupby("Subject")["Marks"]
            .mean()
            .round(2)
            .sort_values(ascending=False)
        )

    @staticmethod
    def department_wise_average(df):
        return (
            df.groupby("Department")["Marks"]
            .mean()
            .round(2)
            .sort_values(ascending=False)
        )

    @staticmethod
    def semester_wise_average(df):
        return (
            df.groupby("Semester")["Marks"]
            .mean()
            .round(2)
            .sort_index()
        )

    @staticmethod
    def pass_fail_count(df):
        return df["Result"].value_counts()

    @staticmethod
    def top_students(df, limit=10):
        return (
            df.sort_values("Marks", ascending=False)
            .head(limit)
        )

    @staticmethod
    def attendance_below_75(df):
        return df[df["Attendance_Percentage"] < 75]

    @staticmethod
    def add_grade(df):

        def grade(mark):

            if mark >= 90:
                return "A+"

            elif mark >= 80:
                return "A"

            elif mark >= 70:
                return "B"

            elif mark >= 60:
                return "C"

            elif mark >= 35:
                return "D"

            else:
                return "Fail"

        df["Grade"] = df["Marks"].apply(grade)

        return df

    @staticmethod
    def save_reports(df):

        subject_avg = DataAnalysis.subject_wise_average(df)
        department_avg = DataAnalysis.department_wise_average(df)
        semester_avg = DataAnalysis.semester_wise_average(df)

        subject_avg.to_csv("reports/subject_average.csv")
        department_avg.to_csv("reports/department_average.csv")
        semester_avg.to_csv("reports/semester_average.csv")

        print("Analysis reports saved successfully.")