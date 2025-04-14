from django.db import models

# Create your models here.
# users/models.py

from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    role = models.CharField(max_length=20, blank=True, null=True)
    def __str__(self):
        return self.username


class Teacher(CustomUser):
    role = "teacher"
    teacher_id = models.AutoField(primary_key=True)
    school_id = models.ForeignKey('School', on_delete=models.CASCADE, null = True)

    def save(self, *args, **kwargs):
        self.role = 'teacher'
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Teacher'

class Student(CustomUser):
    role = "student"
    YEAR_GROUP_CHOICES = [
        ("1", "Year 1"),
        ("2", "Year 2"),
        ("3", "Year 3"),
        ("4", "Year 4"),
        ("5", "Year 5"),
        ("6", "Year 6"),
    ]

    student_id = models.AutoField(primary_key=True)
    year_group = models.CharField(max_length=1, choices=YEAR_GROUP_CHOICES)
    total_points = models.IntegerField(default=0)
    net_points = models.IntegerField(default=0)
    school_class = models.ForeignKey('SchoolClass', on_delete=models.CASCADE)
    school_id = models.ForeignKey('School', on_delete=models.CASCADE, null=True)

    def save(self, *args, **kwargs):
        self.role = 'student'
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Student'



class Parent(CustomUser):
    role = "parent"
    parent_id = models.AutoField(primary_key=True)

    def save(self, *args, **kwargs):
        self.role = 'parent'
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Parent'

class ParentStudent(models.Model):
    parent_id = models.ForeignKey('Parent', on_delete=models.CASCADE)
    student_id = models.ForeignKey('Student', on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'Parent Student'
        unique_together = ('parent_id', 'student_id')


class SchoolAdmin(CustomUser):
    role = "school_admin"
    school_admin_id = models.AutoField(primary_key=True)
    school_id = models.ForeignKey('School', on_delete=models.CASCADE, null = True)

    def save(self, *args, **kwargs):
        self.role = 'school_admin'
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'School Admin'

class Admin(CustomUser):
    role = "admin"
    admin_id = models.AutoField(primary_key=True)

    def save(self, *args, **kwargs):
        self.role = 'admin'
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Admin'

class SchoolClass(models.Model):
    school_class_id = models.AutoField(primary_key=True)
    class_name = models.CharField(max_length=30)
    school_id = models.ForeignKey('School', on_delete=models.CASCADE, null = True)

    def __str__(self):
        return self.class_name

    class Meta:
        verbose_name = 'School Class'

class ClassTeacher(models.Model):
    class_teacher_id = models.AutoField(primary_key=True)
    teacher_id = models.ForeignKey('Teacher', on_delete=models.CASCADE, null=True)
    school_class_id = models.ForeignKey('SchoolClass', on_delete=models.CASCADE, null=True)

    class Meta:
        verbose_name = 'Class Teacher'
        unique_together = ('teacher_id', 'school_class_id')

class School(models.Model):
    school_id = models.AutoField(primary_key=True)
    school_name = models.CharField(max_length=30)
    school_postcode = models.CharField(max_length=30)

    class Meta:
        verbose_name = 'School'

    def __str__(self):
        return self.school_name