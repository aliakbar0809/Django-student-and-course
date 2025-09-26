from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Student, Course
from .serializator import StudentSerializer, CourseSerializer
from .filter import student_filter, course_filter
from .paginator import StudentCoursePagination



# CRUD STUDENT

@api_view(['POST', 'GET'])
def students(request):
    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'GET':
        students = Student.objects.all()
        students = student_filter(students, request.GET)

        paginator = StudentCoursePagination()
        result_page = paginator.paginate_queryset(students, request)

        serializer = StudentSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)



@api_view(['GET', 'PUT', 'DELETE', 'POST'])
def student(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response({'ошибка': 'Студент не найден'}, status=status.HTTP_404_NOT_FOUND)

    if request.method=='GET':     
        try:
            student = Student.objects.get(pk=pk,is_deleted=False)
            serializer = StudentSerializer(student)
            return Response(serializer.data)
        except Student.DoesNotExist:
            return Response({'Ошибка':'Студент не найден'},status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        student.delete()
        return Response({'сообщение': 'Студент удален'})

    if request.method == 'POST':  
        student.restore()
        return Response({'сообщение': 'Студент восстановлен'})




# CRUD COURSE
@api_view(['POST', 'GET'])
def courses(request):
    if request.method == 'POST':
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    courses = Course.objects.all()
    courses = course_filter(courses, request.GET)

    paginator = StudentCoursePagination()
    result_page = paginator.paginate_queryset(courses, request)
    serializer = CourseSerializer(result_page, many=True)
    return paginator.get_paginated_response(serializer.data)




@api_view(['GET', 'PUT', 'DELETE', 'POST'])
def course(request, pk):
    try:
        course = Course.objects.get(pk=pk)
    except Course.DoesNotExist:
        return Response({'ошибка': 'Курс не найден'}, status=status.HTTP_404_NOT_FOUND)

    if request.method=='GET':     
        try:
            course = Course.objects.get(pk=pk,is_deleted=False)
            serializer = CourseSerializer(course)
            return Response(serializer.data)
        except Course.DoesNotExist:
            return Response({'Ошибка':'Курс не найден'},status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        course.delete()
        return Response({'сообщение': 'Курс удален '})

    if request.method == 'POST':  
        course.restore()
        return Response({'сообщение': 'Курс восстановлен'})