from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import make_password
from .models import CustomUser
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from .forms import TeacherForm, StudentForm, ParentForm  # Import the forms
from .models import Student, Teacher, Parent
from .models import Exam, Timetable, FeeStructure, NewsEvent, Infrastructure, Marks
from .forms import ExamForm, TimetableForm, FeeStructureForm, NewsEventForm, InfrastructureForm
from django.contrib import messages
from django.http import HttpResponse
from django.http import HttpResponseForbidden
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages  # Import messages
from django.utils import timezone



def is_admin(user):
    return user.role == 'admin'


@login_required
@user_passes_test(is_admin)
def add_user(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        role = request.POST["role"]

        if CustomUser.objects.filter(username=username).exists():
            return render(request, 'auth/add_user.html', {'error': 'Username already exists'})

        user = CustomUser(username=username, role=role, password=make_password(password))
        user.save()
        return redirect('admin_dashboard')

    return render(request, 'auth/add_user.html')


def home(request):
    total_students = Student.objects.count()  # Count total students
    total_teachers = Teacher.objects.count()  # Count total teachers
    active_classes = Student.objects.values('class_name').distinct().count()  # Count distinct classes
    upcoming_events = [
        {"name": "Science Fair", "date": "April 15, 2025"},
        {"name": "Sports Day", "date": "May 20, 2025"},
        {"name": "Annual Day", "date": "June 10, 2025"},
    ]
    print("Total Students:", total_students)
    print("Total Teachers:", total_teachers)
    print("Active Classes:", active_classes)


    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'active_classes': active_classes,
        'upcoming_events': upcoming_events
    }
    return render(request, 'home.html',context)


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    return render(request, 'dashboard/admin/admin_dashboard.html')


@login_required
def teacher_dashboard(request):
    teacher = Teacher.objects.filter(user=request.user).first()  # Get teacher object

    if teacher and teacher.class_headed:
        students = Student.objects.filter(class_name=teacher.class_headed)
        timetable = Timetable.objects.filter(class_name=teacher.class_headed)
    else:
        students = []
        timetable = None

    context = {
        'teacher': teacher,
        'students': students,
        'timetable': timetable,
    }
    return render(request, 'dashboard/teacher/teachers_dashboard.html',context)


def student_dashboard(request):
    try:
        student = Student.objects.get(user=request.user)
        context = {
            'user': request.user,
            'student': student,
        }
        return render(request, 'dashboard/student/student_dashboard.html', context)
    except Student.DoesNotExist:
        # Handle the case where the student profile doesn't exist for the user
        context = {
            'user': request.user,
        }
        return render(request, 'dashboard/student/student_dashboard.html', context)

from django.shortcuts import render, get_object_or_404
from .models import Student, Exam

