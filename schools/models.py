from django.db import models
from django.contrib.auth.models import AbstractUser


def get_default_student():
    return Student.objects.first().id  # Use the first student as default

# Custom User Model
class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
        ('parent', 'Parent'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='admin')

    def __str__(self):
        return self.username

# Student Model
class Student(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    class_name = models.CharField(max_length=50)
    parent_name = models.CharField(max_length=100)
    parent_contact = models.CharField(max_length=20)
    location = models.CharField(max_length=200)
    subjects = models.TextField()

    def __str__(self):
        return f"{self.user.username} - {self.class_name}"

# Teacher Model
class Teacher(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    contact = models.CharField(max_length=20)
    location = models.CharField(max_length=200)
    subjects_taught = models.TextField()
    class_headed = models.CharField(max_length=50, null=True, blank=True)
    has_permissions = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.subjects_taught}"

# Parent Model
class Parent(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    contact = models.CharField(max_length=20)
    location = models.CharField(max_length=200)
    child = models.ForeignKey(Student, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} - Parent of {self.child.user.username}"

#Exam model

class Exam(models.Model):
    student = models.ForeignKey('Student', on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)  # Assuming subject is stored as a string
    class_name = models.CharField(max_length=100)
    mid_term_marks = models.IntegerField(null=True, blank=True)
    end_term_marks = models.IntegerField(null=True, blank=True)
    date = models.DateField()

    def __str__(self):
        return f"{self.student.user.username} - {self.subject} ({self.class_name})"


class Timetable(models.Model):
    class_name = models.CharField(max_length=50)
    subject = models.CharField(max_length=255)
    day = models.CharField(max_length=20)
    time = models.TimeField()

    def __str__(self):
        return f"{self.class_name} - {self.subject} ({self.day})"

# Fee Structure
class FeeStructure(models.Model):
    class_name = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
        return f"{self.class_name} - ${self.amount}"

# News and Events
class NewsEvent(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    date = models.DateField()

    def __str__(self):
        return self.title

# School Infrastructure
class Infrastructure(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='infrastructure/')
    description = models.TextField()

    def __str__(self):
        return self.name

class Marks(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)  # Store subject name
    score = models.IntegerField(null=True, blank=True)  # Allow marks to be optional
    date_submitted = models.DateTimeField(auto_now=True)  # Auto-update on edits

    class Meta:
        unique_together = ('student', 'subject')  # Ensures one entry per subject per student

    def __str__(self):
        return f"{self.student.user.username} - {self.subject}: {self.score}"
   