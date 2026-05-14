from django.http import HttpResponse
from django.shortcuts import render 

def home(request):
    # return HttpResponse("Hello,world. You are at home page")
    return render(request, 'webapp/index.html')

def about(request):
    # return HttpResponse("Hello,world. You are at about page")
    return render(request, 'webapp/about.html')

def contact(request):
    # return HttpResponse("Hello,world. You are at contact page")
    return render(request, 'webapp/contact.html')