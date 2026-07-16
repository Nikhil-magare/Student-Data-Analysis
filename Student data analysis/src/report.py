import os
import pandas as pd


class ReportGenerator:

    def __init__(self):

        # Create reports folder automatically
        os.makedirs("Reports", exist_ok=True)

    # Export Complete Excel Report


    def export_excel(self, df):

        print("\nGenerating Excel Report...")

        with pd.ExcelWriter(
            "reports/Student_Report.xlsx",
            engine="openpyxl"
        ) as writer:

            # -----------------------------
            # Original Dataset
            # -----------------------------

            df.to_excel(
                writer,
                sheet_name="Students",
                index=False
            )

            # -----------------------------
            # Subject Average
            # -----------------------------

            subject_avg = (
                df.groupby("Subject")["Marks"]
                .mean()
                .round(2)
                .reset_index()
            )

            subject_avg.to_excel(
                writer,
                sheet_name="Subject Average",
                index=False
            )

            # Department Average

            department_avg = (
                df.groupby("Department")["Marks"]
                .mean()
                .round(2)
                .reset_index()
            )

            department_avg.to_excel(
                writer,
                sheet_name="Department Average",
                index=False
            )

            # Semester Average
            
            semester_avg = (
                df.groupby("Semester")["Marks"]
                .mean()
                .round(2)
                .reset_index()
            )

            semester_avg.to_excel(
                writer,
                sheet_name="Semester Average",
                index=False
            )

            # Grade Distribution
            
            grade = (
                df["Grade"]
                .value_counts()
                .reset_index()
            )

            grade.columns = ["Grade", "Students"]

            grade.to_excel(
                writer,
                sheet_name="Grade Distribution",
                index=False
            )

            # Pass / Fail
            
            result = (
                df["Result"]
                .value_counts()
                .reset_index()
            )

            result.columns = ["Result", "Students"]

            result.to_excel(
                writer,
                sheet_name="Pass Fail",
                index=False
            )

            # Top 10 Students
            

            top_students = (
                df.sort_values(
                    by="Marks",
                    ascending=False
                )
                .head(10)
            )

            top_students.to_excel(
                writer,
                sheet_name="Top Students",
                index=False
            )

            
            # Attendance Below 75%
            low_attendance = (
                df[df["Attendance_Percentage"] < 75]
            )

            low_attendance.to_excel(
                writer,
                sheet_name="Low Attendance",
                index=False
            )

        print("Excel Report Generated Successfully.")

    # Export CSV Reports
    
    def export_csv(self, df):

        print("\nGenerating CSV Reports...")

        df.to_csv(
            "reports/Cleaned_Students.csv",
            index=False
        )

        (
            df.groupby("Subject")["Marks"]
            .mean()
            .round(2)
            .to_csv("reports/Subject_Average.csv")
        )

        (
            df.groupby("Department")["Marks"]
            .mean()
            .round(2)
            .to_csv("reports/Department_Average.csv")
        )

        (
            df.groupby("Semester")["Marks"]
            .mean()
            .round(2)
            .to_csv("reports/Semester_Average.csv")
        )

        (
            df.sort_values(
                by="Marks",
                ascending=False
            )
            .head(10)
            .to_csv(
                "reports/Top_Students.csv",
                index=False
            )
        )

        print("CSV Reports Generated Successfully.")

    # Generate Text Summary Report
    def export_summary(self, df):

        print("\nGenerating Summary Report...")

        total_students = len(df)

        average_marks = round(df["Marks"].mean(), 2)

        highest_marks = df["Marks"].max()

        lowest_marks = df["Marks"].min()

        passed = len(df[df["Result"] == "Pass"])

        failed = len(df[df["Result"] == "Fail"])

        attendance = round(
            df["Attendance_Percentage"].mean(),
            2
        )

        with open(
            "reports/Summary_Report.txt",
            "w",
            encoding="utf-8"
        ) as file:

            file.write("Student data analysis report\n")
            file.write("----------------------------------------\n\n")

            file.write(f"Total Students : {total_students}\n")

            file.write(f"Average Marks : {average_marks}\n")

            file.write(f"Highest Marks : {highest_marks}\n")

            file.write(f"Lowest Marks : {lowest_marks}\n")

            file.write(f"Average Attendance : {attendance}%\n")

            file.write(f"Passed Students : {passed}\n")

            file.write(f"Failed Students : {failed}\n")

            file.write("\n")

            file.write("Subject Wise Average\n")
            file.write("----------------------------\n")

            subject = (
                df.groupby("Subject")["Marks"]
                .mean()
                .round(2)
            )

            file.write(subject.to_string())

            file.write("\n\n")

            file.write("Department Wise Average\n")
            file.write("----------------------------\n")

            department = (
                df.groupby("Department")["Marks"]
                .mean()
                .round(2)
            )

            file.write(department.to_string())

        print("Summary Report Generated Successfully.")

    # Generate Everything
    def generate_all(self, df):

        print("\n")
        print("Creating reports")
        print("=" * 60)

        self.export_excel(df)

        self.export_csv(df)

        self.export_summary(df)

        print("\n")
        print("All report Genrated successfully")
        print("=" * 60)