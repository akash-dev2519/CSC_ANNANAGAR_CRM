from django import forms
from .models import *

class CourseEntrollmentForm(forms.model):
    class Meta:
        model = CourseEntrollment
        fields = "__all__"