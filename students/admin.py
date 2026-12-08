from django.contrib import admin
from .models import Students


class StudentAdmin(admin.ModelAdmin):
    list_display=["first_name","last_name","age","grade"]
# Register your models here.

admin.site.register(Students,StudentAdmin)

