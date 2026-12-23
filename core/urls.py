from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('media-test/', views.media_test, name='media_test'),
]