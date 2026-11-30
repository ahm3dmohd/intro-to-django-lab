from django.urls import path
from . import views


urlpatterns = [
    path('', views.homepage),
    path('cars/', views.all_cars),
    path('cars/<int:id>/', views.car_details),
    path('cars/create/', views.create_car),
    path('cars/<int:id>/edit', views.update_car),
    path('cars/<int:id>/delete', views.delete_car),
]
