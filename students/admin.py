from django.contrib import admin
from .models import Student, Guardian, MedicalRecord, Address


class GuardianInline(admin.TabularInline):
    model = Guardian
    extra = 1


class MedicalInline(admin.StackedInline):
    model = MedicalRecord
    extra = 0


class AddressInline(admin.StackedInline):
    model = Address
    extra = 0


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "admission_number",
        "full_name",
        "grade",
        "stream",
        "gender",
        "status",
    )

    search_fields = (
        "admission_number",
        "first_name",
        "last_name",
    )

    list_filter = (
        "grade",
        "stream",
        "gender",
        "status",
    )

    inlines = [
        GuardianInline,
        MedicalInline,
        AddressInline,
    ]