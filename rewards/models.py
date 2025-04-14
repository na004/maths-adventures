from django.db import models

# Create your models here.

from users.models import Student, Teacher, ClassTeacher, SchoolClass

class AvatarAnimal(models.Model):
    animal_name = models.CharField(max_length=100, primary_key=True)
    animal_image = models.FileField(upload_to='avatars/animals/')
    price = models.IntegerField(default=0)

    def __str__(self):
        return self.animal_name

class AvatarBackground(models.Model):
    background_name = models.CharField(max_length=100, primary_key=True)
    background_image = models.FileField(upload_to='avatars/backgrounds/')
    price = models.IntegerField(default=0)

    def __str__(self):
        return self.background_name

class StudentCurrentAvatar(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    animal = models.ForeignKey(AvatarAnimal, on_delete=models.CASCADE)
    background = models.ForeignKey(AvatarBackground, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.student.username}'s Avatar"

class StudentAnimal(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    animal = models.ForeignKey(AvatarAnimal, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.student.username}'s Animal"

class StudentBackground(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    background = models.ForeignKey(AvatarBackground, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.student.username}'s Background"