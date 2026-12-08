
from database import load_data,save_data
from student import Student

Students = load_data()

while True:

    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ")


    if choice == "1":

        name = input("Enter student name: ")
        id = int(input("Enter student ID: "))
        course = input("Enter course: ")
        age = int(input("Enter age: "))
        marks = int(input("Enter marks: "))

        
        if any(obj.get_id() == id for obj in Students):
            print("Student ID already exists!")

        else:
            obj = Student(name, id, course, marks, age)
            Students.append(obj)

            save_data(Students)
            print("Student added successfully!")


    
    elif choice == "2":

        if len(Students) == 0:
            print("No student records found!")

        else:
            print("\nAll Student Records:")

            for obj in Students:
                obj.display()
                print("------------------------")


    # SEARCH
    elif choice == "3":

        search_id = int(input("Enter student ID: "))

        for obj in Students:
            if obj.get_id() == search_id:
                print("\nStudent Found!")
                obj.display()
                break

        else:
            print("Student not found!")


    # UPDATE
    elif choice == "4":

        search_id = int(input("Enter student ID to update: "))

        for obj in Students:

            if obj.get_id() == search_id:

                name = input("Enter new name: ")
                course = input("Enter new course: ")
                age = int(input("Enter new age: "))
                marks = int(input("Enter new marks: "))

                obj.set_name(name)
                obj.set_course(course)
                obj.set_age(age)
                obj.set_marks(marks)

                save_data(Students)

                print("Student updated successfully!")
                obj.display()
                break

        else:
            print("Student not found!")


    # DELETE
    elif choice == "5":

        search_id = int(input("Enter student ID to delete: "))

        for obj in Students:

            if obj.get_id() == search_id:

                Students.remove(obj)
                save_data(Students)

                print("Student deleted successfully!")
                break

        else:
            print("Student not found!")


    # EXIT
    elif choice == "6":

        print("Thank you for using Student Management System!")
        break


    else:
        print("Invalid choice! Please try again.")
