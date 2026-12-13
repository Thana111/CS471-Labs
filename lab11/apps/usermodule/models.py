from django.db import models


# ---------- Lab 8 / Lab 11 Task 1: one address per student (ForeignKey) ----------

class Address(models.Model):
    city = models.CharField(max_length=50)

    def __str__(self):
        return self.city


class Student(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    address = models.ForeignKey(Address, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


# ---------- Lab 11 Task 2: many addresses per student (ManyToManyField) ----------

class Address2(models.Model):
    city = models.CharField(max_length=50)

    def __str__(self):
        return self.city


class Student2(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    addresses = models.ManyToManyField(Address2)

    def __str__(self):
        return self.name


# ---------- Lab 11 Task 3: a table with an image, handled through a Django form ----------

class Photo(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='photos/')

    def __str__(self):
        return self.title
