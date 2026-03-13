import unittest
import sys

sys.path.append(r"C:\Users\laf28\OneDrive\Documents\GitHub\002-2-intro-objects-lilyyyy-cmyk\src")

from Student import Student #type: ignore

class TestStudent(unittest.TestCase):

    def setUp(self):
        """Create a fresh Student object before each test"""
        self.student = Student("123", "Alice")

    def test_initialization(self):
        self.assertEqual(self.student.id, "123")
        self.assertEqual(self.student.name, "Alice")
        self.assertEqual(self.student.get_courses(), [])

    def test_get_name(self):
        self.assertEqual(self.student.get_name(), "Alice")

    def test_set_name(self):
        self.student.set_name("Bob")
        self.assertEqual(self.student.get_name(), "Bob")

    def test_enroll_course(self):
        course = "CS101"
        # Enroll a new course
        self.assertTrue(course not in self.student.get_courses())
        self.student.enroll_course(course)
        self.assertIn(course, self.student.get_courses())

        # Enrolling the same course again should not duplicate
        self.student.enroll_course(course)
        self.assertEqual(self.student.get_courses().count(course), 1)

    def test_drop_course(self):
        course = "CS101"
        # Dropping a course not enrolled should do nothing
        self.assertFalse(course in self.student.get_courses())
        self.student.drop_course(course)
        self.assertNotIn(course, self.student.get_courses())

        # Enroll first, then drop
        self.student.enroll_course(course)
        self.assertIn(course, self.student.get_courses())
        self.student.drop_course(course)
        self.assertNotIn(course, self.student.get_courses())

    def test_get_courses_returns_copy(self):
        course = "CS101"
        self.student.enroll_course(course)
        courses_copy = self.student.get_courses()
        # Modify the copy
        courses_copy.append("CS102")
        # Original should not change
        self.assertNotIn("CS102", self.student.get_courses())

if __name__ == "__main__":
    unittest.main()
