from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Album(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    release_data = models.DateField(auto_now_add=True)
    rating = models.FloatField(default=0)
    number_of_songs = models.IntegerField(default=0)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="albums", null=True, blank=True)

    def __str__(self):
        return f"{self.title} , {self.rating}"

