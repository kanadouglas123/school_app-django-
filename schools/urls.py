from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views
from django.contrib.auth import views as auth_views
from .views import login_view, logout_view
from .views import manage_exams  
from .views import manage_exams, manage_timetable, manage_fee_structure,manage_news, manage_infrastructure,teacher_dashboard, enter_marks,view_marks




urlpatterns = [
    # Home
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('fees/', views.fee, name='fees'),
    path('buildings/', views.building, name='building'),
    path('posts/', views.posts, name='posts'),

    # Authentication & Role-Based Dashboards

    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    
    # Dashboards
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('teacher-dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('parent-dashboard/', views.parent_dashboard, name='parent_dashboard'),

    # Admin Act
    path('add_teachers/', views.add_teachers, name='add_teachers'),
    path('add_student/',views.add_student,name='add_student'),
    path('add_parent/',views.add_parent,name='add_parent'),
    path('student_list/',views.student_list,name='student_list'),
    path('teacher_list',views.teacher_list,name='teacher_list'),
    path('parent_list',views.parent_list,name='parent_list'),
    path('students/edit/<int:student_id>/', views.edit_student, name='edit_student'),
    path('teachers/edit/<int:teacher_id>/', views.edit_teacher, name='edit_teacher'),
    path('parents/edit/<int:parent_id>/', views.edit_parent, name='edit_parent'),
    path('students/delete/<int:student_id>/', views.delete_student, name='delete_student'),
    path('teachers/delete/<int:teacher_id>/', views.delete_teacher, name='delete_teacher'),
    path('parents/delete/<int:parent_id>/', views.delete_parent, name='delete_parent'),
    path('manage_exams/', manage_exams, name='manage_exams'),
    path('manage_timetable/', manage_timetable, name='manage_timetable'),
    path('manage_fee_structure/', manage_fee_structure, name='manage_fee_structure'),
    path('manage_news/', manage_news, name='manage_news'),
    path('manage_infrastructure/', manage_infrastructure, name='manage_infrastructure'),


    # teachers actions
    path('enter-marks/<str:class_name>/', enter_marks, name='enter_marks'),
    path('view-marks/<str:class_name>/', views.view_marks, name='view_marks'),
    # path('upload-assignment/<str:class_name>/', upload_assignment, name='upload_assignment'),

    # parent url
    path('parent/child-results/<int:student_id>/', views.parent_child_results, name='parent_child_results'),
    path('download-report/<int:student_id>/', views.download_report_card, name='download_report_card'),
    path('parent/download-report/<int:student_id>/', views.download_report_card, name='download_report_card'),


    # student url
   path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
   path('student/results/<int:student_id>/', views.student_results, name='student_results'),
   path('grading_policy/', views.grading_policy, name='grading_policy'),



]


# 🔐 Password Reset Views
urlpatterns += [
    path('password-reset/', auth_views.PasswordResetView.as_view(template_name="auth/password_reset.html"), name="password_reset"),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name="auth/password_reset_done.html"), name="password_reset_done"),
    path('password-reset-confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name="auth/password_reset_confirm.html"), name="password_reset_confirm"),
    path('password-reset-complete/', auth_views.PasswordResetCompleteView.as_view(template_name="auth/password_reset_complete.html"), name="password_reset_complete"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
