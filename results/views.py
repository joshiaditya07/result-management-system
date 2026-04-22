from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Student, Subject

@login_required
def dashboard(request):
    students = Student.objects.all()
    total_students = students.count()

    # Calculate class average
    if total_students > 0:
        class_average = round(
            sum(s.get_average() for s in students) / total_students, 1
        )
    else:
        class_average = 0

    # Count how many students got each grade
    grade_counts = {'Aplus': 0, 'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
    for student in students:
        grade = student.get_grade_letter()
        grade_counts[grade] += 1

    # Top 3 students by average
    top_students = sorted(students, key=lambda s: s.get_average(), reverse=True)[:3]

    context = {
        'total_students': total_students,
        'class_average': class_average,
        'grade_counts': grade_counts,
        'top_students': top_students,
        'students': students,
    }
    return render(request, 'results/dashboard.html', context)


@login_required
def student_list(request):
    query = request.GET.get('q', '')
    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()

    return render(request, 'results/student_list.html', {
        'students': students,
        'query': query
    })


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    subjects = student.subject_set.all()
    return render(request, 'results/student_detail.html', {
        'student': student,
        'subjects': subjects
    })


@login_required
def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        roll_number = request.POST.get('roll_number')
        email = request.POST.get('email')
        grade = request.POST.get('grade')

        # Check if roll number already exists
        if Student.objects.filter(roll_number=roll_number).exists():
            return render(request, 'results/add_student.html', {
                'error': f'Roll number {roll_number} already exists! Please use a different one.'
            })

        # Create the student
        student = Student.objects.create(
            name=name,
            roll_number=roll_number,
            email=email,
            grade=grade
        )

        # Get all subjects from the form
        subject_names = request.POST.getlist('subject_name')
        subject_marks = request.POST.getlist('subject_marks')
        subject_totals = request.POST.getlist('subject_total')

        # Save each subject
        for i in range(len(subject_names)):
            if subject_names[i]:
                Subject.objects.create(
                    student=student,
                    name=subject_names[i],
                    marks=float(subject_marks[i]),
                    total_marks=float(subject_totals[i])
                )

        return redirect('student_detail', pk=student.pk)

    return render(request, 'results/add_student.html')


@login_required
def add_subject(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        name = request.POST.get('name')
        marks = request.POST.get('marks')
        total_marks = request.POST.get('total_marks')

        Subject.objects.create(
            student=student,
            name=name,
            marks=marks,
            total_marks=total_marks
        )
        return redirect('student_detail', pk=pk)

    return render(request, 'results/add_subject.html', {'student': student})


@login_required
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'results/confirm_delete.html', {'student': student})