from django.urls import path

from .views import home, brand, car

urlpatterns = [
    path('', home, name='home'),
    path('brands/', brand, name='brand'),
    path('cars/', car, name='car'),
]
