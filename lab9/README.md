# Lab 9 — Django Models (Part 3): Advanced Queries with Annotations

## Overview
Lab 9's pre-lab instructions define a **new** data model (Publisher, Author, Book) that replaces the simpler `Book` model used in Labs 7–8. The new `Book` model drops the old `author` (text) and `edition` fields and instead adds `quantity`, `pubdate`, `rating`, a `publisher` ForeignKey, and an `authors` ManyToManyField. Because of this, the old search-by-field queries from Lab 7 (`simple/query`, `complex/query`, `my/query`, `cheap/query`) and the `Q`-operator/aggregation tasks from Lab 8 cannot run against this new schema (they use fields that no longer exist), so they were removed from this `lab9/` folder only — Lab 7 and Lab 8 are untouched.

The lab's own pre-lab notes say to fill the tables with **fake data** (from mockaroo.com or any other method), since this is a brand-new set of tables (Publisher/Author/Book) that didn't exist before — it isn't extra/duplicate book data, it's the data this lab explicitly requires to test annotation queries across multiple publishers.

## Models (`apps/bookmodule/models.py`)
```python
class Publisher(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=300)

class Author(models.Model):
    name = models.CharField(max_length=200)
    DOB = models.DateField(null=True)

class Book(models.Model):
    title = models.CharField(max_length=100)
    price = models.FloatField(default=0.0)
    quantity = models.IntegerField(default=1)
    pubdate = models.DateTimeField()
    rating = models.SmallIntegerField(default=1)
    publisher = models.ForeignKey(Publisher, null=True, on_delete=models.SET_NULL)
    authors = models.ManyToManyField(Author)
```

## What was implemented
- **Task 1** (`/books/lab9/task1`) — lists every book with a **transient** (not stored) `percentage` field: `quantity / total_quantity_of_all_books * 100`.
- **Task 2** (`/books/lab9/task2`) — all publishers annotated with their total book stock: `Publisher.objects.annotate(total_stock=Sum('book__quantity'))`.
- **Task 3** (`/books/lab9/task3`) — opposite of Task 2: oldest book date managed by each publisher: `Publisher.objects.annotate(oldest_book_date=Min('book__pubdate'))`.
- **Task 4** (`/books/lab9/task4`) — average, min, and max price of books for each publisher using `Avg`, `Min`, `Max`.
- **Task 5** (`/books/lab9/task5`) — publishers with a count of highly-rated books (`rating >= 4`), with publisher name and total quantity of those books, using `Count(..., filter=Q(...))` and `Sum(..., filter=Q(...))`.
- **Task 6** (`/books/lab9/task6`) — count of books per publisher, filtered to `price > 50 AND 1 <= quantity < 5`, using `Count(..., filter=Q(...) & Q(...) & Q(...))`.

## Setup (run once)

```
python manage.py makemigrations bookmodule usermodule
python manage.py migrate
```
(If `makemigrations` with no app name prints "No changes detected", run it with the app names as shown above — this is a known quirk seen in previous labs too.)

### Seed data (required — Lab 9 needs multiple publishers with varied books for Tasks 2–6 to show anything meaningful)

```
python manage.py shell
```
```python
import datetime
from apps.bookmodule.models import Book, Publisher, Author

p1 = Publisher.objects.create(name="Packt Publishing", location="Birmingham, UK")
p2 = Publisher.objects.create(name="O'Reilly Media", location="Sebastopol, USA")
p3 = Publisher.objects.create(name="No Starch Press", location="San Francisco, USA")

a1 = Author.objects.create(name="Robert C. Martin", DOB=datetime.date(1952, 12, 5))
a2 = Author.objects.create(name="Martin Fowler", DOB=datetime.date(1963, 12, 18))
a3 = Author.objects.create(name="Kathy Sierra", DOB=None)
a4 = Author.objects.create(name="Eric Freeman", DOB=None)

def mk(title, price, qty, date, rating, pub, authors):
    b = Book.objects.create(title=title, price=price, quantity=qty,
                             pubdate=datetime.datetime(*date), rating=rating, publisher=pub)
    b.authors.set(authors)
    return b

mk("Clean Code", 60, 10, (2008, 8, 1), 5, p1, [a1])
mk("Refactoring", 55, 3, (1999, 7, 8), 4, p1, [a2])
mk("Head First Design Patterns", 45, 2, (2004, 10, 25), 5, p2, [a3, a4])
mk("Learning Python", 70, 1, (2013, 6, 12), 3, p2, [a3])
mk("The Linux Command Line", 35, 4, (2011, 12, 1), 4, p3, [a1])
mk("Python Crash Course", 30, 0, (2015, 11, 1), 2, p3, [a4])
```

Then run the server:
```
python manage.py runserver
```

## URLs to test
- `/books/lab9/task1`
- `/books/lab9/task2`
- `/books/lab9/task3`
- `/books/lab9/task4`
- `/books/lab9/task5`
- `/books/lab9/task6`

## Expected results with the seed data above
- **Task 1**: Clean Code 50%, Refactoring 15%, Head First Design Patterns 10%, Learning Python 5%, The Linux Command Line 20%, Python Crash Course 0%.
- **Task 2**: Packt Publishing stock 13, O'Reilly Media stock 3, No Starch Press stock 4.
- **Task 3**: Packt Publishing oldest = 1999-07-08, O'Reilly Media oldest = 2004-10-25, No Starch Press oldest = 2011-12-01.
- **Task 4**: Packt Publishing avg 57.5 (min 55, max 60); O'Reilly Media avg 57.5 (min 45, max 70); No Starch Press avg 32.5 (min 30, max 35).
- **Task 5**: Packt Publishing 2 highly-rated books (qty 13); O'Reilly Media 1 (qty 2); No Starch Press 1 (qty 4).
- **Task 6**: Packt Publishing 1 (Refactoring); O'Reilly Media 1 (Learning Python); No Starch Press 0.

All six routes were tested with Django's test client before delivery and returned HTTP 200 with the exact numbers above.
