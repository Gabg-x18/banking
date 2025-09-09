# authentication/admin.py

from django.contrib import admin
from .models import Country, Department, City

# Registra solo tus modelos
admin.site.register(Country)
admin.site.register(Department)
admin.site.register(City)

