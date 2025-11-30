
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                      # Default page
    path('students/', views.show_students, name='show_students'),
    path('student/add/', views.add_or_update_student, name='add_student'),
    path('student/edit/<int:id>/', views.add_or_update_student, name='edit_student'),
    path('student/delete/<int:id>/', views.delete_student, name='delete_student'),
    path('student/view/<int:id>/', views.view_student, name='view_student'),
]


