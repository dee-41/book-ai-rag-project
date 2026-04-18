from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.list_books),
    path('add/', views.add_book),
    path('ask/', views.ask)
]
