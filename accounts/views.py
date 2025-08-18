from django.contrib.auth.models import User
from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth import authenticate, login, logout
from .forms import EditUserForm


# Create your views here.
def login_user(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/')

    return render(request, 'accounts/login.html', {})


def logout_user(request):
    logout(request)
    return redirect('/')


def register_user(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        if password == password2:
            user = User.objects.create_user(first_name=first_name, last_name=last_name, username=username, email=email,
                                            password=password)
            login(request, user)
            return redirect('/')
        else:
            return render(request, 'accounts/register.html', {'error': "passwords do not match"})

    return render(request, 'accounts/register.html', {})


def edit_profile(request):
    if request.user.is_authenticated:
        user = request.user
        form = EditUserForm(instance=user)
    else:
        return redirect('accounts:register')
    if request.method == 'POST':
        form = EditUserForm(instance=user, data=request.POST)
        if form.is_valid():
            form.save()

    return render(request, 'accounts/edit_user.html', {'form': form})
