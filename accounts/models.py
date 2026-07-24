from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Roles(models.TextChoices):
        ADMIN = "ADMIN", "Administrator"
        PRINCIPAL = "PRINCIPAL", "Principal"
        DEPUTY = "DEPUTY", "Deputy Principal"
        TEACHER = "TEACHER", "Teacher"
        PARENT = "PARENT", "Parent"
        STUDENT = "STUDENT", "Student"
        ACCOUNTANT = "ACCOUNTANT", "Accountant"
        LIBRARIAN = "LIBRARIAN", "Librarian"
        RECEPTIONIST = "RECEPTIONIST", "Receptionist"

    role = models.CharField(
        max_length=30,
        choices=Roles.choices,
        default=Roles.STUDENT
    )

    phone = models.CharField(max_length=20, blank=True)

    national_id = models.CharField(
        max_length=30,
        blank=True
    )

    profile_photo = models.ImageField(
        upload_to="profiles/",
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.username} ({self.role})"