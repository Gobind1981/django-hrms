from rest_framework import serializers
from .models import Employee, Attendance

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'


class AttendanceSerializer(serializers.ModelSerializer):
    employee_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Attendance
        fields = ['id', 'employee_id', 'status', 'date']

    def create(self, validated_data):
        employee_id = validated_data.pop('employee_id')
        employee = Employee.objects.get(employee_id=employee_id)
        attendance = Attendance.objects.create(employee=employee, **validated_data)
        return attendance


class AttendanceReportSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.emp_name', read_only=True)
    employee_dept = serializers.CharField(source='employee.emp_dept', read_only=True)

    class Meta:
        model = Attendance
        fields = ['id', 'employee_name', 'employee_dept', 'status', 'date']