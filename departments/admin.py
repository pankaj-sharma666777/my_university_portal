from django.contrib import admin
from .models import dep_info,departmentreview,hod,colleges


# Register your models here.
class DepartmentReviewInline(admin.TabularInline):
    model =departmentreview
    extra=2

class DepInfoAdmin(admin.ModelAdmin):
    list_display =('name', 'type','date_of_establish')
    inlines =[DepartmentReviewInline]


# class CollegeAdmin(admin.ModelAdmin):
    # list_display =('coll_name', 'location', 'program')
    # filter_horizontal  = ('program',)  

class CollegeAdmin(admin.ModelAdmin):
    list_display = ('coll_name', 'location', 'get_programs')

    def get_programs(self, obj):
        return ", ".join([p.name for p in obj.program.all()])
    
    get_programs.short_description = "Program"    

class HODAdmin(admin.ModelAdmin):
    list_display = ('college','department','join_date','hod_name')



admin.site.register(dep_info, DepInfoAdmin)
admin.site.register(colleges,CollegeAdmin)
admin.site.register(hod,HODAdmin)

