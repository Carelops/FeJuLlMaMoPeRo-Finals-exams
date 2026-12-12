"""Business logic for the Student Management System (no GUI code here)."""

PASSING_AVERAGE = 75.0
SUBJECTS = ("Math", "Science", "English", "Programming")


class Student:
    """A single student and their grades."""

    def __init__(self, student_id, name, department, year, scores):
        """Validate the input and create a student.

        scores is a dict of {subject: grade}; grades may be strings.
        Raises ValueError with a readable message if any input is invalid.
        """
        student_id = student_id.strip()
        name = name.strip()
        if not student_id or not name or not department or not year:
            raise ValueError("Student ID, name, department and year "
                             "are all required.")

        self.student_id = student_id
        self.name = name
        self.department = department
        self.year = year
        self.scores = {
            subject: self._parse_score(subject, value)
            for subject, value in scores.items()
        }
        if not self.scores:
            raise ValueError("At least one grade is required.")

    @staticmethod
    def _parse_score(subject, value):
        """Convert one grade to a float between 0 and 100."""
        try:
            score = float(value)
        except ValueError:
            raise ValueError(f"{subject} grade must be a number.") from None
        if not 0 <= score <= 100:
            raise ValueError(f"{subject} grade must be from 0 to 100.")
        return score

    def calculate_average(self):
        """Return the average of all grades."""
        return sum(self.scores.values()) / len(self.scores)

    def get_status(self):
        """Return 'Pass' or 'Fail' based on the average."""
        if self.calculate_average() >= PASSING_AVERAGE:
            return "Pass"
        return "Fail"
