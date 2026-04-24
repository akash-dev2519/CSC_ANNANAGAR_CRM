from django.db import models

class StudentRegistration(models.Model):
    first_name = models.CharField(max_length=100, null=False)
    last_tname = models.CharField(max_length=100, null=False)
    date_of_birth =models.DateField
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    
    def __str__(self):
        return self.name

class CourseEntrollment(models.Model):
    student = models.ForeignKey(StudentRegistration, on_delete=models.CASCADE, null=True, blank=True)
    course = models.CharField(max_length=100, null=False)
    batch = models.CharField(max_length=100, null=False)
    start_date = models.DateField(auto_now_add=True)
    duration = models.CharField(max_length=50)
    course_fee = models.IntegerField(default=0, null=False)

    ADMISSION_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    admission_status = models.CharField(
        max_length=20,
        choices=ADMISSION_STATUS_CHOICES,
        default='pending'
    )
    
    def __str__(self):
        return f"{self.student} - {self.course}"