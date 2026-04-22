from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),           # home dashboard
    path('students/', views.student_list, name='student_list'),       # all students
    path('students/add/', views.add_student, name='add_student'),     # add new student
    path('students/<int:pk>/', views.student_detail, name='student_detail'),  # one student
    path('students/<int:pk>/delete/', views.delete_student, name='delete_student'),  # delete
    path('students/<int:pk>/add-subject/', views.add_subject, name='add_subject'),   # add subject
]