class Course:

    def __init__(self, code, title, capacity):
        self.code = code
        self.title = title
        self.capacity = capacity
        self.students = []

    def get_code(self):
        return self.code
    
    def get_title(self):
        return self.title
    
    def get_capacity(self):
        return self.capacity
    
    def get_students(self):
        list_copy = self.students.copy()
        return list_copy
    
    def set_code(self, code):
        self.code = code

    def set_title(self, title):
        self.title = title

    def set_capacity(self, capacity):
        if capacity < len(self.students):
            raise ValueError("Capacity Cannot be Lower Than the Current Enrollment")
        
        self.capacity = capacity
    
    def enroll_student(self, student):
        if student in self.students:
            return False
        elif len(self.students) >= self.capacity:
            return False
        else:
            self.students.append(student)
            return True
        
    def drop_student(self, student):
        if student in self.students:
            self.students.remove(student)
            return True
        return False