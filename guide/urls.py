from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('terms/', views.terms, name='terms'),
    path('topics/add/', views.topic_add, name='topic_add'),
    path('terms/add/', views.add, name='add'),
    path('stats/', views.stats, name='stats'),
]
