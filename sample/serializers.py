serializers.py

from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    """Serializer for Student model."""

    class Meta:
        """Serializer for Student model."""
        model = Student
        fields = '__all__'
