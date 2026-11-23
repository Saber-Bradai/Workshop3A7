from django.contrib import admin
from .models import Appointment
#Register your models here.
@admin.action(description="make them confirmed")
def confirmed_appointment(model, request, queryset):
    queryset.update(status="CONFIRMED")

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = [confirmed_appointment]
    list_display = ('reason', 'status', 'duration_minutes', 'appointment_date', 'created_at', 'updated_at')
    list_filter = ('status', 'appointment_date')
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