def student_results(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    exams = Exam.objects.filter(student=student)

    marks_dict = {}
    subjects = []
    total_mid_term = 0
    total_end_term = 0
    subject_count = 0

    for exam in exams:
        subject = exam.subject
        if subject not in subjects:
            subjects.append(subject)
            subject_count += 1
        marks_dict[subject] = {
            'mid_term': exam.mid_term_marks if exam.mid_term_marks is not None else 0,
            'end_term': exam.end_term_marks if exam.end_term_marks is not None else 0
        }
        total_mid_term += exam.mid_term_marks if exam.mid_term_marks is not None else 0
        total_end_term += exam.end_term_marks if exam.end_term_marks is not None else 0

    context = {
        'student': student,
        'subjects': subjects,
        'marks_dict': marks_dict,
        'total_mid_term': total_mid_term,
        'total_end_term': total_end_term,
        'subject_count': subject_count,
    }
    return render(request, 'dashboard/student/results.html', context)



@login_required
def parent_dashboard(request):
    parent = get_object_or_404(Parent, user=request.user)
    child = parent.child  # Assuming your Parent model has a OneToOne or ForeignKey to Student

    context = {
        'user': request.user,
        'child': child,
    }
    return render(request, 'dashboard/parent/parents_dashboard.html', context)




def fee(request):
    return render(request, 'other/fees.html')


def about(request):
    return render(request, 'other/about.html')


def posts(request):
    return render(request, 'other/posts.html')


def building(request):
    return render(request, 'other/buildings.html')

# Add users say add student, teachers, parents    

def add_teachers(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')  # Redirect after saving
    else:
        form = TeacherForm()
    
    return render(request, 'dashboard/admin/add_teachers.html', {'form': form})

# Add Student View
def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')  # Redirect after saving
    else:
        form = StudentForm()
    
    return render(request, 'dashboard/admin/add_student.html', {'form': form})

# Add Parent View
def add_parent(request):
    if request.method == "POST":
        form = ParentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')  # Redirect after saving
    else:
        form = ParentForm()
    
    return render(request, 'dashboard/admin/add_parent.html', {'form': form})

# login for all users say student, teachers, parents


def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        # Authenticate user
        user = authenticate(request, username=username, password=password)

        if user is not None:  # If user exists
            login(request, user)
            messages.success(request, "Login successful!")  # Add a success message

            # Redirect based on user role
            if user.role == "admin":
                return redirect("admin_dashboard")
            elif user.role == "teacher":
                return redirect("teacher_dashboard")
            elif user.role == "student":
                return redirect("student_dashboard")
            elif user.role == "parent":
                return redirect("parent_dashboard")
            else:
                messages.error(request, "Unauthorized access.")
                return redirect("login")  # Redirect back to login page

        else:
            messages.error(request, "Invalid Credentials")
            return redirect("login")  # Redirect back to login

    return render(request, "auth/login.html")



# 🚪 Logout
@login_required
def logout_view(request):
    logout(request)
    return redirect('home')

# List student, teachers, parents
def student_list(request):
    students = Student.objects.all()
    return render(request, 'dashboard/admin/student_list.html', {'students': students})

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'dashboard/admin/teachers_list.html', {'teachers': teachers})

def parent_list(request):
    parents = Parent.objects.all()
    return render(request, 'dashboard/admin/parent_list.html', {'parents': parents})

# Edit  student, teachers, parents 

def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'dashboard/admin/add_student.html', {'form': form})

def edit_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)
    if request.method == "POST":
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm(instance=teacher)
    return render(request, 'dashboard/admin/add_teachers.html', {'form': form})

def edit_parent(request, parent_id):
    parent = get_object_or_404(Parent, id=parent_id)
    if request.method == "POST":
        form = ParentForm(request.POST, instance=parent)
        if form.is_valid():
            form.save()
            return redirect('parent_list')
    else:
        form = ParentForm(instance=parent)
    return render(request, 'dashboard/admin/add_parent.html', {'form': form})

# delete student, teachers, parents
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('student_list')

def delete_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)
    teacher.delete()
    return redirect('teacher_list')

def delete_parent(request, parent_id):
    parent = get_object_or_404(Parent, id=parent_id)
    parent.delete()
    return redirect('parent_list')  

 # Manage posts,timetables,FeeStructure,news_events,and infrastructures         

def manage_exams(request):
    exams = Exam.objects.all()
    return render(request, 'dashboard/admin/manage_exam.html', {'exams': exams})

# Manage Timetable
def manage_timetable(request):
    timetables = Timetable.objects.all()
    return render(request, 'dashboard/admin/manage_timetable.html', {'timetables': timetables})

# Manage Fee Structure
def manage_fee_structure(request):
    fees = FeeStructure.objects.all()
    return render(request, 'dashboard/admin/manage_fee_structure.html', {'fees': fees})

# Manage News and Events
def manage_news(request):
    news_events = NewsEvent.objects.all()
    return render(request, 'dashboard/admin/manage_news.html', {'news_events': news_events})

