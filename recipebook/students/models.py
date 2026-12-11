from django.db import models

class Student(models.Model):
    student_id = models.CharField(max_length=50)
    program = models.CharField(max_length=50)
    academic_year = models.SmallIntegerField(default=0)
    study_hours_per_week = models.SmallIntegerField(default=0)
    attendance_percent = models.SmallIntegerField(default=0)
    assignment_score = models.SmallIntegerField(default=0)
    midterm_score = models.SmallIntegerField(default=0)
    final_exam_score = models.SmallIntegerField(default=0)
    overall_score = models.FloatField(default=0)
    grade = models.CharField(max_length=1)