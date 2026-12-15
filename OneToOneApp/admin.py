"""from django.contrib import admin

from OneToOneApp.models import student, course

admin.site.register(student)
admin.site.register(course)"""

from django.contrib import admin

from OneToOneApp.models import student,course
class studentAdmin(admin.ModelAdmin):
    list_display = ['id','name','marks','city']
class courseAdmin(admin.ModelAdmin):
    list_display = ['id','student','course_name','fees']

admin.site.register(student,studentAdmin)
admin.site.register(course,courseAdmin)

