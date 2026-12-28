from django.contrib import admin
from .models import Maestro, Alumno, Clase

# Register your models here.
class MaestroAdmin(admin.ModelAdmin):
    list_display = ["matricula", "first_name", "last_name"]
    exclude = ["matricula"]

admin.site.register(Maestro, MaestroAdmin)

class AlumnoAdmin(admin.ModelAdmin):
    list_display = ["matricula", "first_name", "last_name"]
    exclude = ["matricula"]

admin.site.register(Alumno, AlumnoAdmin)

admin.site.register(Clase)