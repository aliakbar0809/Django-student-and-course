from django.urls import path
from .views import *

urlpatterns = [
    path('students/',students),
    path('student/<int:pk>',student),

    path('courses/',courses),
    path('course/<int:pk>',course)
]