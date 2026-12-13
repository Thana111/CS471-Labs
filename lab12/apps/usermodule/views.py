from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.contrib import messages
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Student, Address, Student2, Address2, Photo
from .forms import StudentForm, AddressForm, Student2Form, Address2Form, PhotoForm


def students_by_city(request):
    # Lab 8 Task 7
    data = Student.objects.values('address__city').annotate(total=Count('id')).order_by('address__city')
    return render(request, 'usermodule/students_by_city.html', {'data': data})


# ---------- Lab 12 Task 1 & 2: register / login ----------

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'You have successfully registered. Please log in.')
            return redirect('users.login')
        else:
            messages.error(request, 'Error message: please correct the problems below.')
    else:
        form = UserCreationForm()
    return render(request, 'usermodule/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            messages.success(request, 'Login successful.')
            return redirect('users.student_list')
        else:
            messages.error(request, 'Error message: invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'usermodule/login.html', {'form': form})


# ---------- Lab 12 Task 4: logout ----------

def user_logout(request):
    auth_logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('users.login')


# ---------- Lab 11 Task 1: Student / Address CRUD (one address per student) ----------
# Lab 12 Task 3: all of these now require login

@login_required(login_url='users.login')
def address_list(request):
    addresses = Address.objects.all()
    return render(request, 'usermodule/address_list.html', {'addresses': addresses})


@login_required(login_url='users.login')
def address_add(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Address added successfully.')
            return redirect('users.address_list')
        else:
            messages.error(request, 'Error message: please correct the problems below.')
    else:
        form = AddressForm()
    return render(request, 'usermodule/address_form.html', {'form': form, 'mode': 'Add'})


@login_required(login_url='users.login')
def student_list(request):
    students = Student.objects.all()
    return render(request, 'usermodule/student_list.html', {'students': students})


@login_required(login_url='users.login')
def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('users.student_list')
        else:
            messages.error(request, 'Error message: please correct the problems below.')
    else:
        form = StudentForm()
    return render(request, 'usermodule/student_form.html', {'form': form, 'mode': 'Add'})


@login_required(login_url='users.login')
def student_edit(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('users.student_list')
        else:
            messages.error(request, 'Error message: please correct the problems below.')
    else:
        form = StudentForm(instance=student)
    return render(request, 'usermodule/student_form.html', {'form': form, 'mode': 'Edit'})


@login_required(login_url='users.login')
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    messages.success(request, 'Student deleted successfully.')
    return redirect('users.student_list')


# ---------- Lab 11 Task 2: Student2 / Address2 CRUD (many-to-many) ----------

@login_required(login_url='users.login')
def address2_list(request):
    addresses = Address2.objects.all()
    return render(request, 'usermodule/address2_list.html', {'addresses': addresses})


@login_required(login_url='users.login')
def address2_add(request):
    if request.method == 'POST':
        form = Address2Form(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Address added successfully.')
            return redirect('users.address2_list')
        else:
            messages.error(request, 'Error message: please correct the problems below.')
    else:
        form = Address2Form()
    return render(request, 'usermodule/address2_form.html', {'form': form, 'mode': 'Add'})


@login_required(login_url='users.login')
def student2_list(request):
    students = Student2.objects.all()
    return render(request, 'usermodule/student2_list.html', {'students': students})


@login_required(login_url='users.login')
def student2_add(request):
    if request.method == 'POST':
        form = Student2Form(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('users.student2_list')
        else:
            messages.error(request, 'Error message: please correct the problems below.')
    else:
        form = Student2Form()
    return render(request, 'usermodule/student2_form.html', {'form': form, 'mode': 'Add'})


@login_required(login_url='users.login')
def student2_edit(request, id):
    student = get_object_or_404(Student2, id=id)
    if request.method == 'POST':
        form = Student2Form(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('users.student2_list')
        else:
            messages.error(request, 'Error message: please correct the problems below.')
    else:
        form = Student2Form(instance=student)
    return render(request, 'usermodule/student2_form.html', {'form': form, 'mode': 'Edit'})


@login_required(login_url='users.login')
def student2_delete(request, id):
    student = get_object_or_404(Student2, id=id)
    student.delete()
    messages.success(request, 'Student deleted successfully.')
    return redirect('users.student2_list')


# ---------- Lab 11 Task 3: Photo CRUD (image handling) ----------

@login_required(login_url='users.login')
def photo_list(request):
    photos = Photo.objects.all()
    return render(request, 'usermodule/photo_list.html', {'photos': photos})


@login_required(login_url='users.login')
def photo_add(request):
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Photo uploaded successfully.')
            return redirect('users.photo_list')
        else:
            messages.error(request, 'Error message: please correct the problems below.')
    else:
        form = PhotoForm()
    return render(request, 'usermodule/photo_form.html', {'form': form, 'mode': 'Add'})


@login_required(login_url='users.login')
def photo_edit(request, id):
    photo = get_object_or_404(Photo, id=id)
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES, instance=photo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Photo updated successfully.')
            return redirect('users.photo_list')
        else:
            messages.error(request, 'Error message: please correct the problems below.')
    else:
        form = PhotoForm(instance=photo)
    return render(request, 'usermodule/photo_form.html', {'form': form, 'mode': 'Edit'})


@login_required(login_url='users.login')
def photo_delete(request, id):
    photo = get_object_or_404(Photo, id=id)
    photo.delete()
    messages.success(request, 'Photo deleted successfully.')
    return redirect('users.photo_list')
