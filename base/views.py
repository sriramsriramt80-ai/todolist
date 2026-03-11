from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from .models import Task
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
# Create your views here.

def login_view(request):
    if request.method == 'POST':
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user is not None:
            login(request, user)
            return redirect('/list')
        else:
            return render(request, 'index.html', {'error': 'Invalid username or password'})

    return render(request, 'index.html')
    
def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password1 = request.POST['password']
        password2 = request.POST['confirm_password']

        if password1 != password2:
            return render(request, 'register.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        User.objects.create_user(username=username, password=password1)
        return redirect('login')
    return render(request, 'register.html') 

def logout_view(request):
    logout(request)
    return redirect('login')

def tasklist(request):
    serch_query = request.GET.get('search', '')
    if serch_query:
        tasks = Task.objects.filter(user=request.user, title__icontains=serch_query)
    else:
        tasks = Task.objects.filter(user=request.user)
    count = tasks.filter(complete=False).count()
    return render(request, 'task_list.html', {'tasks': tasks, 'count': count})

def taskcreate(request):
    if request.method == 'POST':
        Task.objects.create(
            user = request.user,
            title = request.POST['title'],
            description = request.POST['description'],
            complete = 'complete' in request.POST
        )
        return redirect('list')
    return render(request, 'task_form.html')

def taskupdate(request, id):
    task = Task.objects.get(id=id)
    if request.method == 'POST':
        task.title = request.POST['title']
        task.description = request.POST['description']
        task.complete = 'complete' in request.POST
        task.save()
        return redirect('list')
    return render(request, 'task_form.html', {'task': task})

def taskdelete(request, id):
    task = Task.objects.get(id=id)
    if request.method == 'POST':
        task.delete()
        return redirect('list')
    return render(request, 'task_delete.html', {'task': task})
   


    