# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import SignUpForm
from django.contrib.auth.decorators import login_required

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('product_list')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        # get username and password from POST data
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # user authentication
        user = authenticate(username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('product_list') # if its successful, redirect to product list
        else:
            # if authentication fails, show error message
            messages.error(request, 'Invalid username or password.')
            
    return render(request, 'registration/login.html')

# logout view
def logout_view(request):
    logout(request)
    return redirect('login')