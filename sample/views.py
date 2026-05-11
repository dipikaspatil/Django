views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Student
from .serializers import StudentSerializer


class StudentListCreateAPIView(APIView):
    """Handles GET and POST requests for students."""
    # GET /students
    def get(self, request):
        """Handles get"""
        # pylint: disable=no-member
        students = Student.objects.all().order_by('id')
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # POST /students
    def post(self, request):
        """Handles POST"""
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentDetailAPIView(APIView):
    """Handles PATCH requests for students."""
    # helper method
    def get_student(self, id):
        """Handles Get One Student"""
        try:
            # pylint: disable=no-member
            return Student.objects.get(id=id)
        except Student.DoesNotExist:
            return None

    # GET /students/<id>
    def get(self, request, id):
        """Handles Get One Student"""
        student = self.get_student(id)

        if not student:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = StudentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # PATCH /students/<id>
    def patch(self, request, id):
        """Handles PATCH"""
        student = self.get_student(id)

        if not student:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = StudentSerializer(
            student,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
