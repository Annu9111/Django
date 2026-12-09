from django.contrib import admin
from .models import Department,Employees

# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display=["id","first_name","last_name","email","designation","salary","joining_date","is_active"]
    list_filter=["manager"]
    search_fields = ["first_name","email"]
    list_editable=["is_active"]
    list_display_links=["first_name","last_name"]
    ordering = ["id"]

admin.site.register(Department)
admin.site.register(Employees,EmployeeAdmin)