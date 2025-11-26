from django.urls import path
from . import views

urlpatterns = [
    path('weather/', views.WeatherAPIView.as_view(), name='weather'),
]
