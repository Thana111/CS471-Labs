# Lab 11 — Django Forms (Part 2): Form Fields & File Handling

## Overview
Built on top of Lab 9. Uses `ModelForm` to build CRUD (Create/Read/Update/Delete) pages for three relationships:

- **Task 1** — `Student` / `Address` (one address per student, `ForeignKey` — same models as Lab 8).
- **Task 2** — `Student2` / `Address2` (many addresses per student, `ManyToManyField`) — separate, renamed models/tables as the lab instructs.
- **Task 3** — `Photo` (title + `ImageField`) to practice file/image handling through a Django form (`enctype="multipart/form-data"`, `request.FILES`).

## What was implemented

### Task 1 — Student / Address (one-to-one FK)
- `/users/lab11/addresses` — list addresses
- `/users/lab11/addresses/add` — add address
- `/users/lab11/students` — list students (name, age, address)
- `/users/lab11/students/add` — add student (address picked from a dropdown)
- `/users/lab11/students/edit/<id>` — edit student
- `/users/lab11/students/delete/<id>` — delete student

### Task 2 — Student2 / Address2 (many-to-many)
Same CRUD pattern, with `addresses` as a multi-select (checkbox) field:
- `/users/lab11/addresses2`, `/users/lab11/addresses2/add`
- `/users/lab11/students2`, `/users/lab11/students2/add`
- `/users/lab11/students2/edit/<id>`, `/users/lab11/students2/delete/<id>`

### Task 3 — Photo (image upload)
- `/users/lab11/photos` — list photos (renders the uploaded image)
- `/users/lab11/photos/add` — upload a new photo (title + image file)
- `/users/lab11/photos/edit/<id>` — replace title/image
- `/users/lab11/photos/delete/<id>`

**Configuration needed for file handling** (already done in this project):
- `Pillow` installed (`pip install Pillow`) — required by Django's `ImageField`.
- `MEDIA_URL` / `MEDIA_ROOT` added in `settings.py`.
- `libraryproject/urls.py` serves `MEDIA_URL` while `DEBUG=True`.
- The photo form template uses `enctype="multipart/form-data"`, and the view passes `request.FILES` to the form.

## Setup (run once)

```
pip install Pillow
python manage.py makemigrations bookmodule usermodule
python manage.py migrate
python manage.py runserver
```

(If `makemigrations` with no app name says "No changes detected", pass the app names explicitly as shown above — same quirk seen in previous labs.)

## URLs to test
- `/users/lab11/addresses`, `/users/lab11/students` (+ add/edit/delete)
- `/users/lab11/addresses2`, `/users/lab11/students2` (+ add/edit/delete)
- `/users/lab11/photos` (+ add/edit/delete)

All routes above were exercised with Django's test client (add → edit → delete, including an actual image upload) before delivery and behaved correctly.
