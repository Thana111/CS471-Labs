from django.shortcuts import render
from django.db.models import Count
from .models import Student


def students_by_city(request):
    # Task 7: number of students in each city
    data = Student.objects.values('address__city').annotate(total=Count('id')).order_by('address__city')
    return render(request, 'usermodule/students_by_city.html', {'data': data})
