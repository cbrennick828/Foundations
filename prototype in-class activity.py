def get_student_name():
    name = input("Enter student name: ")
    return name


def get_test_scores():
    scores = []

    for i in range(3):
        score = float(input("Enter test score: "))
        scores.append(score)

    return scores


def calculate_average(scores):
    total = 0

    for score in scores:
        total = score  # BUG: Should use += instead of =

    average = total / len(scores)
    return average


def display_report(name, scores, average):
    print("\n--- STUDENT REPORT ---")
    print("Student:", name)

    print("Test Scores:")
    for score in scores:
        print(score)

    print("Average:", average)


def main():
    student = get_student_name()
    scores = get_test_scores()
    average = calculate_average(scores)

    display_report(student, scores, average)


main()
