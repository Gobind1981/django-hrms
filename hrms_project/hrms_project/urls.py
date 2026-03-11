from django.urls import path, include
from rest_framework.routers import DefaultRouter
from hrms.views import AttendanceReportAPIView
from hrms.views import EmployeeViewSet, AttendanceViewSet, employee_form, home, employee_attendance

router = DefaultRouter()

router.register(r'employees', EmployeeViewSet)
router.register(r'attendance', AttendanceViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('', home),
    path('add_employee/', employee_form),
    path('add_attendance/', employee_attendance),   
    path('attendance_report/', AttendanceReportAPIView.as_view(), name='attendance-report'),

]