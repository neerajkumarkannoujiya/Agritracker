from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='data_dashboard'),
    path('add-field/', views.add_field, name='add_field'),
    path('add-crop/', views.add_crop, name='add_crop'),
]
