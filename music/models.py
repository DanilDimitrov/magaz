from django.db import models

# Create your models here.

    

class Artist(models.Model):
    fullname = models.CharField(max_length=100)
    artistName = models.CharField(max_length=255)
    rating = models.FloatField(default=0.0)

    def __str__(self):
        return self.artistName
    

class Music(models.Model):
    title = models.CharField(max_length=100)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
