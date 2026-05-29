from django.urls import path

from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('postgres_commands/', views.postgres_commands, name='postgres_commands'),
]