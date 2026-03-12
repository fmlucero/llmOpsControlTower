from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.overview, name='overview'),
    path('requests/', views.requests_explorer, name='requests_explorer'),
    path('models/', views.models_manager, name='models_manager'),
]
