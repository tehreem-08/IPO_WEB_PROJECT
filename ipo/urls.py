 
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # 👈 Ye line add karo
    path('dashboard/', views.dashboard, name='dashboard'),
    path('ipo/', views.ipo_home, name='ipo_home'),
    path('ipo/list/', views.ipo_list, name='ipo_list'),
]
