from services.student_service import StudentService
from schemas.student import NewStudent,Courses
from repos.student_repos import StudentRepo


class Option:
    def __init__(self):
        self.options = {
            1: "Add",
            2: "Update",
            3: "Remove",
            4: "View",
            5: "Exit"
        }

    def show_options(self):
        print("\n===== Student Management System =====")

        for op_id, op_value in self.options.items():
            print(f"{op_id}: {op_value} Student")


def main():

    option = Option()
    student_repo = StudentRepo()
    student_service = StudentService(student_repo)

    while True:

        option.show_options()

        try:
            choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            gender = input("Enter Gender: ")
            mobileNo = int(input("Enter Mobile No: "))
            courses = list(Courses)
            for idx, course in enumerate(courses,start=1):
                print(f"{idx}, {course.value}")

            user_input = input("Select courses (comma separated): ")
            choices = user_input.split(",")
            selected_courses = [courses[int(choice.strip())-1] for choice in choices]

            student = NewStudent(
                Name=name,
                Age=age,
                Gender=gender,
                MobileNo=str(mobileNo),
                Courses=selected_courses
            )
            student_service.add_student(student)

        elif choice == 2:
            student_service.update_student()

        elif choice == 3:
            student_service.remove_student()

        elif choice == 4:
            print("="*10,"="*10)
            students = student_service.view_student()
            for student in students:
                for key, value in student.items():
                    print(f"{key} : {value}" "\n")
                print("*"*100)
            print("="*10,"="*10)
            studentId = int(input("Enter student id "))
            particularStudentData = student_service.view_student(studentId)
            print("Your given Student id details")
            for student in particularStudentData:
                for key, value in student.items():
                    print(f"{key} : {value}" "\n")
                print("*"*100)
            print("="*10,"="*10)

        elif choice == 5:
            print("Exiting Student Management System...")
            break

        else:
            print("Invalid option. Please select between 1-5.")


if __name__ == "__main__":
    main()