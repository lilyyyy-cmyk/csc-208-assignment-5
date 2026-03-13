import unittest
import sys

sys.path.append(r"C:\Users\laf28\OneDrive\Documents\GitHub\002-2-intro-objects-lilyyyy-cmyk\src")

from Student import Student #type: ignore
from Course import Course #type: ignore
from Registrar import Registrar #type: ignore

class TestRegistrar(unittest.TestCase):

    def setUp(self):
        """Create a fresh Registrar with two students and two courses"""
        self.registrar = Registrar()
        # Students
        self.student1 = self.registrar.create_student("001", "Alice")
        self.student2 = self.registrar.create_student("002", "Bob")
        # Courses
        self.course1 = self.registrar.create_course("CS101", "Intro CS", 2)
        self.course2 = self.registrar.create_course("CS102", "Data Structures", 1)

    # --- Student Management ---
    def test_create_student_duplicate(self):
        with self.assertRaises(ValueError):
            self.registrar.create_student("001", "Charlie")  # ID already exists

    def test_remove_student(self):
        # Enroll student in course first
        self.registrar.enroll("001", "CS101")
        self.assertIn(self.student1, self.course1.get_students())
        # Remove student
        result = self.registrar.remove_student("001")
        self.assertTrue(result)
        self.assertNotIn("001", self.registrar.students)
        self.assertNotIn(self.student1, self.course1.get_students())

        # Removing non-existent student
        result = self.registrar.remove_student("999")
        self.assertFalse(result)

    # --- Course Management ---
    def test_create_course_duplicate(self):
        with self.assertRaises(ValueError):
            self.registrar.create_course("CS101", "Algorithms", 3)  # code exists

    def test_remove_course(self):
        # Enroll student in course first
        self.registrar.enroll("001", "CS101")
        self.assertIn(self.course1, self.student1.get_courses())
        # Remove course
        result = self.registrar.remove_course("CS101")
        self.assertTrue(result)
        self.assertNotIn("CS101", self.registrar.courses)
        self.assertNotIn(self.course1, self.student1.get_courses())

        # Removing non-existent course
        result = self.registrar.remove_course("MATH101")
        self.assertFalse(result)

    # --- Enrollment ---
    def test_enroll_and_drop_student(self):
        # Successful enrollment
        result = self.registrar.enroll("001", "CS101")
        self.assertTrue(result)
        self.assertIn(self.student1, self.course1.get_students())
        self.assertIn(self.course1, self.student1.get_courses())

        # Duplicate enrollment should fail
        result = self.registrar.enroll("001", "CS101")
        self.assertFalse(result)

        # Enrollment beyond capacity should fail
        self.registrar.enroll("002", "CS102")
        result = self.registrar.enroll("001", "CS102")
        self.assertFalse(result)
        self.assertNotIn(self.course2, self.student1.get_courses())

        # Drop student
        result = self.registrar.drop("001", "CS101")
        self.assertTrue(result)
        self.assertNotIn(self.student1, self.course1.get_students())
        self.assertNotIn(self.course1, self.student1.get_courses())

        # Dropping a student not enrolled
        result = self.registrar.drop("001", "CS101")
        self.assertFalse(result)

    def test_enroll_invalid_ids(self):
        with self.assertRaises(ValueError):
            self.registrar.enroll("999", "CS101")  # non-existent student
        with self.assertRaises(ValueError):
            self.registrar.enroll("001", "MATH101")  # non-existent course

    def test_drop_invalid_ids(self):
        with self.assertRaises(ValueError):
            self.registrar.drop("999", "CS101")  # non-existent student
        with self.assertRaises(ValueError):
            self.registrar.drop("001", "MATH101")  # non-existent course

    # --- Getters ---
    def test_get_students_courses(self):
        students = self.registrar.get_students()
        courses = self.registrar.get_courses()
        self.assertIn(self.student1, students)
        self.assertIn(self.course1, courses)

        # Modify returned lists should not affect registrar's internal storage
        students.append(Student("999", "Fake"))
        courses.append(Course("FAKE101", "Fake Course", 10))
        self.assertNotIn("999", self.registrar.students)
        self.assertNotIn("FAKE101", self.registrar.courses)

if __name__ == "__main__":
    unittest.main()
