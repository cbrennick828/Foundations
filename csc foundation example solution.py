
# PART 1: STUDENT INFORMATION

# Step 1: Complete student_greeting()

def student_greeting(name):
    print("Welcome to the Student Grade Management System!")
    print(f"Hello, {name}! Let's check your grades.")


# Step 2: Complete display_student_info()

def display_student_info(name, student_id):
    print(f"\nStudent Name: {name}")
    print(f"Student ID: {student_id}")


# Step 3: Create variables for student information

student_name = "Alex Johnson"
student_id = 1025


# Step 4: Call both functions

student_greeting(student_name)
display_student_info(student_name, student_id)


# PART 2: CALCULATE STUDENT GRADES

# Step 1: Complete calculate_average()

def calculate_average(score1, score2, score3):
    total = score1 + score2 + score3
    average = total / 3

    return average


# Step 2: Complete display_grade_info()

def display_grade_info(average):
    print(f"\nAverage Score: {average}")


# Step 3: Create variables for three test scores

test1 = 85
test2 = 90
test3 = 95


# Step 4: Call calculate_average()

average_score = calculate_average(test1, test2, test3)


# Step 5: Call display_grade_info()

display_grade_info(average_score)


# Step 6: Reuse functions from Part 1

student_greeting(student_name)
display_student_info(student_name, student_id)


# PART 3: STUDENT PERFORMANCE REPORT

# Step 1: Complete get_letter_grade()

def get_letter_grade(average):

    if average >= 90:
        return "A"

    elif average >= 80:
        return "B"

    elif average >= 70:
        return "C"

    elif average >= 60:
        return "D"

    else:
        return "F"


# Step 2: Create display_student_report()

def display_student_report(name, student_id,
                           score1, score2, score3,
                           average, letter_grade):

    print("       STUDENT PERFORMANCE REPORT")

    print(f"\nStudent Name: {name}")
    print(f"Student ID: {student_id}")

    print("\nTest Scores:")
    print(f"Test 1: {score1}")
    print(f"Test 2: {score2}")
    print(f"Test 3: {score3}")

    print(f"\nAverage Score: {average}")
    print(f"Letter Grade: {letter_grade}")

    # Display performance message

    if letter_grade == "A":
        print("Performance: Excellent work!")

    elif letter_grade == "B":
        print("Performance: Great job!")

    elif letter_grade == "C":
        print("Performance: Good effort!")

    elif letter_grade == "D":
        print("Performance: Keep practicing!")

    else:
        print("Performance: More practice is needed.")


# Step 3: Call get_letter_grade()

letter_grade = get_letter_grade(average_score)


# Step 4: Call display_student_report()

display_student_report(
    student_name,
    student_id,
    test1,
    test2,
    test3,
    average_score,
    letter_grade
)
