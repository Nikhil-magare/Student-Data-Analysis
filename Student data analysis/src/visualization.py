import os
import matplotlib.pyplot as plt


print("Visualization file loaded")
class DataVisualization:

    def __init__(self):

        os.makedirs("charts", exist_ok=True)

    # Subject-wise Average Marks
    
    def subject_average(self, df):

        plt.figure(figsize=(10,6))

        avg = df.groupby("Subject")["Marks"].mean()

        avg.plot(kind="bar")

        plt.title("Average Marks by Subject")

        plt.xlabel("Subject")

        plt.ylabel("Average Marks")

        plt.xticks(rotation=45)

        plt.tight_layout()

        plt.savefig("charts/subject_average.png")

        plt.show()


    # Department-wise Average

    def department_average(self, df):

        plt.figure(figsize=(8,5))

        avg = df.groupby("Department")["Marks"].mean()

        avg.plot(kind="bar")

        plt.title("Average Marks by Department")

        plt.xlabel("Department")

        plt.ylabel("Average Marks")

        plt.xticks(rotation=45)

        plt.tight_layout()

        plt.savefig("charts/department_average.png")

        plt.show()

    
    # Semester-wise Average
    
    def semester_average(self, df):

        plt.figure(figsize=(8,5))

        avg = df.groupby("Semester")["Marks"].mean()

        avg.plot(marker="o")

        plt.title("Semester-wise Average Marks")

        plt.xlabel("Semester")

        plt.ylabel("Average Marks")

        plt.grid(True)

        plt.tight_layout()

        plt.savefig("charts/semester_average.png")

        plt.show()

        # Pass vs Fail
    
    def pass_fail_chart(self, df):

        plt.figure(figsize=(6,6))

        df["Result"].value_counts().plot(

            kind="pie",

            autopct="%1.1f%%"

        )

        plt.title("Pass vs Fail")

        plt.ylabel("")

        plt.tight_layout()

        plt.savefig("charts/pass_fail.png")

        plt.show()

    # Marks Distribution
    

    def marks_distribution(self, df):

        plt.figure(figsize=(8,5))

        plt.hist(df["Marks"], bins=10)

        plt.title("Marks Distribution")

        plt.xlabel("Marks")

        plt.ylabel("Number of Students")

        plt.tight_layout()

        plt.savefig("charts/marks_distribution.png")

        plt.show()

    # Attendance vs Marks
    
    def attendance_vs_marks(self, df):

        plt.figure(figsize=(8,5))

        plt.scatter(

            df["Attendance_Percentage"],

            df["Marks"]

        )

        plt.title("Attendance vs Marks")

        plt.xlabel("Attendance Percentage")

        plt.ylabel("Marks")

        plt.tight_layout()

        plt.savefig("charts/attendance_vs_marks.png")

        plt.show()

    # Grade Distribution
    

    def grade_distribution(self, df):

        plt.figure(figsize=(7,5))

        df["Grade"].value_counts().plot(kind="bar")

        plt.title("Grade Distribution")

        plt.xlabel("Grade")

        plt.ylabel("Students")

        plt.tight_layout()

        plt.savefig("charts/grade_distribution.png")

        plt.show()

    # Run All Charts
    
    def generate_all(self, df):

        self.subject_average(df)

        self.department_average(df)

        self.semester_average(df)

        self.pass_fail_chart(df)

        self.marks_distribution(df)

        self.attendance_vs_marks(df)

        self.grade_distribution(df)

        print("\nAll charts generated successfully.")