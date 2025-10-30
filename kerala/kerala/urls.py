"""kerala URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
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
from apps import views
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/',views.index),
    path('admins/',views.admins),
    path('login/',views.login),
    path('login1/',views.login1),
    path('user/',views.user),
    path('review/',views.review),
    path('complaint/',views.complaint),
    path('registerbus/',views.registerbus),
    path('busroute/',views.busroute),
    path('busstop/',views.busstop),
    path('bustime/',views.bustime),
    path('ticketprice/',views.ticketprice),
    path('ticket/',views.ticket),
    path('regbus/',views.regbus),
    path('addbusr/',views.addbusr),
    path('addbusstop/',views.addbusstop),
    path('addbustime/',views.addbustime),
]
