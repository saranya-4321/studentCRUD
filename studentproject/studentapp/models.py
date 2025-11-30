from django.db import models

class Student(models.Model):
    studentid = models.PositiveIntegerField(unique=True, null=True, blank=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobileno = models.CharField(max_length=15)
    department = models.CharField(max_length=50)
    semester = models.PositiveIntegerField(null=True, blank=True)
    course_duration = models.PositiveIntegerField(null=True, blank=True)
    collegefees = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    examfees = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    totalfees = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    payment = models.CharField(
        max_length=50,
        choices=[
            ('Fully Paid', 'Fully Paid'),
            ('Partially Paid', 'Partially Paid'),
            ('Unpaid', 'Unpaid'),
        ],
        default='Unpaid'
    )

    def __str__(self):
        return f"{self.name} ({self.studentid})"
