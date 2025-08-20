from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from .models import *


def home(request: HttpRequest):
    cars = Car.objects.all()

    context = {
        'cars': cars
    }

    return render(request, 'autosalon/index.html', context)

def car(request: HttpRequest):
    cars = Car.objects.all()

    context = {
        'cars': cars
    }

    return render(request, 'autosalon/cars.html', context)

def brand(request: HttpRequest):
    brands = Brand.objects.all()

    context = {
        'brands': brands
    }

    return render(request, 'autosalon/brand.html', context)
