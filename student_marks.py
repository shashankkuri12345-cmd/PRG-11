import sys

def calculate(marks):
    total = sum(marks)
    percent = total / 5

    if min(marks) >= 35:
        result = "Pass"
    else:
        result = "Fail"

    if percent > 60:
        eligibility = "Eligible"
    else:
        eligibility = "Ineligible"

    return total, percent, result, eligibility


if __name__ == "__main__":
    name = sys.argv[1]

    marks = [
        int(sys.argv[2]),
        int(sys.argv[3]),
        int(sys.argv[4]),
        int(sys.argv[5]),
        int(sys.argv[6])
    ]

    total, percent, result, eligibility = calculate(marks)

    print("Student Name:", name)
    print("Total Marks:", total)
    print("Percentage:", percent)
    print("Result:", result)
    print("Eligibility:", eligibility)