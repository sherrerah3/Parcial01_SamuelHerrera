from django.urls import path
from . import views

app_name = 'flights'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('registrar/', views.FlightCreateView.as_view(), name='create'),
    path('listar/', views.FlightListView.as_view(), name='list'),
    path('estadisticas/', views.FlightStatsView.as_view(), name='stats'),
]