# Manage School Infrastructure
def manage_infrastructure(request):
    infrastructures = Infrastructure.objects.all()
    return render(request, 'dashboard/admin/manage_infrastructures.html', {'infrastructures': infrastructures})


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student, Exam, Teacher

def enter_marks(request, class_name):
    teacher = request.user.teacher
    if teacher.class_headed != class_name:
        messages.error(request, "You are not authorized to enter marks for this class.")
        return redirect('teacher_dashboard')

    students = Student.objects.filter(class_name=class_name)
    if not students:
        messages.error(request, "No students found for this class.")
        return redirect('teacher_dashboard')

    subjects = [
        "Mathematics", "English", "History", "Geography",
        "Physics", "Chemistry", "Biology", "Computer",
        "Fine Art", "Entrepreneurship", "Luganda", "Agriculture",
        "Economics", "Literature"
    ]

    # Load existing marks
    marks_dict = {}
    existing_marks = Exam.objects.filter(class_name=class_name)

    for student in students:
        marks_dict[student.id] = {}
        for subject in subjects:
            exam = existing_marks.filter(student=student, subject=subject).first()
            marks_dict[student.id][subject] = {
                'mid_term': exam.mid_term_marks if exam else '',
                'end_term': exam.end_term_marks if exam else ''
            }

    if request.method == "POST":
        for student in students:
            for subject in subjects:
                mid_term_key = f"mid_term_{subject.lower().replace(' ', '_')}_{student.id}"
                end_term_key = f"end_term_{subject.lower().replace(' ', '_')}_{student.id}"
                mid_term = request.POST.get(mid_term_key)
                end_term = request.POST.get(end_term_key)

                if mid_term or end_term:
                    try:
                        mid_term = int(mid_term) if mid_term else None
                        end_term = int(end_term) if end_term else None
                        if (mid_term is not None and (mid_term < 0 or mid_term > 100)) or \
                           (end_term is not None and (end_term < 0 or end_term > 100)):
                            messages.error(request, f"Marks for {student.user.username} in {subject} must be between 0 and 100.")
                            continue
                        Exam.objects.update_or_create(
                            student=student,
                            subject=subject,
                            class_name=class_name,
                            defaults={
                                "mid_term_marks": mid_term,
                                "end_term_marks": end_term,
                                "date": "2025-04-03"  # Adjust as needed
                            }
                        )
                    except ValueError:
                        messages.error(request, f"Invalid input for {student.user.username} in {subject}.")
                        continue
        messages.success(request, "Marks uploaded successfully!")
        return redirect("enter_marks", class_name=class_name)

    context = {
        "teacher": teacher,
        "students": students,
        "subjects": subjects,
        "marks_dict": marks_dict,
    }
    return render(request, "dashboard/teacher/enter_marks.html", context)


def view_marks(request, class_name):
    students = Student.objects.filter(class_name=class_name)
    subjects = ["Mathematics", "English", "History", "Geography",
                "Physics", "Chemistry", "Biology", "Computer",
                "Fine Art", "Entrepreneurship", "Luganda", "Agriculture",
                "Economics", "Literature"]

    # Load marks
    marks_dict = {}
    existing_marks = Exam.objects.filter(class_name=class_name)

    for exam in existing_marks:
        student_id = exam.student.id
        subject_name = exam.subject.name if hasattr(exam.subject, 'name') else exam.subject
        mark = exam.end_term_marks

        if student_id not in marks_dict:
            marks_dict[student_id] = {}

        marks_dict[student_id][subject_name] = mark

    context = {
        "students": students,
        "subjects": subjects,
        "marks_dict": marks_dict,  # Pass marks dictionary to template
    }
    return render(request, "dashboard/teacher/view_marks.html", context)

from django.shortcuts import render, get_object_or_404
from django.contrib import messages
from .models import Student, Exam, Parent

