from django import forms
from formapp.models import employee
class employeeforms(forms.ModelForm):
    class Meta:
        model = employee
        fields = '__all__'
        # fields = ['emp_name','emp_email']