
from django.contrib import admin
from .models import WeatherData, Notification

admin.site.register(WeatherData)
admin.site.register(Notification)