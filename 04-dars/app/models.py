from django.db import models

class User(models.Model):
    first_name = models.CharField(max_length=30)
    surname = models.CharField(max_length=100)
    age = models.IntegerField() 
    def __str__(self):
       return f"{self.first_name} {self.surname} {self.age} yosh"

class Blogs(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

