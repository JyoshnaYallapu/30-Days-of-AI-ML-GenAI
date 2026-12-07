
# ==================================================
# DAY 1 - PYTHON FUNDAMENTALS
# 30 Days of AI, ML and GenAI
# ==================================================


# 1. VARIABLES AND DATA TYPES

name = "Jyoshna"
age = 19
cgpa = 9.6
is_student = True

print("Name:", name)
print("Age:", age)
print("CGPA:", cgpa)
print("Student:", is_student)

print("Type of name:", type(name))
print("Type of age:", type(age))


# 2. TYPE CONVERSION

number = "100"
converted_number = int(number)

print("Converted number:", converted_number)
print("Type:", type(converted_number))


# 3. OPERATORS

a = 20
b = 10

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)


# 4. CONDITIONAL STATEMENTS

marks = 85

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 40:
    print("Grade: C")
else:
    print("Fail")


# 5. LOOPS

numbers = [10, 20, 30, 40, 50]

for number in numbers:
    print(number)

count = 1

while count <= 5:
    print(count)
    count += 1


# 6. PYTHON COLLECTIONS

# List
fruits = ["Apple", "Banana", "Mango"]
fruits.append("Orange")
print("List:", fruits)

# Tuple
coordinates = (10, 20)
print("Tuple:", coordinates)

# Set
unique_numbers = {1, 2, 2, 3, 4}
print("Set:", unique_numbers)

# Dictionary
student = {
    "name": "Jyoshna",
    "marks": 95,
    "department": "CSE"
}

print("Dictionary:", student)
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())


# ==================================================
# PRACTICE EXERCISES
# ==================================================


# EXERCISE 1: STUDENT PERFORMANCE ANALYZER

marks = [85, 90, 78, 92, 88]

average = sum(marks) / len(marks)
highest = max(marks)
lowest = min(marks)

print("\nStudent Performance")
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)


# EXERCISE 2: NUMBER ANALYZER

numbers = [10, 15, 20, 25, 30]

print("\nNumber Analysis")
print("Total:", sum(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Count:", len(numbers))

for number in numbers:
    if number % 2 == 0:
        print(number, "is even")
    else:
        print(number, "is odd")


# EXERCISE 3: WORD FREQUENCY COUNTER

sentence = "python is easy and python is useful"

words = sentence.split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("\nWord Frequency:")
print(frequency)


# EXERCISE 4: DUPLICATE REMOVER

nums = [1, 2, 2, 3, 4, 4, 5, 1]

result = []

for number in nums:
    if number not in result:
        result.append(number)

print("\nOriginal List:", nums)
print("Without Duplicates:", result)


# EXERCISE 5: STUDENT MARKS SUMMARY

student_marks = [85, 90, 67, 45, 92]

average = sum(student_marks) / len(student_marks)
highest = max(student_marks)
lowest = min(student_marks)

passed = 0
failed = 0

for mark in student_marks:
    if mark >= 40:
        passed += 1
    else:
        failed += 1

print("\nStudent Marks Summary")
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
print("Passed:", passed)
print("Failed:", failed)

