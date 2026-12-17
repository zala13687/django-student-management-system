from django.urls import path
from . import views
urlpatterns = [
    path('list/',views.student_list, name = "student_list"),
    path('<int:student_id>/details/',views.student_details, name = 'student_details'),
    path('add/',views.add_student, name = "add_student"),
    path('<int:student_id>/edit/',views.edit_student, name = "edit_student"),
    path('<int:student_id>/delete/',views.delete_student, name = 'delete_student'),
    
]