
import matplotlib.pyplot as plt

# Dataset 1: Subject-wise student marks
subjects = ["Maths", "Science", "English", "Computer"]
marks = [85, 90, 78, 95]

# 1. Bar Chart
plt.figure(figsize=(8, 5))

plt.bar(subjects, marks)

plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Subject-wise Student Marks")

plt.show()


# Dataset 2: Marks of 15 students
student_marks = [
    45, 50, 55, 60, 62,
    65, 68, 70, 72, 75,
    78, 80, 85, 90, 95
]

# 2. Histogram
plt.figure(figsize=(8, 5))

plt.hist(student_marks, bins=5)

plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.title("Distribution of Student Marks")

plt.show()
