from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Car
from .forms import CarForm

# Create your views here.

# First parameter of function views is always request
def homepage(request) -> HttpResponse:
    return render(request,'homepage.html')


def all_cars(request):
    cars = Car.objects.all()
    return render(request,'all_cars.html',{'cars':cars})

# view function ---> urls ----> template

def car_details(request, id):
    car = get_object_or_404(Car, id=id) # gets the car from db that matches the id, or shows a 404 page
    return render(request, 'car_details.html',{'car':car})

# Full CRUD

def create_car(request):
    if request.method == 'POST':
        form = CarForm(request.POST) # creates a form and adds the body of the request to the form

        if form.is_valid(): # validates that the form matches the model validation
            car = form.save() # save the instance of car in db that is in the form
            return redirect('/cars')
    else:
        form = CarForm() # empty form for GET requests (invalid POST keeps its errors)
    return render(request, 'car_form.html', {'form':form})


def update_car(request, id):
    car = get_object_or_404(Car, id=id)
    if request.method == 'POST':
        form = CarForm(request.POST, instance=car) # creates a form and adds the body of the request to the form

        if form.is_valid(): # validates that the form matches the model validation
            car = form.save() # save the instance of car in db that is in the form
            return redirect(f'/cars/{car.id}')
    else:
        form = CarForm(instance=car) # form filled with the car's current data
    return render(request, 'car_form.html', {'form':form})


def delete_car(request, id):
    car = get_object_or_404(Car, id=id) # gets the car from db based on id
    if request.method == 'POST': # only delete on POST so visiting the url can't delete
        car.delete() # deletes the car with the given id
    return redirect('/cars') # redirects the user to /cars
