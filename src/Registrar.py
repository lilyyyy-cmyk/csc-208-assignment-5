from Student import Student
from Course import Course

class Registrar:

    def __init__(self):
        self.students = {}
        self.courses = {}

    def create_student(self, sid, name):
        if sid in self.students:
            raise ValueError("This ID Already Exists")
        
        student = Student(sid, name)
        self.students[sid] = student
        return student

    def remove_student(self, sid):
        if sid not in self.students:
            return False
       
        student = self.students[sid]
       
        for course in student.get_courses(): # loop through enrolled courses
            course.drop_student(student)
       
        del self.students[sid]
        return True 

    def create_course(self, code, title, capacity):
        if code in self.courses:
            raise ValueError("Course Already Exists")
        
        course = Course(code, title, capacity)
        self.courses[code] = course
        return course

    def remove_course(self, code):
        if code not in self.courses:
            return False
        
        course = self.courses[code]

        for student in course.get_students(): # loop through enrolled students
            student.drop_course(course)

        del self.courses[code]
        return True

    def enroll(self, sid, course_code):
        if sid not in self.students:
            raise ValueError("Student Does not Exist")
        
        if course_code not in self.courses:
            raise ValueError("Course With Code Does not Exist")
        
        student = self.students[sid]
        course = self.courses[course_code]

        if course.enroll_student(student):
            student.enroll_course(course)
            return True
        return False

    def drop(self, sid, course_code):
        if sid not in self.students:
            raise ValueError("Student Does not Exist")
        
        if course_code not in self.courses:
            raise ValueError("Course Does not Exist")
        
        student = self.students[sid]
        course = self.courses[course_code]

        if course.drop_student(student):
            student.drop_course(course)
            return True
        return False

    def get_students(self):
        lst = list(self.students.values())
        return lst
    
    def get_courses(self):
        lst = list(self.courses.values())
        return lst
    