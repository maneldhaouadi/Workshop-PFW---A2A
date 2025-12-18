from django.urls import path
from . import views

urlpatterns = [
    path('info/', views.get_agent_card),
    path('tasks/', views.handle_task),
]
