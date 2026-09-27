from django.shortcuts import render, redirect
from .models import Student
from .serializers import StudentSerializer
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser


@csrf_exempt
def student_list(request):
    
    if request.method == "GET":
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return JsonResponse(serializer.data, safe=False)

    elif request.method == "POST":
        data = JSONParser().parse(request)
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)


@csrf_exempt
def student_detail(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return HttpResponse(status=404)

    if request.method == "GET":
        serializer = StudentSerializer(student)
        return JsonResponse(serializer.data)

    elif request.method == "PUT":
        data = JSONParser().parse(request)
        serializer = StudentSerializer(student, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors, status=400)

    elif request.method == "DELETE":
        student.delete()
        return HttpResponse(status=204)



def home(req):
    return render(req, 'home.html')


def about(req):
    return render(req, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def students(request):
    all_students = Student.objects.all()

    return render(request,'students.html',{'students': all_students})

def admission(request):
    return render(request, 'admission.html')


def result(request):
    return render(request, 'result.html')


def profile(request):
    return render(request, 'index.html')

def portfolio(request):
    return render(request, 'portfolio.html')


def add_student(request):

    if request.method == "POST":

        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        Student.objects.create(
            name=name,
            email=email,
            age=age,
            phone=phone,
            address=address
        )

        return redirect('students')

    return render(request, 'add_student.html')


# =========================
# READ
# =========================

def students(request):

    all_students = Student.objects.all()

    return render(
        request,
        'students.html',
        {'students': all_students}
    )


# =========================
# UPDATE
# =========================

def update_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":

        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.phone = request.POST.get('phone')
        student.address = request.POST.get('address')

        student.save()

        return redirect('students')

    return render(
        request,
        'update_student.html',
        {'student': student}
    )


# =========================
# DELETE
# =========================

def delete_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":

        student.delete()

        return redirect('students')

    return render(
        request,
        'delete_student.html',
        {'student': student}
    )