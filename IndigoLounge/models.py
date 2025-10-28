from django.db import models

# Create your models here.
class Post(models.Model):
    creation_date = models.DateTimeField('Creation date')

class Club(models.Model):
    name = models.CharField(max_length=200)
