# from django.shortcuts import render, redirect
# from card.models import Emplyees
# from django.template import Context
# from django.template.context_processors import request
#
#
# def index(request):
#     emp=Emplyees.objects.all()
#     Context={
#         'emp':emp,
#     }
#     return render('request','index.html',Context)
#
# def add(request):
#     if request.method=="POST":
#         name=request.POST.get('name')
#         email=request.POST.get('email')
#         address=request.POST.get('address')
#         phone=request.POST.get('phone')
#
#         emp=Emplyees(
#             name=name,
#             email=email,
#             address=address,
#             phone=phone,
#         )
#         emp.save()
#         return redirect('home')
#
#     return render('request','index.html')