students = {}

def add_students():
    name = input("Enter the student's name: ").capitalize()
    marks = int(input("Enter the student's marks: "))
    students[name] = marks
    print(f"{name} added with {marks} marks.")

def view_students():
    if not students:
        print("No students added yet.")
    else:
        print("Students and their marks:")
        for name, marks in students.items():
            print(f"{name}: {marks}")

def average_marks():
    if not students:
        print("No students added yet.")
        return
    total = sum(float(marks) for marks in students.values())
    average = total / len(students)
    print(f"The average marks is: {average:.2f}")

def main():
    while True:
        print("\n__WELCOME TO STUDENTS Menu__:")
        print("1. Add Students")
        print("2. View Students")
        print("3. Average Marks")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_students()
        elif choice == '2':
            view_students()
        elif choice == '3':
            average_marks()
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

main()                            