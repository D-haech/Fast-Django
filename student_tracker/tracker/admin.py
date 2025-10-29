from django.contrib import admin
from .models import Student, ProgressRecord, Subject
# Register your models here.
admin.site.register(Student)
admin.site.register(ProgressRecord)
admin.site.register(Subject)
