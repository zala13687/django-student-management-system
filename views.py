# from django.shortcuts import render, redirect, get_object_or_404
# from django.urls import reverse
# from django.urls import reverse 
# from django.http import HttpResponse
# from .models import Student
# from .forms import StudentForm

# # Create your views here.
# def student_list(request):
#     students = Student.objects.all()
#     template_name = 'students/students_list.html'
#     context = {'students' : students}
#     return render(request, template_name, context)

# def student_details(request, student_id):
#     student = Student.objects.get(id=student_id)
#     template_name = 'students/details.html'
#     context = {'student': student}
#     return render(request, template_name, context)

# def add_student(request):
#     form = StudentForm()
#     if request.method == 'POST':
#         form = StudentForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('students_list') 
#     template_name = 'students/student_form.html'
#     context = {'form': form}
#     return render(request, template_name, context)

# def edit_student(request, student_id):
#     student = Student.objects.get(id=student_id)
#     form = StudentForm(request.POST or None, instance=student)
#     if request.method == 'POST':
#         if form.is_valid():
#             form.save()
#             return redirect(reverse('students_details', args=(student.id,)))
#     template_name = 'students/update_student.html'
#     context = {'form': form}
#     return render(request, template_name, context)



# # def delete_student(request, student_id):
# #      student = Student.objects.get(id = student_id)
# #      student.delete()
# def delete_student(request, student_id):
#     student = get_object_or_404(Student, id=student_id)
#     student.delete()
#     return redirect('student_list')

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse 
from .models import Student
from .forms import StudentForm


def student_list(request):
    students = Student.objects.all()
    template_name = 'students/students_list.html'
    context = {'students': students}
    return render(request, template_name, context)


def student_details(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    template_name = 'students/details.html'
    context = {'student': student}
    return render(request, template_name, context)


def add_student(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # return redirect('students_list')
            return redirect('student_list')
  # Indented inside if form.is_valid()
    template_name = 'students/student_form.html'
    context = {'form': form}
    return render(request, template_name, context)


def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    form = StudentForm(request.POST or None, request.FILES or None, instance=student)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect(reverse('student_details', args=(student.id,)))
            # return redirect('student_details', student_id=student.id)
    template_name = 'students/update_student.html'
    context = {'form': form}
    return render(request, template_name, context)


# def edit_student(request, student_id):
#     student = get_object_or_404(Student, id=student_id)

#     form = StudentForm(
#         request.POST or None,
#         request.FILES or None,
#         instance=student
#     )

#     if request.method == 'POST':
#         if form.is_valid():
#             form.save()
#             return redirect('student_details', student_id=student.id)

#     template_name = 'students/update_student.html'
#     context = {'form': form}

#     return render(request, template_name, context)


def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    # return redirect('students_list')
    return redirect('student_list')

    #   # Matched with add_student (verify against urls.py)


