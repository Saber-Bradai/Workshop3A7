from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.models import Appointment
from .models import Doctor, Patient, Speciality, User


class AppointmentInline(admin.TabularInline):
    model = Appointment
    fields = ("patient", "appointment_date", "duration_minutes", "status")
    autocomplete_fields = ("patient",)
    extra = 0


@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Identité", {"fields": ("first_name", "last_name", "email")}),
    )
    list_display = ("username", "first_name", "last_name", "email", "is_staff", "is_active")
    list_filter = ("is_staff", "is_superuser", "is_active", "groups")
    search_fields = ("username", "first_name", "last_name", "email")
    ordering = ("username",)


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Identité", {"fields": ("first_name", "last_name", "email")}),
        ("Informations professionnelles", {
            "fields": ("license_number", "phone", "specialities"),
        }),
    )
    fieldsets = UserAdmin.fieldsets + (
        ("Informations professionnelles", {
            "fields": ("license_number", "phone", "specialities"),
        }),
        ("Dates", {"fields": ("created_at", "updated_at")}),
    )
    readonly_fields = ("created_at", "updated_at")
    inlines = (AppointmentInline,)
    list_display = ("username", "first_name", "last_name", "license_number", "phone", "is_active")
    list_filter = ("is_active", "specialities")
    search_fields = ("username", "first_name", "last_name", "email", "license_number", "phone")
    ordering = ("last_name", "first_name")


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Identité", {"fields": ("first_name", "last_name", "email")}),
        ("Informations patient", {"fields": ("national_id", "phone", "birth_date")}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ("Informations patient", {"fields": ("national_id", "phone", "birth_date")}),
        ("Dates", {"fields": ("created_at", "updated_at")}),
    )
    readonly_fields = ("created_at", "updated_at")
    list_display = ("username", "first_name", "last_name", "national_id", "phone", "birth_date", "is_active")
    list_filter = ("is_active", "birth_date")
    search_fields = ("username", "first_name", "last_name", "email", "national_id", "phone")
    ordering = ("last_name", "first_name")


@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at", "updated_at")
    search_fields = ("name",)
    ordering = ("name",)
    readonly_fields = ("created_at", "updated_at")
    fields = ("name", "created_at", "updated_at")
