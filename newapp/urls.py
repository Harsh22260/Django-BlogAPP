from django.contrib import admin # type: ignore
from django.urls import path # type: ignore
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('<str:slug>', views.blogpost, name="blogpost"),
]
