from email import message
from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login, logout
from .forms import SignUpForm

# Create your views here.
def home(request):
    if request.user.is_authenticated:
    
        if request.method == 'POST' and 'switch_service' in request.POST:
            selected_service = request.POST.get('switch_service')
            return render(request, 'home.html', {'selected_service': selected_service})
       
        selected_service = request.session.get('selected_service', 'flights')
        return render(request, 'home.html', {'selected_service': selected_service})

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)  
        if user is not None:
            login(request, user)
            messages.success(request, 'You have been logged in')
            return redirect('home')
        else:
            messages.success(request, 'There was an error logging in, please try again')
            return redirect('home')
    else:
         return render(request, 'home.html')

def logout_user(request):
    logout(request)
    messages.success(request, 'You have been logged out')
    return redirect('home')

def register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, 'You have been registered')
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'register.html', {'form': form})

def view_user(request):
    if request.user.is_authenticated:
        user_info = request.user
        return render(request, 'user.html', {'user_info': user_info})
    else:
        messages.success(request, 'You must be logged in to view this page')
        return redirect('home')
