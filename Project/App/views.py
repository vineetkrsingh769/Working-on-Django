from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse("Welcome to the homepage!")

# def even_odd(request, number):
#     if number % 2 == 0:
#         return HttpResponse(f"{number} is Even")
#     else:
#         return HttpResponse(f"{number} is Odd")

# def user_by_email(request, email):
#     return HttpResponse(f"User email captured from URL: {email}")

# def article_detail(request, year, month, slug):
#     return HttpResponse(f"Article: {slug}, Published on: {month}/{year}")

def index(request):
    return render(request,'App/index.html')

def fruits_list(request):
    fruits=["Apple, Banana, Orange, Mango"]
    return render(request,'App/fruits_list.html',{'fruits': fruits})

def resume(request):
    return render(request, 'App/resume.html')