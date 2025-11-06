from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    # TODO: Add path for the student list view
    path('', views.home, name='home'),
    path('students/', views.students, name='students'),
    path('students/student_details/<int:id>', views.student_details, name='student_details'),
]
