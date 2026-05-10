from django.urls import path
from .views import ProductView

urlpatterns = [
    # This matches /products/ (Used for GET all and POST)
    path('products/', ProductView.as_view()), 
    
    # This matches /products/1/ (Used for PUT and GET one)
    path('products/<int:pk>/', ProductView.as_view()),
]