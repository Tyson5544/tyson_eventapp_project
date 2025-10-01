from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('event/<int:pk>/', views.event_detail, name='event_detail'),
    path('event/<int:pk>/register/', views.register, name='register'),
    path('api/events/', views.events_api, name='events_api'),
    path('api/register/', views.register_api, name='register_api'),
]
