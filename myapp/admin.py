from django.contrib import admin

# Register your models here.
from .models import Employee,Dreamreal,DreamComesTrue
admin.site.register(Dreamreal)
# admin.site.register(DreamComesTrue)

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display=("emp_name","emp_contact","emp_joining_date")
    search_fields = ("emp_name__startswith",)

@admin.register(DreamComesTrue)
class DreamAdmin(admin.ModelAdmin):
    list_display = ("website","name","phonenumber","mail")
    search_fields = ("name__startswith",)
# admin.site.register(Employee)
