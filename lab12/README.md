# Lab 12 — Django Contrib Package (admin, sessions, messages)

## Overview
Built on top of Lab 11. Adds user registration/login/logout using Django's built-in `django.contrib.auth`, protects Lab 11's pages with `@login_required`, and shows feedback with `django.contrib.messages`.

`django.contrib.admin`, `auth`, `sessions`, and `messages` were already in `INSTALLED_APPS` from the project template, so no extra app registration was needed — only `LOGIN_URL` / `LOGIN_REDIRECT_URL` were added to `settings.py`.

## What was implemented

- **Task 1** (`/users/register`) — registration page using Django's built-in `UserCreationForm`.
- **Task 2** (`/users/login`) — login page using Django's built-in `AuthenticationForm` + `django.contrib.auth.login`.
- **Task 3** — every Lab 11 CRUD view (students, addresses, students2, addresses2, photos — list/add/edit/delete) is now decorated with `@login_required(login_url='users.login')`. An anonymous visitor is redirected to `/users/login?next=<original url>`; after logging in, Django's login view honors `next` automatically.
- **Task 4** (`/users/logout`) — a "Logout" link appears in the top navigation on every page whenever `user.is_authenticated`; otherwise "Login"/"Register" links show instead.
- **Task 5** — `django.contrib.messages` is used to show:
  - "You have successfully registered. Please log in." after registration
  - "Login successful." after logging in
  - "Error message: invalid username or password." on a failed login
  - "Error message: please correct the problems below." on any invalid form submission
  - Success messages on every add/edit/delete action (e.g. "Student added successfully.")
  
  Messages are rendered once in `layouts/base.html` (`{% if messages %}...{% endif %}`), so they show up on every page automatically.

## Setup (run once)

```
pip install Pillow
python manage.py makemigrations bookmodule usermodule
python manage.py migrate
python manage.py runserver
```

## Try it out
1. Visit `/books/` or `/users/lab11/students` while logged out — the student page redirects you to `/users/login`.
2. Go to `/users/register`, create an account → redirected to login with a success message.
3. Try logging in with a wrong password → error message shown.
4. Log in correctly → redirected to the students page, "Logout" now shows in the top nav.
5. Add/edit/delete a student, address, or photo → success message shown each time.
6. Click "Logout" → redirected to login, and the protected pages are inaccessible again until you log in.

All of this was verified with Django's test client (anonymous redirect, register, wrong-password error, correct login, access while authenticated, logout, re-protection) before delivery.
