from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment
#Register your models here.


class DateAppointmentFilter(admin.SimpleListFilter):
    title = "Date du rendez-vous"
    parameter_name = "appointment_date"

    def lookups(self, request, model_admin):
        return (
            ("today", "Aujourd'hui"),
            ("past_7_days", "7 derniers jours"),
            ("this_month", "Ce mois"),
            ("this_year", "Cette année"),
        )

    def queryset(self, request, queryset):
        if self.value() == "today":
            return queryset.filter(appointment_date__date=timezone.localdate())
        if self.value() == "past_7_days":
            now = timezone.now()
            return queryset.filter(appointment_date__range=(now - timedelta(days=7), now))
        if self.value() == "this_month":
            today = timezone.localdate()
            return queryset.filter(
                appointment_date__year=today.year,
                appointment_date__month=today.month,
            )
        if self.value() == "this_year":
            return queryset.filter(appointment_date__year=timezone.localdate().year)


@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirmed_appointment(model, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = [confirmed_appointment]
    list_display = (
        "reason",
        "patient",
        "doctor",
        "appointment_date",
        "duration_minutes",
        "status",
        "created_at",
    )
    list_filter = ("status", DateAppointmentFilter)
    list_editable = ('status',)
    search_fields = (
        "reason",
        "patient__username",
        "patient__first_name",
        "patient__last_name",
        "doctor__username",
        "doctor__first_name",
        "doctor__last_name",
    )
    autocomplete_fields = ("patient", "doctor")
    list_select_related = ("patient", "doctor")
    date_hierarchy = "appointment_date"
    list_per_page = 25
    ordering = ("-appointment_date",)
    fieldsets = (
        ("Détails du rendez-vous", {
            "fields": ("reason", "prescription", "status"),
        }),
        ("Planification", {
            "fields": ("appointment_date", "duration_minutes"),
        }),
        ("Participants", {
            "fields": ("patient", "doctor"),
        }),
        ("Suivi", {
            "fields": ("created_at", "updated_at"),
        }),
    )
    readonly_fields = ("created_at", "updated_at")