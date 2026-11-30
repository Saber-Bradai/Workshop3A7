from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment
#Register your models here.


class DateAppointmentFilter(admin.SimpleListFilter):
    title = "Date de RDV"
    parameter_name = "appointment_date"

    def lookups(self, request, model_admin):
        return (
            ("today", "Today"),
            ("past_7_days", "Past 7 days"),
            ("this_month", "This month"),
            ("this_year", "This year"),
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


@admin.action(description="make them confirmed")
def confirmed_appointment(model, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = [confirmed_appointment]
    list_display = ('reason', 'status', 'duration_minutes', 'appointment_date', 'created_at', 'updated_at')
    list_filter = ('status', 'appointment_date',DateAppointmentFilter)
    list_editable = ('status',)
    search_fields = ('status', 'reason')
    list_per_page = 2
    ordering = ('appointment_date',)
    fieldsets = (
        ('Description', {
            'fields': ('reason', 'prescription', 'status'),
        }),
        ('Date + duration', {
            'fields': ('appointment_date', 'duration_minutes'),
        }),
        ('Patients/Doctors', {
            'fields': ('patient', 'doctor'),
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at'),
        }),
    )
    readonly_fields = ('created_at', 'updated_at')