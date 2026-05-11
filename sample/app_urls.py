app/urls.py
from django.urls import path
from .views import (
    StudentListCreateAPIView,
    StudentDetailAPIView
)

urlpatterns = [
    path(
        '',
        StudentListCreateAPIView.as_view()
    ),

    path(
        '<int:id>/',
        StudentDetailAPIView.as_view()
    ),
]



