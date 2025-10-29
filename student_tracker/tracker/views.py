from django.shortcuts import render
from .models import Student, ProgressRecord, Subject
from django.views.generic import ListView, DetailView

# Create your views here.

class StudentListView(ListView):
    model = Student
    template_name = 'tracker/student_list.html'
    context_object_name = 'students'


class StudentDetailView(DetailView):
    model=Student
    template_name = 'tracker/student_detail.html'
    context_object_name = 'student'
    
    def get_context_data(self, **kwargs):
            context = super().get_context_data(**kwargs)
            context["records"] = ProgressRecord.objects.filter(student=self.object)
            return super().get_context_data(**kwargs) 

