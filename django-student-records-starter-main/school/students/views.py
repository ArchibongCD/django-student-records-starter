from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Student
# from .models import Student

# TODO: Create a view function to display all students.
# Use Student.objects.all() to fetch data.
# Pass it into a template (student_list.html).
def home(request):
    template = loader.get_template('home.html')
    
    return HttpResponse(template.render())

def students(request):
    students_data = Student.objects.all()
    template = loader.get_template("all_students.html")
    context = {
        'mystudent_data' : students_data,
    }
    
    return HttpResponse(template.render(context, request))

def student_details(request, id):
    students_data = Student.objects.get(id=id)
    template = loader.get_template('student_details.html')
    context = {
        'mystudent_data': students_data,
    }
    return HttpResponse(template.render(context, request))

