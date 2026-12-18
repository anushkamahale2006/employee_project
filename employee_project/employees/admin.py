from django.contrib import admin
from .models import Employee


# Register your models here.
admin.site.register(Employee)
admin.site.site_header = "Employee Management Admin"
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "department", "salary",)
    list_filter = ("department", "name", "email",)
    search_fields = ("name", "email", "department", "salary",)
    