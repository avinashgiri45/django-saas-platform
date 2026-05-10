from django.shortcuts import render, redirect
from django.http import HttpResponseForbidden
from django.contrib.auth import authenticate, login, logout
from functools import wraps

from core.models import Project, User


def role_required(role):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.role == role:
                return HttpResponseForbidden("You do not have permission to access this page.")
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            error_message = 'Invalid username or password'
            return render(request, 'login.html', {'error': error_message})
    
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        if password != password_confirm:
            return render(request, 'register.html', {'error': 'Passwords do not match'})
        
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})
        
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('home')
    
    return render(request, 'register.html')


def project_list(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    if not request.user.tenant:
        return render(request, 'error.html', {'message': 'You must be assigned to a tenant to view projects'})
    
    projects = Project.objects.filter(tenant=request.user.tenant)
    return render(request, 'project_list.html', {'projects': projects})


@role_required('admin')
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html', {})


def user_list(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    if not request.user.tenant:
        return render(request, 'error.html', {'message': 'You must be assigned to a tenant'})
    
    if not request.user.is_superuser and 'Admins' not in request.user.groups.values_list('name', flat=True):
        return redirect('forbidden')

    users = User.objects.filter(tenant=request.user.tenant)
    return render(request, 'user_list.html', {'users': users})


def user_create(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    if not request.user.tenant:
        return render(request, 'error.html', {'message': 'You must be assigned to a tenant'})
    
    if not request.user.is_superuser and 'Admins' not in request.user.groups.values_list('name', flat=True):
        return redirect('forbidden')

    if request.method == 'POST':
        from core.forms import UserForm
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.tenant = request.user.tenant
            user.save()
            # Assign default user group
            from django.contrib.auth.models import Group
            user_group = Group.objects.get(name='Users')
            user.groups.add(user_group)
            return redirect('user_list')
    else:
        from core.forms import UserForm
        form = UserForm()

    return render(request, 'user_form.html', {'form': form})