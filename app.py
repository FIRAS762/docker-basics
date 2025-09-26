import os

print("Hello from Docker!")

student_name = os.getenv("STUDENT_NAME")
if student_name:
    print(f"Student name: {student_name}")
else:
    print("No student name provided")
