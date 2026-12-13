# Lab 10 — Django Forms (Part 1): CRUD, Template Organization & Django Forms

## Overview
This lab builds on Lab 7's `Book` model (title, author, price, edition — not Lab 9's expanded schema, since the lab's pre-lab notes specifically say "the table book as in lab7"). It implements the same list/add/edit/delete operations twice:

- **Part 1** — "manually" (plain HTML `<form>`, reading fields with `request.POST.get(...)`, no Django `Form`/`ModelForm`), under `/books/lab9_part1/...` (URL prefix as given in the lab sheet).
- **Part 2** — the same 4 operations re-implemented with a Django `ModelForm` (`BookForm`), which adds automatic validation (e.g. a required field left blank re-shows the form with an error instead of saving), under `/books/lab9_part2/...`.

(Note: a side benefit of rebuilding on lab7 — the `simple/query` and `complex/query` fix we made earlier, searching the **author** field for "and" instead of the title, is carried over here too, so both now correctly return "Continuous Delivery".)

## What was implemented

### Part 1 — without Django forms
- `/books/lab9_part1/listbooks` — list books, with an "Add New Book" link and per-book Edit/Delete links
- `/books/lab9_part1/addbook` — plain HTML form, inserts via `Book.objects.create(...)` reading `request.POST` manually
- `/books/lab9_part1/editbook/<id>` — plain HTML form pre-filled with the book's current values, updates manually
- `/books/lab9_part1/deletebook/<id>` — deletes the book, redirects back to the list

### Part 2 — with Django forms (validation)
- `/books/lab9_part2/listbooks`
- `/books/lab9_part2/addbook` — uses `BookForm(ModelForm)`; an invalid submission (e.g. empty title) re-renders the form with Django's built-in error list instead of saving
- `/books/lab9_part2/editbook/<id>`
- `/books/lab9_part2/deletebook/<id>`

## Setup (run once)

```
python manage.py makemigrations bookmodule
python manage.py migrate
python manage.py shell
```
```python
from apps.bookmodule.models import Book
Book.objects.create(title="Continuous Delivery", author="J.Humble and D. Farley", price=120, edition=3)
Book.objects.create(title="Reversing: Secrets of Reverse Engineering", author="E. Eilam", price=97, edition=2)
Book.objects.create(title="The Hundred-Page Machine Learning Book", author="Andriy Burkov", price=100, edition=4)
```
Then:
```
python manage.py runserver
```

## URLs to test
- `/books/lab9_part1/listbooks` (+ addbook / editbook / deletebook)
- `/books/lab9_part2/listbooks` (+ addbook / editbook / deletebook)

Both parts were exercised end-to-end (add → edit → delete, plus an invalid Part‑2 submission to confirm validation) with Django's test client before delivery.
