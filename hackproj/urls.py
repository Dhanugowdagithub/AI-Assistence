"""
URL configuration for hackproj project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from aiapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',views.home_view,name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('forgotpass/', views.forgotpass, name='forgotpass'),
    path('menu_dashboard/', views.menu_dashboard, name='menu_dashboard'),
    path('check_in/', views.check_in, name='check_in'),
    path('happy/', views.happy_view, name='happy'),
    path('dailyguide/', views.dailyguide, name='dailyguide'),
    path('terapist/', views.terapist, name='terapist'),
    path('accessibility/', views.accessibility, name='accessibility'),
    path('emotion/', views.emotion, name='emotion'),
    path('medical_availability/', views.medical_availability, name='medical_availability'),
    path('resource_recognition/',views.resource_recognition,name='resource_recognition'),
    path('cdnlines/',views.cdnlines,name='cdnlines'),
    path('reset-password/<int:user_id>/',views.reset_password,name='reset_password'),
]
