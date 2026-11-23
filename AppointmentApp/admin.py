
from django.contrib import admin
from .models import Appointement
from AccountApp.models import Doctor

class DoctorPerso(admin.StackedInline):
    
        model=Doctor
    

@admin.register(Appointement)
class AppointementAdminPerso(admin.ModelAdmin):

    list_display = (
        'reason',
        'status',
        'duration_minutes',
        'appointement_date'
    )

    list_filter = ('status', 'appointement_date')

    list_editable = ('appointement_date',)

    search_fields = ('status', 'reason')

    list_per_page = 2

    ordering = ('appointement_date',)

    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status')
        }),

        ('Date + duration', {
            'fields': ('appointement_date', 'duration_minutes')
        }),

        ('Patients/Doctors', {
            'fields': ('doctor', 'patient')
        }),
    )

    readonly_fields = ('created_at', 'update_at')
