from django import forms
from .models import Address, Student, Address2, Student2, Photo


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['city']


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'address']


class Address2Form(forms.ModelForm):
    class Meta:
        model = Address2
        fields = ['city']


class Student2Form(forms.ModelForm):
    class Meta:
        model = Student2
        fields = ['name', 'age', 'addresses']
        widgets = {
            'addresses': forms.CheckboxSelectMultiple,
        }


class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['title', 'image']
