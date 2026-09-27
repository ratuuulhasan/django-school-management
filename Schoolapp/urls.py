from django.urls import path
from Schoolapp import views
from Schoolapp.views import *

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('students/', students, name='students'),
    path('admission/', admission, name='admission'),
    path('result/', result, name='result'),
    path('profile/', profile, name='profile'),
    path('portfolio/', portfolio, name='portfolio'),
    path('add_student/', add_student, name='add_student'),
    path('update-student/<int:id>/',update_student, name='update_student'),
    path('delete-student/<int:id>/',delete_student, name='delete_student'),
    path("students-list/", student_list, name="student-list"),
    path("students-detail/<int:pk>/", student_detail, name="student-detail"),
]