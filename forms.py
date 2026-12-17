from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(StudentForm, self).__init__(*args, **kwargs)

        for name in self.fields.keys():
            self.fields[name].widget.attrs.update({
                'class': 'form-control'
            })







    class Meta:
        model = Student
        fields = ('__all__')