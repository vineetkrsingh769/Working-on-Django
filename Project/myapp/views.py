from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user) 
            return redirect('/dashboard/')
        else:
            return HttpResponse("Invalid credentials")
    return render(request, 'login.html')

def dashboard(request):
    if request.user.is_authenticated:  
        return HttpResponse(f"Welcome {request.user.username}, you are logged in!")
    else:
        return redirect('/login/')

def logout_view(request):
    logout(request)  
    return redirect('/login/')
