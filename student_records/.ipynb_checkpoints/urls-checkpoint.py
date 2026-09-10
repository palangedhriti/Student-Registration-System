from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),                        # dashboard
    path("students/", views.student_list, name="student_list"),  # list of students
    path("add/", views.add_student, name="add_student"),         # add student form
    path("search/", views.search_student, name="search_student"), # search page
    path("high-scorers/", views.high_scorers, name="high_scorers"), # high scorers
    path("edit/<int:id>/", views.edit_student, name="edit_student"), # edit student
    path('delete/<int:id>/', views.delete_student, name='delete_student'),   # other paths like add_student, edit_student, etc.
]
