from django.urls import path
from . import views

urlpatterns = [
    path('', views.hospitality_landing_view, name='hospitality_home'),
]