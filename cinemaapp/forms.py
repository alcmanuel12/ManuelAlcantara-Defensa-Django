

from django import forms
from cinemaapp.models import Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = '__all__'
        labels = {
                'title': 'Title of the movie',
                'synopsis': 'Short plot summary',
                'genre': 'Movie genre',
                'director': 'Director’s full name',
                'release_year': 'Year of release',
                'duration': 'Duration (in minutes)',
                'release_date': 'Release date',
                'announcement_date': 'Announcement date',
                'has_subtitles': 'Has subtitles',
                'subtitles_language': 'Subtitles language',
                'imdb': 'IMDB URL',
                'rating': 'Average rating (0-10)'
            }
        
        widgets = {
                'synopsis': forms.Textarea(),
                'release_date': forms.DateInput(attrs={'type': 'date'}),
                'announcement_date': forms.DateInput(attrs={'type': 'date'}),
            }
        
        error_messages = {
                'title': {
                    'required': "The title of the movie is required",
                    'max_length': "The title of the movie must not be more than 100 characters long"
                },
                'synopsis': {
                    'required': "Short plot summary is required",
                    'max_length': "Maximum 1000 characters allowed"
                },
                'genre': {
                    'required': "The genre of the movie is required",
                    'max_length': "The genre of the movie must not be more than 20 characters long"
                },
                'director': {
                    'required': "The director’s full name is required",
                    'max_length': "The director’s name must not be more than 100 characters long"
                },
                'release_year': {
                    'required': "The year of release is required",
                },
                'duration': {
                    'required': "The duration is required",
                },
                'release_date': {
                    'required': "The release date is required",
                },
                'announcement_date': {
                    'required': "The announcement date is required",
                },
                'has_subtitles': {
                    'required': "This field is required",
                },
                'subtitles_language': {
                    'required': "Please specify a language",
                },
                'rating': {
                    'invalid': "The average rating must be between 0,0 and 10,0",
                }
            }