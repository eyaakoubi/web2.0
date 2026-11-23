from django.contrib import admin
from .models import *
from AppointmentApp.models import Appointement

# Register your models here.
admin.site.register(User)

class AppointmentStacked(admin.StackedInline):
    model=Appointement

class DoctorPersoClass(admin.ModelAdmin):
    inlines=[AppointmentStacked,]

admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Speciality)
