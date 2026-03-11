
from rest_framework import viewsets
from rest_framework import generics
from .models import Employee, Attendance
from .serializers import EmployeeSerializer, AttendanceSerializer, AttendanceReportSerializer
from django.shortcuts import render
from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer


def employee_form(request):
    return render(request, "add_employee.html")

def home(request):
    return render(request, "home.html")


def employee_attendance(request):
    return render(request, "add_attendance.html")


class AttendanceReportAPIView(generics.ListAPIView):
    queryset = Attendance.objects.all().order_by('-date')
    serializer_class = AttendanceReportSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['employee__employee_id', 'date', 'status']  # Filterable fields
    ordering_fields = ['date', 'employee__emp_name']