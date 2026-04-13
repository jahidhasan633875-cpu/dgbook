from django.db import models

from django.contrib.auth.models import AbstractUser

# Create your models here.

class UserModel(AbstractUser):
      contact = models.IntegerField(null=True)

      def __str__(self):
            return self.username
     
 

class BookModel(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    published_date = models.DateField()

    def __str__(self):
        return self.title


class LibraryModel(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    total_books = models.IntegerField()

    def __str__(self):
        return self.name