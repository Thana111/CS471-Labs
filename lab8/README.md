# Lab 8 — Django Models (Part 2): Q Operator, Sorting, Aggregation & Multi-Model Queries

## Overview
This lab builds on Lab 7's `Book` model to practice advanced ORM querying: combining conditions with the `Q` operator (`&`, `|`, `~`), sorting with `order_by()`, and computing aggregate statistics (`Count`, `Sum`, `Avg`, `Max`, `Min`). It also introduces a second, related pair of models (`Student` and `Address`) to practice a multi-model (foreign key) query.

## What was implemented

- **Task 1** (`/books/lab8/task1`) — `Book.objects.filter(Q(price__lte=80))`: books priced 80 or less, using the `Q` operator.
- **Task 2** (`/books/lab8/task2`) — `Book.objects.filter(Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu')))`: books with edition higher than 3 AND whose title or author contains "qu", combining two `Q` objects with `&` and `|`.
- **Task 3** (`/books/lab8/task3`) — the opposite of Task 2, using the `~` (NOT) operator: `Book.objects.filter(~Q(edition__gt=3) & ~(Q(title__icontains='qu') | Q(author__icontains='qu')))`.
- **Task 4** (`/books/lab8/task4`) — `Book.objects.all().order_by('title')`: all books sorted alphabetically by title.
- **Task 5** (`/books/lab8/task5`) — `Book.objects.aggregate(...)` using `Count`, `Sum`, `Avg`, `Max`, `Min` on `price`, rendered in `bookmodule/stats.html`.
- **Task 6** — Two new models in `apps/usermodule/models.py`:
  - `Address`: `city` (CharField)
  - `Student`: `name` (CharField), `age` (IntegerField), `address` (ForeignKey to `Address`)
- **Task 7** (`/users/lab8/task7`) — `Student.objects.values('address__city').annotate(total=Count('id'))`: number of students grouped by their city (a multi-model query joining `Student` to `Address`), rendered in `usermodule/students_by_city.html`.

## Setup (run once)

**Note:** running plain `python manage.py makemigrations` with no app name sometimes prints "No changes detected" even though both apps have new models. If that happens, make migrations per app explicitly:
```
python manage.py makemigrations bookmodule
python manage.py makemigrations usermodule
python manage.py migrate
```

The 3 books already in the database from Lab 7 don't contain "qu" in their title/author and none has edition higher than 3, so Task 2 would come back empty. Add a few more books from the shell so every task has something meaningful to show:
```
python manage.py shell
```
```python
from apps.bookmodule.models import Book
from apps.usermodule.models import Address, Student

Book.objects.create(title="Clean Code", author="Robert C. Martin", price=60, edition=2)
Book.objects.create(title="The Quick Algorithm Guide", author="Fahad Alqahtani", price=90, edition=5)
Book.objects.create(title="Database Systems", author="Raghu Ramakrishnan", price=75, edition=4)
Book.objects.create(title="Introduction to Algorithms", author="Thomas Cormen", price=130, edition=3)
Book.objects.create(title="Quantum Computing Basics", author="Mike Q.", price=50, edition=1)

a1 = Address.objects.create(city="Buraidah")
a2 = Address.objects.create(city="Riyadh")
Student.objects.create(name="Sara", age=20, address=a1)
Student.objects.create(name="Omar", age=22, address=a1)
Student.objects.create(name="Noura", age=21, address=a2)
```

## URLs to test
- `/books/lab8/task1`
- `/books/lab8/task2`
- `/books/lab8/task3`
- `/books/lab8/task4`
- `/books/lab8/task5`
- `/users/lab8/task7`
