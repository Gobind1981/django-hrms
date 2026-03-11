from django.db import models

class Employee(models.Model):
    row_id = models.AutoField(primary_key=True)   # auto increment
    employee_id = models.IntegerField(unique=True)
    emp_name = models.CharField(max_length=100)
    emp_email = models.EmailField()
    emp_dept = models.CharField(max_length=100)

    def __str__(self):
        return self.emp_name


class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=[
            ("Present", "Present"),
            ("Absent", "Absent")
        ]
    )

    def __str__(self):
        return f"{self.employee.emp_name} - {self.date} - {self.status}"