def parent_child_results(request, student_id):
    parent = get_object_or_404(Parent, user=request.user)
    student = get_object_or_404(Student, id=student_id)

    # Ensure the logged-in parent is authorized to view this student's results
    if parent.child != student:
        messages.error(request, "You are not authorized to view this student's results.")
        return redirect('parent_dashboard')

    exams = Exam.objects.filter(student=student)

    marks_dict = {}
    subjects = []
    total_mid_term = 0
    total_end_term = 0
    subject_count = 0

    for exam in exams:
        subject = exam.subject
        if subject not in subjects:
            subjects.append(subject)
            subject_count += 1
        marks_dict[subject] = {
            'mid_term': exam.mid_term_marks if exam.mid_term_marks is not None else 0,
            'end_term': exam.end_term_marks if exam.end_term_marks is not None else 0
        }
        total_mid_term += exam.mid_term_marks if exam.mid_term_marks is not None else 0
        total_end_term += exam.end_term_marks if exam.end_term_marks is not None else 0

    context = {
        'student': student,
        'subjects': subjects,
        'marks_dict': marks_dict,
        'total_mid_term': total_mid_term,
        'total_end_term': total_end_term,
        'subject_count': subject_count,
    }
    return render(request, 'dashboard/parent/child_results.html', context)
def download_report_card(request, student_id):
    parent = get_object_or_404(Parent, user=request.user)
    student = get_object_or_404(Student, id=student_id)

    # Ensure the logged-in parent is authorized to download this student's report
    if parent.child != student:
        messages.error(request, "You are not authorized to download this student's report card.")
        return redirect('parent_dashboard')
        
    exams = Exam.objects.filter(student=student)
    marks_dict = {}
    subjects = []
    total_mid_term = 0
    total_end_term = 0
    subject_count = 0

    for exam in exams:
        subject = exam.subject
        if subject not in subjects:
            subjects.append(subject)
            subject_count += 1
        marks_dict[subject] = {
            'mid_term': exam.mid_term_marks if exam.mid_term_marks is not None else 0,
            'end_term': exam.end_term_marks if exam.end_term_marks is not None else 0
        }
        total_mid_term += exam.mid_term_marks if exam.mid_term_marks is not None else 0
        total_end_term += exam.end_term_marks if exam.end_term_marks is not None else 0

    average_mid_term = total_mid_term / subject_count if subject_count > 0 else 0
    average_end_term = total_end_term / subject_count if subject_count > 0 else 0

    template_path = 'dashboard/parent/report_card.html'
    context = {
        'student': student,
        'subjects': subjects,
        'marks_dict': marks_dict,
        'total_mid_term': total_mid_term,
        'total_end_term': total_end_term,
        'subject_count': subject_count,
        'average_mid_term': average_mid_term,
        'average_end_term': average_end_term,
        'class_name': student.class_name,
        'academic_year': timezone.now().year,
    }

    # Render template to PDF
    template = get_template(template_path)
    html = template.render(context)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="ReportCard_{student.user.username}.pdf"'
    pisa_status = pisa.CreatePDF(html, dest=response)

    if pisa_status.err:
        return HttpResponse('We had some errors <pre>' + html + '</pre>')
    return response

def student_results(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    # Make sure the logged-in user is a parent


    # ✅ FETCH EXAM MARKS INSTEAD OF Marks
    exams = Exam.objects.filter(student=student)

    # Debugging info
    print("Student:", student)
    print("Exams found:", exams.count())
    for exam in exams:
        print(f"{exam.subject}: {exam.marks}")

    # Build dictionary and subject list
    marks_dict = {exam.subject: exam.marks for exam in exams}
    subjects = list(marks_dict.keys())
    total = sum(marks_dict.values())
    subject_count = len(subjects)

    context = {
        'student': student,
        'subjects': subjects,
        'marks_dict': marks_dict,
        'total': total,
        'subject_count': subject_count,
        
    }
    return render(request, 'dashboard/student/results.html', context)    

def grading_policy(request):
    return render(request, 'dashboard/admin/grading_policy.html')

