
# ==================================================
# DAY 1 - NUMPY FUNDAMENTALS
# 30 Days of AI, ML and GenAI
# ==================================================

import numpy as np


# 1. CREATING NUMPY ARRAYS

a = np.array([10, 20, 30, 40, 50])

print("1D Array:", a)

b = np.array([[1, 2, 3],
              [4, 5, 6]])

print("2D Array:")
print(b)

c = np.array([[[1, 2], [3, 4]],
              [[5, 6], [7, 8]]])

print("3D Array:")
print(c)


# 2. ARRAY ATTRIBUTES

print("\nArray Attributes")
print("Dimensions:", b.ndim)
print("Shape:", b.shape)
print("Size:", b.size)
print("Data Type:", b.dtype)


# 3. ARRAY CREATION FUNCTIONS

print("\nArray Creation Functions")

print("Zeros:")
print(np.zeros((2, 3)))

print("Ones:")
print(np.ones((2, 3)))

print("Range:")
print(np.arange(2, 12, 2))

print("Identity Matrix:")
print(np.eye(3))

print("Linear Spacing:")
print(np.linspace(0, 20, 5))


# 4. INDEXING AND SLICING

arr = np.array([10, 20, 30, 40, 50])

print("\nIndexing and Slicing")
print("First Element:", arr[0])
print("Last Element:", arr[-1])
print("Elements from index 1 to 3:", arr[1:4])

matrix = np.array([[10, 20, 30],
                   [40, 50, 60],
                   [70, 80, 90]])

print("First Row:", matrix[0, :])
print("Third Column:", matrix[:, 2])
print("Middle Element:", matrix[1, 1])


# 5. MATHEMATICAL OPERATIONS

numbers = np.array([10, 20, 30, 40, 50])

print("\nMathematical Operations")
print("Add 10:", numbers + 10)
print("Multiply by 3:", numbers * 3)
print("Subtract 5:", numbers - 5)
print("Divide by 5:", numbers / 5)


# 6. NUMPY AGGREGATION FUNCTIONS

marks = np.array([85, 90, 67, 45, 92])

print("\nStatistical Operations")
print("Sum:", np.sum(marks))
print("Mean:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))
print("Standard Deviation:", np.std(marks))


# 7. BOOLEAN INDEXING

marks = np.array([45, 80, 92, 67, 75, 55])

print("\nBoolean Indexing")
print("Marks >= 75:", marks[marks >= 75])
print("Number of students scoring >= 75:",
      np.sum(marks >= 75))


# 8. AXIS OPERATIONS

matrix = np.array([[10, 20, 30],
                   [40, 50, 60],
                   [70, 80, 90]])

print("\nAxis Operations")
print("Row-wise Sum:", np.sum(matrix, axis=1))
print("Column-wise Sum:", np.sum(matrix, axis=0))
print("Total Sum:", np.sum(matrix))


# 9. RESHAPING ARRAYS

arr = np.array([10, 20, 30, 40, 50, 60])

print("\nReshaping")
print(arr.reshape(2, 3))
print(arr.reshape(3, 2))


# 10. FLATTENING ARRAYS

matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])

print("\nFlattened Array:")
print(matrix.flatten())


# 11. CONCATENATING ARRAYS

a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

print("\nConcatenation:")
print(np.concatenate((a, b)))


# 12. VERTICAL AND HORIZONTAL STACKING

a = np.array([[10, 20],
              [30, 40]])

b = np.array([[50, 60],
              [70, 80]])

print("\nVertical Stacking:")
print(np.vstack((a, b)))

print("Horizontal Stacking:")
print(np.hstack((a, b)))


# 13. RANDOM NUMBER GENERATION

print("\nRandom Numbers")

print("Random Integers:")
print(np.random.randint(1, 100, size=4))

print("Random Decimal Values:")
print(np.random.rand(3))


# ==================================================
# MINI PRACTICAL: STUDENT MARKS ANALYSIS
# ==================================================

student_marks = np.random.randint(0, 101, size=10)

print("\nSTUDENT MARKS ANALYSIS")
print("Marks:", student_marks)

print("Average:", np.mean(student_marks))
print("Highest:", np.max(student_marks))
print("Lowest:", np.min(student_marks))

count = np.sum(student_marks >= 75)

print("Students scoring 75 or above:", count)

print("Marks in 2 x 5 Matrix:")
print(student_marks.reshape(2, 5))

