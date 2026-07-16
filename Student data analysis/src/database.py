import mysql.connector

class DatabaseManager:

    def __init__(self):

        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="YOUR_PASSWORD",
            database="student_analytics"
        )

        self.cursor = self.conn.cursor()

        print("Connected to MySQL Successfully")

    # Insert Data
    
    def insert_data(self, df):

        sql = """
        INSERT INTO students
        (
            student_id,
            student_name,
            subject,
            marks,
            attendance_percentage,
            semester,
            department,
            result,
            grade
        )

        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s)

        ON DUPLICATE KEY UPDATE

        student_name=VALUES(student_name),
        subject=VALUES(subject),
        marks=VALUES(marks),
        attendance_percentage=VALUES(attendance_percentage),
        semester=VALUES(semester),
        department=VALUES(department),
        result=VALUES(result),
        grade=VALUES(grade)
        """

        count = 0

        for _, row in df.iterrows():

            values = (

                int(row["Student_ID"]),

                row["Student_Name"],

                row["Subject"],

                int(row["Marks"]),

                int(row["Attendance_Percentage"]),

                int(row["Semester"]),

                row["Department"],

                row["Result"],

                row["Grade"]

            )

            self.cursor.execute(sql, values)

            count += 1

        self.conn.commit()

        print(f"{count} Records Inserted Successfully")

        # View All Students
    
    def view_students(self):

        self.cursor.execute("SELECT * FROM students")

        return self.cursor.fetchall()

    # Total Students
    
    def total_students(self):

        self.cursor.execute(

            "SELECT COUNT(*) FROM students"

        )

        return self.cursor.fetchone()[0]

    
    # Average Marks
    
    def average_marks(self):

        self.cursor.execute(

            "SELECT ROUND(AVG(marks),2) FROM students"

        )

        return self.cursor.fetchone()[0]

    # Top 10 Students
    

    def top_students(self):

        self.cursor.execute("""

        SELECT
            student_name,
            marks
        FROM students
        ORDER BY marks DESC
        LIMIT 10

        """)

        return self.cursor.fetchall()

        # Subject-wise Average
    
    def subject_average(self):

        self.cursor.execute("""

        SELECT

            subject,

            ROUND(AVG(marks),2)

        FROM students

        GROUP BY subject

        """)

        return self.cursor.fetchall()

    # Pass / Fail
    
    def pass_fail(self):

        self.cursor.execute("""

        SELECT

            result,

            COUNT(*)

        FROM students

        GROUP BY result

        """)

        return self.cursor.fetchall()

    # Close Connection
    
    def close(self):

        self.cursor.close()

        self.conn.close()

        print("Database Connection Closed")