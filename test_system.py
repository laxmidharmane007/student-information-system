
import unittest
from unittest.mock import patch

from registration import add_student
from deletion import delete_student


class StudentSystemTest(unittest.TestCase):

    def setUp(self):
        self.students = [
            {
                "USN": "1KS24CS001",
                "Name": "Rahul",
                "Department": "CSE",
                "Semester": "3",
                "Email": "rahul@gmail.com"
            }
        ]

    @patch("builtins.input", side_effect=[
        "1KS24CS002",
        "Priya",
        "CSE",
        "3",
        "priya@gmail.com"
    ])
    def test_add_student(self, mock_input):
        add_student(self.students)
        self.assertEqual(len(self.students), 2)

    @patch("builtins.input", return_value="1KS24CS001")
    def test_delete_student(self, mock_input):
        delete_student(self.students)
        self.assertEqual(len(self.students), 0)

    def test_student_details(self):
        self.assertEqual(self.students[0]["Name"], "Rahul")


if __name__ == "__main__":
    unittest.main()
