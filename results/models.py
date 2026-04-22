from django.db import models

class Student(models.Model):
    # Basic student info
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True)
    grade = models.CharField(max_length=10)  # e.g. "10A", "11B"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.roll_number})"

    def get_average(self):
        # Calculate average marks across all subjects
        subjects = self.subject_set.all()
        if not subjects:
            return 0
        total = sum(s.marks for s in subjects)
        return round(total / len(subjects), 1)

    def get_grade_letter(self):
        avg = self.get_average()
        if avg >= 90: return 'A+'
        elif avg >= 80: return 'A'
        elif avg >= 70: return 'B'
        elif avg >= 60: return 'C'
        elif avg >= 50: return 'D'
        else: return 'F'


class Subject(models.Model):
    # Each subject result linked to a student
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)  # e.g. "Math", "Science"
    marks = models.FloatField()              # marks obtained
    total_marks = models.FloatField(default=100)  # out of how much

    def __str__(self):
        return f"{self.student.name} - {self.name}: {self.marks}"

    def get_percentage(self):
        return round((self.marks / self.total_marks) * 100, 1)