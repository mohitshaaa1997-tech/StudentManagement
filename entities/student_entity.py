from datetime import datetime
class StudentEntity:
    def __init__(
            self,
            student_id,
            name,
            age,
            gender,
            mobileNo,
            courses
            ):
        self.timestamp = datetime.now()
        self.student_id = student_id
        self.name = name
        self.age = age
        self.gender = gender
        self.mobileNo = mobileNo
        self.courses = courses

    def to_dict(self):
        return {
            "StudentId": self.student_id,
            "Name": self.name,
            "Age": self.age,
            "Gender": self.gender,
            "MobileNo": self.mobileNo,
            "Courses": [course.value for course in self.courses],
            "Timestamp": self.timestamp.isoformat()
        }