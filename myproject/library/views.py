from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from rest_framework.permissions import AllowAny
from .models import Book
from .serializers import BookSerializer


class BookView(ModelViewSet):
    queryset = Book.objects.all()
    permissions = [AllowAny]
    serializer_class = BookSerializer   
