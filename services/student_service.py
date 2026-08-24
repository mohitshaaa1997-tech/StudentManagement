from entities.student_entity import StudentEntity
from schemas import student
from repos.student_repos import StudentRepo

class StudentService:

    def __init__(self,repository):
        self.repo:StudentRepo = repository
    

    def add_student(self, student: student.NewStudent): 
        #Student Check
        existing_student = self.repo.find_by_mobileNo(student.MobileNo)
        if existing_student:
            raise ValueError("Student Already Exist")

        #ID Generation
        student_id = self.repo.get_next_id()

        #Genrating student entity
        student_entity = StudentEntity(
            student_id=student_id,
            name = student.Name,
            age=student.Age,
            gender=student.Gender,
            mobileNo=student.MobileNo,
            courses=student.Courses
        )
        self.repo.save(student_entity)

        return student_entity

    def update_student() : 
        ...
    def remove_student() : ...
    def view_student(self,student_id:int = 0) : 
        return self.repo.view_Students(student_id)

