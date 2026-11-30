from django.contrib import admin
from .models import Appointement
from AccountApp.models import Doctor
from django.utils import timezone
from datetime import timedelta


class DateAppointementFilter(admin.SimpleListFilter):
    title = 'date du rdv'
    parameter_name = 'filter'

    def lookups(self, request, model_admin):
        return [
            ('today', 'Today'),
            ('upcoming', 'Upcoming Appointement'),
            ('week', 'This week')
        ]

    def queryset(self, request, queryset):
        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(appointement_date__date=today)

        if self.value() == 'upcoming':
            return queryset.filter(appointement_date__date__gt=today)

        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)

            return queryset.filter(
                appointement_date__range=(start, end)
            )

        return queryset


class DoctorPerso(admin.StackedInline):
    model = Doctor


@admin.register(Appointement)
class AppointementAdminPerso(admin.ModelAdmin):

    list_display = (
        'reason',
        'status',
        'duration_minutes',
        'appointement_date'
    )

    list_filter = (DateAppointementFilter, 'status')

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
