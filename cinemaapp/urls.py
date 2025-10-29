from django.contrib import admin
from django.urls import include, path

from cinemaapp import views

urlpatterns = [
    path('form', views.form, name='form'),
]
