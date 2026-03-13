import unittest
import sys

sys.path.append(r"C:\Users\laf28\OneDrive\Documents\GitHub\002-2-intro-objects-lilyyyy-cmyk\src")

from Student import Student #type: ignore
from Course import Course #type: ignore

class TestCourse(unittest.TestCase):

    def setUp(self):
        """Create a fresh Course and some Students before each test"""
        self.course = Course("CS101", "Intro to CS", 2)
        self.student1 = Student("001", "Alice")
        self.student2 = Student("002", "Bob")
        self.student3 = Student("003", "Charlie")  # For capacity testing

    # --- Initialization and getters ---
    def test_initialization(self):
        self.assertEqual(self.course.get_code(), "CS101")
        self.assertEqual(self.course.get_title(), "Intro to CS")
        self.assertEqual(self.course.get_capacity(), 2)
        self.assertEqual(self.course.get_students(), [])

    # --- Setters ---
    def test_set_code_title_capacity(self):
        self.course.set_code("CS102")
        self.assertEqual(self.course.get_code(), "CS102")

        self.course.set_title("Data Structures")
        self.assertEqual(self.course.get_title(), "Data Structures")

        self.course.set_capacity(5)
        self.assertEqual(self.course.get_capacity(), 5)

        # Cannot reduce capacity below current enrollment
        self.course.enroll_student(self.student1)
        self.course.enroll_student(self.student2)
        with self.assertRaises(ValueError):
            self.course.set_capacity(1)

    # --- Enrollment ---
    def test_enroll_student(self):
        # Enroll first student
        result = self.course.enroll_student(self.student1)
        self.assertTrue(result)
        self.assertIn(self.student1, self.course.get_students())

        # Enroll second student
        result = self.course.enroll_student(self.student2)
        self.assertTrue(result)
        self.assertIn(self.student2, self.course.get_students())

        # Attempt to enroll third student should fail (capacity)
        result = self.course.enroll_student(self.student3)
        self.assertFalse(result)
        self.assertNotIn(self.student3, self.course.get_students())

        # Attempt to enroll duplicate
        result = self.course.enroll_student(self.student1)
        self.assertFalse(result)
        self.assertEqual(self.course.get_students().count(self.student1), 1)

    def test_drop_student(self):
        # Dropping a student not enrolled
        result = self.course.drop_student(self.student1)
        self.assertFalse(result)

        # Enroll then drop
        self.course.enroll_student(self.student1)
        self.assertIn(self.student1, self.course.get_students())
        result = self.course.drop_student(self.student1)
        self.assertTrue(result)
        self.assertNotIn(self.student1, self.course.get_students())

    def test_get_students_returns_copy(self):
        self.course.enroll_student(self.student1)
        students_copy = self.course.get_students()
        # Modify the copy
        students_copy.append(self.student2)
        # Original list should not change
        self.assertNotIn(self.student2, self.course.get_students())

if __name__ == "__main__":
    unittest.main()
