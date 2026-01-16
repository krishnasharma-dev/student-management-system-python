

students = {}

def load_from_file():
    global students
    try:
        with open("students.txt", "r") as f:
            content = f.read()
            if content:
                students = eval(content)
    except FileNotFoundError:
        students = {}

load_from_file()

# ####calculate_grade(avg)####
def calculate_grade(avg):
    if avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    else:
        return "C" 

def add_student():
    roll = int(input("Enter roll number: "))

    if roll in students:
        print("Student already exists!")
        return

    name = input("Enter name: ")
    city = input("Enter city: ")
    marks = list(map(int, input("Enter marks separated by space: ").split()))

    students[roll] = {
        "name": name,
        "city": city,
        "marks": marks
    }

    print("Student added successfully!")


# ####view_students()####

def view_student():
        if not students:
            print("No Students found")
            return
            
        for roll , values in students.items():
            avg = sum(values["marks"]) // len(values["marks"])

            grade = calculate_grade(avg)        

            print("\nRoll No:", roll)
            print("Name:", values["name"])
            print("City:", values["city"])
            print("Marks:", values["marks"])
            print("Average:", avg)
            print("Grade:", grade)

####search_student()####

def search_student(roll_no):
    
    if roll_no in students:
        print("Student found")
        print(students[roll_no])
    else:
        print("Student not found")  

# Update marks of the student.

def update_marks():
    roll = int(input("Enter the roll no. you want to update: "))

    if roll not in students:
        print("Student not found.")
        return
    
    new_marks = list(map(int,input("Enter the new marks you want to update: ").split()))
    students[roll]["marks"] = new_marks

    print("Marks updated successfully")
    save_to_file()

# Delete student.

def delete_student():
    roll = int(input("Enter the roll no. you want to delete: "))

    if roll in students:
        del students[roll]
        print("Successfully deleted student.")

    else:
        print("Student not found.")    


# Save students to a file
# Load students when program starts
# No data loss after program exit

def save_to_file():
    with open('students.txt', 'w') as f:
        f.write(str(students))

# this saves the entire dict.

def main_menu():
    while True:
        print("\n--- STUDENT MANAGEMENT MENU ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Select an option (1-6): ")

        if choice == "1":
            add_student()
            save_to_file()

        elif choice == "2":
            view_student()

        elif choice == "3":
            roll = int(input("Enter roll number: "))
            search_student(roll)

        elif choice == "4":
            update_marks()
            save_to_file()

        elif choice == "5":
            delete_student()
            save_to_file()


        elif choice == "6":
            save_to_file()
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-4.")
if __name__ == "__main__":
    load_from_file()
    main_menu()

