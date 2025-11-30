from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student

# Home page (Add / Edit form)
def home(request):
    return render(request, 'home.html')


# Show all students
def show_students(request):
    students = Student.objects.all()
    return render(request, 'show_students.html', {'students': students})


# Add or Update student
def add_or_update_student(request, id=None):
    student = get_object_or_404(Student, id=id) if id else None

    if request.method == 'POST':
        studentid = request.POST.get('studentid')
        name = request.POST.get('name')
        email = request.POST.get('email')
        mobileno = request.POST.get('mobileno')
        department = request.POST.get('department')
        semester = request.POST.get('semester')
        course_duration = request.POST.get('course_duration')
        collegefees = request.POST.get('collegefees')
        examfees = request.POST.get('examfees')
        totalfees = request.POST.get('totalfees')
        payment = request.POST.get('payment')

        if student:
            # ✅ Update existing student
            student.studentid = studentid
            student.name = name
            student.email = email
            student.mobileno = mobileno
            student.department = department
            student.semester = semester
            student.course_duration = course_duration
            student.collegefees = collegefees
            student.examfees = examfees
            student.totalfees = totalfees
            student.payment = payment
            student.save()
            messages.success(request, "Student updated successfully!")
        else:
            # ✅ Check duplicate Student ID
            if Student.objects.filter(studentid=studentid).exists():
                messages.error(request, "Student ID already exists.")
                return redirect('add_student')

            # ✅ Add new student
            Student.objects.create(
                studentid=studentid,
                name=name,
                email=email,
                mobileno=mobileno,
                department=department,
                semester=semester,
                course_duration=course_duration,
                collegefees=collegefees,
                examfees=examfees,
                totalfees=totalfees,
                payment=payment
            )
            messages.success(request, "Student added successfully!")

        return redirect('show_students')

    # GET request — show the form with existing data if editing
    return render(request, 'home.html', {'student': student})


# Delete student
def delete_student(request, id):
    student = get_object_or_404(Student, pk=id)
    student.delete()
    messages.success(request, "Student deleted successfully!")
    return redirect('show_students')


# View single student details
def view_student(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, 'view_student.html', {'student': student})
