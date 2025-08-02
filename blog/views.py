from pyexpat.errors import messages
from django.shortcuts import render,redirect,get_object_or_404
from .models import Blog
from django.http import HttpResponse
from .forms import BlogForms,RagisterForm
from django.db.models import Q


def home(request):

    query = request.GET.get('q')

    if query:
        blog = Blog.objects.filter(Q(text__icontains=query) | Q(user__username__icontains=query))
    else:
        blog = Blog.objects.all()
    return render(request,'blog/home.html',{'blog':blog})

def add(request):
    if request.method == 'POST':
        form = BlogForms(request.POST,request.FILES)
        if form.is_valid():
            forms = form.save(commit=False)
            forms.user = request.user
            forms.save()
            return redirect('home')
    else:
        form = BlogForms()
    return render(request, 'blog/add.html', {'form': form})

def edit(request,pk):
    blog = get_object_or_404(Blog,pk=pk)

    if blog.user != request.user:
        return HttpResponse("Unauthorized", status=401)

    if request.method == 'POST':
        blogs = BlogForms(request.POST,request.FILES,instance=blog)
        if blogs.is_valid():
            blog = blogs.save(commit=False)
            blog.user = request.user 
            blog.save()
            return redirect('home')
    else:
        form = BlogForms(instance=blog)
    return render(request,'blog/add.html',{'form':form})


def delete(request,pk):
    blog = get_object_or_404(Blog,id=pk)

    if blog.user != request.user:
        return HttpResponse("Unauthorized", status=401)
    
    blog.delete()
    return redirect('home')
    

def ragister(request):
    
    if request.method == 'POST':
        data = RagisterForm(request.POST)
        if data.is_valid():
            data.save()
            messages.success(request, "Registration successful. You can now login.")
            return redirect('home')
    else:
        data = RagisterForm()
    return render(request,'blog/ragister.html',{'data':data})

from django.contrib.auth import authenticate,login as auth_login

def login(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)
        if user is not None:
            auth_login(request,user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'blog/login.html')

from django.contrib.auth import logout as auth_logout

def logout(request):
    auth_logout(request)
    return redirect('login')