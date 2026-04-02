from django.shortcuts import render
from django.http import HttpResponse
from .models import Student

# Create your views here.
def get_student(req, id):
    try:
        student = Student.objects.get(id=id)
        return HttpResponse(f"Name: {student.name}")
    except Student.DoesNotExist:
        return HttpResponse("Student not found")
    finally:
        print("view executed (finally block)")
        
