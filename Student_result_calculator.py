def checknumbers(nums):
    try:
        for i in nums:
            float(i)
        return True
    except ValueError:
        return False


# Student Name
def studentName():
    return input("Enter student name: ")


# Input 5 Subject Marks
def subjectMarks(marks):
    if len(marks) == 5 and checknumbers(marks):
        listofmarks = []
        
        for i in marks:
            value = float(i)
            if 0 <= value <= 100:
                listofmarks.append(value)
            else:
                print("Marks should be between 0 and 100!\n")
                return None
        return listofmarks
    
    else:
        print("Enter exactly five valid marks!\n")
        return None


# Calculate Total
def totalMarks(marks):
    total=sum(marks)
    return total


# Calculate Average
def averageOfMarks(marks):
    average= sum(marks) / len(marks)
    return average


# Assign Grade
def gradeAssignment(average):
    if average >= 80:
        return "A Grade"
    elif average >= 60:
        return "B Grade"
    elif average >= 40:
        return "C Grade"
    else:
        return "Fail"


# Display Formatted Result
def formattedResult():
    name = studentName()
    inputmarks = input("Enter 5 subject marks separated by space: ").split()
    marks = subjectMarks(inputmarks)
    
    if marks is None:
        return
    
    total = totalMarks(marks)
    average = averageOfMarks(marks)
    grade = gradeAssignment(average)

    print("\n===== Student Result =====")
    print(f"Student Name : {name}")
    print(f"Subject Marks : {marks}")
    print(f"Total Marks : {total}")
    print(f"Average : {average}")
    print(f"Grade : {grade}\n")

    return {"name": name, "marks": marks, "total": total, "average": average, "grade": grade}


students_list = []

while True:
    print("===== Student Menu =====")
    print("1. Display Formatted Result")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_result = formattedResult()
        if student_result:
            students_list.append(student_result)
    elif choice == "2":
        print(f"\n {students_list}\n")
        print("Exit")
        break
    else:
        print("Invalid choice. Try again.\n")



