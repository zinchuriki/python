from unittest import TestCase
from exercise import student_grades


class Evaluate(TestCase):

    def test_student_grades(self):
        self.assertEqual(
            student_grades["Harry"],
            "Exceeds Expectations",
            "Harry should have grade Exceeds Expectations",
        )
        self.assertEqual(
            student_grades["Ron"], "Acceptable", "Ron should have grade Acceptable"
        )
        self.assertEqual(
            student_grades["Hermione"],
            "Outstanding",
            "Hermione should have grade Outstanding",
        )
        self.assertEqual(
            student_grades["Draco"], "Acceptable", "Draco should have grade Acceptable"
        )
        self.assertEqual(
            student_grades["Neville"], "Fail", "Neville should have grade Fail"
        )
