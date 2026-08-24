from uuid import uuid4
from datetime import datetime
from pathlib import Path
import json
import logging
from entities.student_entity import StudentEntity
from schemas.student import ViewStudents

class StudentRepo:
    def __init__(self):

        self.studentId = 0

    @property
    def studentDairyPath(self):
            return Path.cwd() / "data" / "student.json"

    def get_next_id(self):
        try:
            with open(self.studentDairyPath,"r") as r:
                try:
                    students = json.load(r)
                    self.studentId = len(students)
                    return self.studentId + 1
                except json.JSONDecodeError:
                    return self.studentId + 1
                    
        except Exception as e:
            logging.error("Error ",exc_info=True)
            return self.studentId + 1

    def find_by_mobileNo(self, mobileNo):
        try:
            with open(self.studentDairyPath,"r") as r:
                try:
                    studentData = json.load(r)
                    for data in studentData:
                        print("Mobile No from Data ",data['MobileNo'])
                        if data["MobileNo"] == mobileNo:
                            return 1
                    return 0
                except json.JSONDecodeError:
                    return 0
        except Exception as e:
            logging.error("error ",exc_info=True)
            return 0

    def save(self,student:StudentEntity):
        try:
            with open(self.studentDairyPath,"r+") as rw:
                try:
                    existData = json.load(rw)
                except json.JSONDecodeError:
                    existData = []

                existData.append(student.to_dict())
                rw.seek(0)
                json.dump(existData,rw,indent=2)
                rw.truncate()
                print("Data added..")
        except Exception as e:
            logging.error("Error ",exc_info=True)
        


    def view_Students(self, student_id : int =0):
        try:
            resp = []
            with open(self.studentDairyPath,'r') as rf:
                students = json.load(rf)
                for data in students:
                    
                    student = {
                                "Student_Id":data["StudentId"],
                                "Name":data["Name"],
                                "Courses":data["Courses"]
                                }

                    if student_id:
                        if student_id == int(data["StudentId"]):
                            return [ViewStudents(**student).model_dump(mode="json")]

                    else:
                        resp.append(ViewStudents(**student).model_dump(mode="json"))

                if student_id:
                    return None
                return resp

        except Exception as e:
            logging.error("Error:",exc_info=True)
            return None

    
