from django.http import HttpResponse
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>Welcome to the IPO Web App!</h1>
        <p>This is your homepage.</p>
        <ul>
            <li><a href="/admin/">Admin Panel</a></li>
            <li><a href="/ipo/">IPO Module</a></li>
        </ul>
        <style>
            body { font-family: Arial; background-color: #f0f0f0; padding: 20px; }
            h1 { color: #3333cc; }
            ul li { margin: 10px 0; }
        </style>
    """)
from django.http import HttpResponse

def ipo_home(request):
    return HttpResponse("<h1>Welcome to the IPO Module!</h1>")
# ipo/views.py

from django.shortcuts import render
from .models import IPO

def ipo_list(request):
    ipos = IPO.objects.all()
    return render(request, 'ipo/ipo_list.html', {'ipos': ipos})
from django.shortcuts import render
from .models import IPO

def dashboard(request):
    ipos = IPO.objects.all()
    return render(request, 'ipo/dashboard.html', {'ipos': ipos})
