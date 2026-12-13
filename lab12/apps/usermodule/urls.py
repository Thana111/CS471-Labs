from django.urls import path
from . import views

urlpatterns = [
    path('lab8/task7', views.students_by_city, name="users.lab8_task7"),

    # Lab 12 - auth
    path('register', views.register, name="users.register"),
    path('login', views.user_login, name="users.login"),
    path('logout', views.user_logout, name="users.logout"),

    # Lab 11 Task 1 - Student / Address (one address per student)
    path('lab11/addresses', views.address_list, name="users.address_list"),
    path('lab11/addresses/add', views.address_add, name="users.address_add"),
    path('lab11/students', views.student_list, name="users.student_list"),
    path('lab11/students/add', views.student_add, name="users.student_add"),
    path('lab11/students/edit/<int:id>', views.student_edit, name="users.student_edit"),
    path('lab11/students/delete/<int:id>', views.student_delete, name="users.student_delete"),

    # Lab 11 Task 2 - Student2 / Address2 (many-to-many)
    path('lab11/addresses2', views.address2_list, name="users.address2_list"),
    path('lab11/addresses2/add', views.address2_add, name="users.address2_add"),
    path('lab11/students2', views.student2_list, name="users.student2_list"),
    path('lab11/students2/add', views.student2_add, name="users.student2_add"),
    path('lab11/students2/edit/<int:id>', views.student2_edit, name="users.student2_edit"),
    path('lab11/students2/delete/<int:id>', views.student2_delete, name="users.student2_delete"),

    # Lab 11 Task 3 - Photo (image upload)
    path('lab11/photos', views.photo_list, name="users.photo_list"),
    path('lab11/photos/add', views.photo_add, name="users.photo_add"),
    path('lab11/photos/edit/<int:id>', views.photo_edit, name="users.photo_edit"),
    path('lab11/photos/delete/<int:id>', views.photo_delete, name="users.photo_delete"),
]
