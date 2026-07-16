from src.load_data import DataLoader
from src.clean_data import DataCleaner
from src.analysis import DataAnalysis
from src.visualization import DataVisualization
from src.database import DatabaseManager
from src.report import ReportGenerator

# Load Dataset

loader = DataLoader("data/Student_Dataset.csv")

df = loader.load_data()


# Clean Dataset

df = DataCleaner.clean(df)

DataCleaner.save(
    df,
    "data/Cleaned_Students.csv"
)


# Add Grades

df = DataAnalysis.add_grade(df)

# Analysis

print("STUDENT ANALYSIS REPORT")
print("-" * 50)

print(f"Total Students : {DataAnalysis.total_students(df)}")

print(f"Average Marks : {DataAnalysis.average_marks(df)}")

print(f"Highest Marks : {DataAnalysis.highest_marks(df)}")

print(f"Lowest Marks : {DataAnalysis.lowest_marks(df)}")

print("\nSubject wise Average")
print(DataAnalysis.subject_wise_average(df))

print("\nDepartment wise Average")
print(DataAnalysis.department_wise_average(df))

print("\nSemester wise Average")
print(DataAnalysis.semester_wise_average(df))

print("\nPass / Fail")
print(DataAnalysis.pass_fail_count(df))

print("\nTop 10 Students")
print(DataAnalysis.top_students(df))

print("\nAttendance Below 75%")
print(DataAnalysis.attendance_below_75(df))

DataAnalysis.save_reports(df)

# Generate Charts

visual = DataVisualization()

visual.generate_all(df)

# Store Data in MySQL

db = DatabaseManager()

db.insert_data(df)

print("\nTotal Students :", db.total_students())

print("\nAverage Marks :", db.average_marks())

print("\nTop Students")

for row in db.top_students():

    print(row)

print("\nSubject Average")

for row in db.subject_average():

    print(row)

print("\nPass / Fail")

for row in db.pass_fail():

    print(row)

db.close()

Generate Reports

report = ReportGenerator()

report.generate_all(df)