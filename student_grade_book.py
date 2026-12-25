"""Student Grade Book: manage students, courses, marks, and grades."""

import json
from pathlib import Path
from typing import Dict, List, Optional


GRADE_TABLE = [
    (90, "A+"),
    (80, "A"),
    (70, "B"),
    (60, "C"),
    (50, "D"),
    (0, "F"),
]


class Course:
    """A course stores its name and a student's marks for that course."""

    def __init__(self, name: str, marks: Optional[List[float]] = None):
        if not name.strip():
            raise ValueError("Course name cannot be empty.")
        self.name = name.strip()
        self.marks = []
        for mark in marks or []:
            self.add_mark(mark)

    def add_mark(self, mark: float) -> None:
        """Add a mark between 0 and 100."""
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise ValueError("Mark must be a number.")
        if not 0 <= mark <= 100:
            raise ValueError("Mark must be between 0 and 100.")
        self.marks.append(float(mark))

    def average(self) -> Optional[float]:
        """Return the average mark, or None when no marks exist."""
        if not self.marks:
            return None
        return sum(self.marks) / len(self.marks)

    def to_dict(self) -> dict:
        return {"name": self.name, "marks": self.marks}

    @classmethod
    def from_dict(cls, data: dict) -> "Course":
        return cls(data["name"], data.get("marks", []))


class Student:
    """A student owns a collection of courses."""

    def __init__(self, student_id: str, name: str):
        if not student_id.strip() or not name.strip():
            raise ValueError("Student ID and name cannot be empty.")
        self.student_id = student_id.strip()
        self.name = name.strip()
        self.courses: Dict[str, Course] = {}

    def add_course(self, course: Course) -> None:
        if not isinstance(course, Course):
            raise TypeError("course must be a Course object.")
        key = course.name.casefold()
        if key in self.courses:
            raise ValueError(f"Course '{course.name}' already exists.")
        self.courses[key] = course

    def add_mark(self, course_name: str, mark: float) -> None:
        key = course_name.casefold()
        if key not in self.courses:
            raise KeyError(f"Course '{course_name}' was not found.")
        self.courses[key].add_mark(mark)

    def average(self) -> Optional[float]:
        """Average all recorded marks across this student's courses."""
        averages = [course.average() for course in self.courses.values()]
        averages = [value for value in averages if value is not None]
        if not averages:
            return None
        # Each recorded mark has equal weight.
        all_marks = [mark for course in self.courses.values() for mark in course.marks]
        return sum(all_marks) / len(all_marks)

    def grade(self) -> str:
        avg = self.average()
        if avg is None:
            return "N/A"
        for minimum, grade in GRADE_TABLE:
            if avg >= minimum:
                return grade
        return "F"

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "courses": [course.to_dict() for course in self.courses.values()],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        student = cls(data["student_id"], data["name"])
        for course_data in data.get("courses", []):
            student.add_course(Course.from_dict(course_data))
        return student


class GradeBook:
    """Collection of students with JSON save/load support."""

    def __init__(self):
        self.students: Dict[str, Student] = {}

    def add_student(self, student: Student) -> None:
        if not isinstance(student, Student):
            raise TypeError("student must be a Student object.")
        if student.student_id in self.students:
            raise ValueError(f"Student ID '{student.student_id}' already exists.")
        self.students[student.student_id] = student

    def get_student(self, student_id: str) -> Student:
        try:
            return self.students[student_id]
        except KeyError:
            raise KeyError(f"Student ID '{student_id}' was not found.") from None

    def save(self, file_path: str = "data/grade_book.json") -> None:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = [student.to_dict() for student in self.students.values()]
        path.write_text(json.dumps(payload, indent=4), encoding="utf-8")

    @classmethod
    def load(cls, file_path: str = "data/grade_book.json") -> "GradeBook":
        path = Path(file_path)
        book = cls()
        if not path.exists():
            return book
        payload = json.loads(path.read_text(encoding="utf-8"))
        for student_data in payload:
            book.add_student(Student.from_dict(student_data))
        return book

    def report(self) -> str:
        lines = ["STUDENT GRADE BOOK", "-" * 52]
        for student in self.students.values():
            avg = student.average()
            average_text = f"{avg:.2f}" if avg is not None else "N/A"
            lines.append(
                f"{student.student_id} | {student.name} | "
                f"Average: {average_text} | Grade: {student.grade()}"
            )
        return "\n".join(lines)


def create_sample_grade_book() -> GradeBook:
    """Create a small sample grade book for demonstration."""
    book = GradeBook()
    student = Student("S001", "Ananya")
    student.add_course(Course("Python"))
    student.add_course(Course("Mathematics"))
    student.add_mark("Python", 92)
    student.add_mark("Python", 86)
    student.add_mark("Mathematics", 78)
    book.add_student(student)
    return book


if __name__ == "__main__":
    grade_book = create_sample_grade_book()
    print(grade_book.report())
    grade_book.save()
    print("\nSaved data to data/grade_book.json")
