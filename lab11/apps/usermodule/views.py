from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from .models import Student, Address, Student2, Address2, Photo
from .forms import StudentForm, AddressForm, Student2Form, Address2Form, PhotoForm


def students_by_city(request):
    # Lab 8 Task 7
    data = Student.objects.values('address__city').annotate(total=Count('id')).order_by('address__city')
    return render(request, 'usermodule/students_by_city.html', {'data': data})


# ---------- Lab 11 Task 1: Student / Address CRUD (one address per student) ----------

def address_list(request):
    addresses = Address.objects.all()
    return render(request, 'usermodule/address_list.html', {'addresses': addresses})


def address_add(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users.address_list')
    else:
        form = AddressForm()
    return render(request, 'usermodule/address_form.html', {'form': form, 'mode': 'Add'})


def student_list(request):
    students = Student.objects.all()
    return render(request, 'usermodule/student_list.html', {'students': students})


def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users.student_list')
    else:
        form = StudentForm()
    return render(request, 'usermodule/student_form.html', {'form': form, 'mode': 'Add'})


def student_edit(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('users.student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'usermodule/student_form.html', {'form': form, 'mode': 'Edit'})


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('users.student_list')


# ---------- Lab 11 Task 2: Student2 / Address2 CRUD (many-to-many) ----------

def address2_list(request):
    addresses = Address2.objects.all()
    return render(request, 'usermodule/address2_list.html', {'addresses': addresses})


def address2_add(request):
    if request.method == 'POST':
        form = Address2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users.address2_list')
    else:
        form = Address2Form()
    return render(request, 'usermodule/address2_form.html', {'form': form, 'mode': 'Add'})


def student2_list(request):
    students = Student2.objects.all()
    return render(request, 'usermodule/student2_list.html', {'students': students})


def student2_add(request):
    if request.method == 'POST':
        form = Student2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users.student2_list')
    else:
        form = Student2Form()
    return render(request, 'usermodule/student2_form.html', {'form': form, 'mode': 'Add'})


def student2_edit(request, id):
    student = get_object_or_404(Student2, id=id)
    if request.method == 'POST':
        form = Student2Form(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('users.student2_list')
    else:
        form = Student2Form(instance=student)
    return render(request, 'usermodule/student2_form.html', {'form': form, 'mode': 'Edit'})


def student2_delete(request, id):
    student = get_object_or_404(Student2, id=id)
    student.delete()
    return redirect('users.student2_list')


# ---------- Lab 11 Task 3: Photo CRUD (image handling) ----------

def photo_list(request):
    photos = Photo.objects.all()
    return render(request, 'usermodule/photo_list.html', {'photos': photos})


def photo_add(request):
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('users.photo_list')
    else:
        form = PhotoForm()
    return render(request, 'usermodule/photo_form.html', {'form': form, 'mode': 'Add'})


def photo_edit(request, id):
    photo = get_object_or_404(Photo, id=id)
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES, instance=photo)
        if form.is_valid():
            form.save()
            return redirect('users.photo_list')
    else:
        form = PhotoForm(instance=photo)
    return render(request, 'usermodule/photo_form.html', {'form': form, 'mode': 'Edit'})


def photo_delete(request, id):
    photo = get_object_or_404(Photo, id=id)
    photo.delete()
    return redirect('users.photo_list')
