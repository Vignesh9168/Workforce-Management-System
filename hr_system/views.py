from django.shortcuts import render
from django.views.generic import TemplateView

def login_page(request):
    return render(request, 'users/login.html')

def register_page(request):
    return render(request, 'users/register.html')

def dashboard_page(request):
    return render(request, 'dashboard.html')

def home_page(request):
    return render(request, 'base.html') # Just redirect or show landing
