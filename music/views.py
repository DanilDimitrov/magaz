from django.shortcuts import render

# Create your views here.
from .models import Artist, Music


def create_artist(request):
    if request.POST:
        artist = Artist(
            fullname="Armin", artistName="Armin", rating=5.0
        )
        artist.save()

def getArtists(request):
    artists = Artist.objects.all()
    print(artists)

