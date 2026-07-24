from django.db import models
from academics.models import Grade, Stream


class Student(models.Model):

    GENDER_CHOICES = (
        ("Male", "Male"),
        ("Female", "Female"),
    )

    STATUS_CHOICES = (
        ("Active", "Active"),
        ("Transferred", "Transferred"),
        ("Graduated", "Graduated"),
        ("Inactive", "Inactive"),
    )

    admission_number = models.CharField(
    max_length=30,
    unique=True,
    blank=True
   )
        
    upi_number = models.CharField(
        max_length=30,
        unique=True,
        blank=True,
        null=True
    )

    first_name = models.CharField(max_length=50)

    middle_name = models.CharField(
        max_length=50,
        blank=True
    )

    last_name = models.CharField(max_length=50)

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    date_of_birth = models.DateField()

    birth_certificate_number = models.CharField(
        max_length=30,
        blank=True
    )

    photo = models.ImageField(
        upload_to="students/photos/",
        blank=True,
        null=True
    )

    grade = models.ForeignKey(
        Grade,
        on_delete=models.PROTECT
    )

    stream = models.ForeignKey(
        Stream,
        on_delete=models.PROTECT
    )

    admission_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Active"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["admission_number"]

    @property
    def full_name(self):
        return f"{self.first_name} {self.middle_name} {self.last_name}".replace("  ", " ")

    def __str__(self):
        return f"{self.admission_number} - {self.full_name}"



class Guardian(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="guardians"
    )

    name = models.CharField(max_length=100)

    relationship = models.CharField(max_length=30)

    phone = models.CharField(max_length=20)

    email = models.EmailField(
        blank=True
    )

    occupation = models.CharField(
        max_length=100,
        blank=True
    )

    def __str__(self):
        return f"{self.name} ({self.relationship})"



class MedicalRecord(models.Model):

    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE
    )

    blood_group = models.CharField(
        max_length=5,
        blank=True
    )

    allergies = models.TextField(
        blank=True
    )

    disability = models.TextField(
        blank=True
    )

    special_needs = models.TextField(
        blank=True
    )

    medical_notes = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.student.full_name


class Address(models.Model):

    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE
    )

    county = models.CharField(max_length=100)

    sub_county = models.CharField(max_length=100)

    ward = models.CharField(max_length=100)

    village = models.CharField(
        max_length=100,
        blank=True
    )

    postal_address = models.CharField(
        max_length=100,
        blank=True
    )

    def __str__(self):
        return self.student.full_name            