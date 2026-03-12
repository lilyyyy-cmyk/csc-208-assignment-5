import unittest
import requests
import subprocess
import time
import uuid


BASE_URL = "http://localhost:5000"


class TestRegistrarAPI(unittest.TestCase):

    def unique_id(self):
        return uuid.uuid4().hex[:6]

    def test_homepage(self):
        r = requests.get(f"{BASE_URL}/")

        self.assertEqual(r.status_code, 200)
        self.assertIn("<html", r.text.lower())

    def test_create_student(self):
        sid = "S" + self.unique_id()

        r = requests.get(
            f"{BASE_URL}/create_student",
            params={"sid": sid, "name": "Alice"}
        )

        data = r.json()

        self.assertEqual(data["status"], "success")

    def test_remove_student(self):
        sid = "S" + self.unique_id()

        r = requests.get(
            f"{BASE_URL}/create_student",
            params={"sid": sid, "name": "Alice"}
        )

        data = r.json()

        self.assertEqual(data["status"], "success")

        r = requests.get(
            f"{BASE_URL}/remove_student",
            params={"sid": sid}
        )

        data = r.json()
        self.assertEqual(data["status"], "success")

    def test_duplicate_student(self):
        sid = "S" + self.unique_id()

        requests.get(
            f"{BASE_URL}/create_student",
            params={"sid": sid, "name": "Bob"}
        )

        r = requests.get(
            f"{BASE_URL}/create_student",
            params={"sid": sid, "name": "Bob"}
        )

        data = r.json()

        self.assertEqual(data["status"], "error")

    def test_create_course(self):
        code = "CSC" + self.unique_id()

        r = requests.get(
            f"{BASE_URL}/create_course",
            params={
                "code": code,
                "title": "Intro",
                "capacity": 2
            }
        )

        data = r.json()

        self.assertEqual(data["status"], "success")

    def test_remove_course(self):
        code = "CSC" + self.unique_id()

        r = requests.get(
            f"{BASE_URL}/create_course",
            params={
                "code": code,
                "title": "Intro",
                "capacity": 2
            }
        )

        data = r.json()

        self.assertEqual(data["status"], "success")

        r = requests.get(
            f"{BASE_URL}/remove_course",
            params={
                "code": code
            }
        )

        data = r.json()

        self.assertEqual(data["status"], "success")

    def test_enroll_student(self):
        sid = "S" + self.unique_id()
        code = "CSC" + self.unique_id()

        requests.get(
            f"{BASE_URL}/create_student",
            params={"sid": sid, "name": "Alex"}
        )

        requests.get(
            f"{BASE_URL}/create_course",
            params={"code": code, "title": "CS", "capacity": 2}
        )

        r = requests.get(
            f"{BASE_URL}/enroll",
            params={"sid": sid, "code": code}
        )

        data = r.json()

        self.assertEqual("success", data["status"])

    def test_capacity_limit(self):
        code = "CSC" + self.unique_id()

        requests.get(
            f"{BASE_URL}/create_course",
            params={"code": code, "title": "CS", "capacity": 1}
        )

        sid1 = "S" + self.unique_id()
        sid2 = "S" + self.unique_id()

        requests.get(f"{BASE_URL}/create_student", params={"sid": sid1, "name": "A"})
        requests.get(f"{BASE_URL}/create_student", params={"sid": sid2, "name": "B"})

        requests.get(
            f"{BASE_URL}/enroll",
            params={"sid": sid1, "code": code}
        )

        r = requests.get(
            f"{BASE_URL}/enroll",
            params={"sid": sid2, "code": code}
        )

        data = r.json()

        self.assertEqual(data["status"], "error")

    def test_drop_student(self):
        sid = "S" + self.unique_id()
        code = "CSC" + self.unique_id()

        requests.get(f"{BASE_URL}/create_student", params={"sid": sid, "name": "Sam"})
        requests.get(f"{BASE_URL}/create_course", params={"code": code, "title": "CS", "capacity": 2})

        requests.get(f"{BASE_URL}/enroll", params={"sid": sid, "code": code})

        r = requests.get(
            f"{BASE_URL}/drop",
            params={"sid": sid, "code": code}
        )

        data = r.json()

        self.assertEqual("success", data["status"])

    def test_get_students(self):
        r = requests.get(f"{BASE_URL}/get_students")

        data = r.json()

        self.assertEqual(data["status"], "success")
        self.assertIn("students", data)

    def test_get_courses(self):
        r = requests.get(f"{BASE_URL}/get_courses")

        data = r.json()

        self.assertEqual(data["status"], "success")
        self.assertIn("courses", data)