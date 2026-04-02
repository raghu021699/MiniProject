# Student Report Card

def create_report_card():
    student = {}
    student["name"] = input("Enter Student Name: ")
    print("Enter marks for 3 subjects out of 100:")
    student["s1"] = int(input("Maths: "))
    student["s2"] = int(input("Science: "))
    student["s3"] = int(input("English: "))

    # Calculations
    student["total"] = student["s1"] + student["s2"] + student["s3"]
    student["average"] = student["total"] / 3

    # Grade Calculation based on average
    avg = student["average"]

    if avg >= 90:
        student["grade"] = "A"
    elif avg >= 80:
        student["grade"] = "B"
    elif avg >= 70:
        student["grade"] = "C"
    elif avg >= 60:
        student["grade"] = "D"
    else:
        student["grade"] = "F"

    # Formatted Report Card
    print("\n" + "="*40)
    print(f"{'STUDENT REPORT CARD':^40}")
    print("="*40)

    print(f"{'Name':<15}: {student['name']}")
    print("-"*40)
    print(f"{'Subject 1':<15}: {student['s1']}")
    print(f"{'Subject 2':<15}: {student['s2']}")
    print(f"{'Subject 3':<15}: {student['s3']}")
    print("-"*40)
    print(f"{'Total Marks':<15}: {student['total']}")
    print(f"{'Average':<15}: {student['average']:.2f}")
    print(f"{'Grade':<15}: {student['grade']}")
    print("="*40)



create_report_card()