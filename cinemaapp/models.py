from django.db import models
from django.core.exceptions import ValidationError

# Validadores personalizados

def valida_año(value):
    if value < 1900:
        raise ValidationError('The year of release must not be earlier than 1900')

def valida_duracion(value):
    if value < 1 or value > 500:
        raise ValidationError('The duration must be between 1 and 500 minutes')

def valida_rating(value):
    if value < 0 or value > 10:
        raise ValidationError('The average rating must be between 0,0 and 10,0')

class Movie(models.Model):
    title = models.CharField(max_length=100, blank=False)
    synopsis = models.TextField(max_length=1000, blank=False)
    genre = models.CharField(max_length=20, blank=False)
    director = models.CharField(max_length=100, blank=False)
    release_year = models.IntegerField(blank=False, validators=[valida_año])
    duration = models.IntegerField(blank=False, validators=[valida_duracion])
    release_date = models.DateField(blank=False)
    announcement_date = models.DateField(blank=False)
    has_subtitles = models.BooleanField(blank=False)
    subtitles_language = models.CharField(max_length=50, blank=True)
    imdb = models.URLField(blank=True, null=True)
    rating = models.DecimalField( max_digits=3, decimal_places=1, blank=True, null=True, validators=[valida_rating])


    def clean(self):
        super().clean()
        if self.announcement_date > self.release_date:
            raise ValidationError('The announcement date must be before the release date')
