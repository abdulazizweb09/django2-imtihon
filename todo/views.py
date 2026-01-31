from django.shortcuts import render,redirect
from .models import *
# Create your views here.

def student(request):
    students=Student.objects.all()

    context={
        'students':students
    }

    return render(request,'student.html',context)

def home(request):
    return render(request,'index.html')

def reja(request):
    reja=Reja.objects.all()

    context={
        'reja':reja
    }

    return render(request, 'reja.html',context)



def test(request,typ):


    context={}
    if typ=='bajarilmagan':
        bajarilmagan=Reja.objects.filter(bajarildi=False)
        context={
            'bajarilmagan':bajarilmagan,
            'typ':typ
        }
    elif typ == 'bitiruvchilar':
        bitiruvchilar = Student.objects.filter(kurs__gte=3)
        context={
            'bitiruvchilar':bitiruvchilar,
            'typ':typ
        }
    elif typ == 'kattalar':
        kattalar = Student.objects.filter(age__gt=20)
        context={
            'kattalar':kattalar,
            'typ':typ
        }
    elif typ == 'tugatgan':
        tugatgan = Student.objects.filter(kurs=4)
        context={
            'tugatgan':tugatgan,
            'typ':typ
        }

    return render(request,'test.html',context)


def delete(request,id):
    Reja.objects.filter(id=id).delete()

    return redirect('rejalar')

def add(request):
    students = Student.objects.all()  
    if request.method == 'POST':
        sarlavha = request.POST.get('sarlavha')
        batafsil = request.POST.get('batafsil')
        student_id = request.POST.get('student')
        student = Student.objects.get(id=student_id)

        Reja.objects.create(
            sarlavha=sarlavha,
            batafsil=batafsil,
            student=student,
            bajarildi=False
        )
        return redirect('rejalar')  

    context = {'students': students}
    return render(request, 'add.html', context)


def details(request,id):
    talaba=Student.objects.get(id=id)

    context={
        'talaba':talaba
    }

    return render(request ,'details.html',context)