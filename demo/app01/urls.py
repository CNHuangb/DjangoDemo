"""
URL configuration for demo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path,re_path
from app01 import views

urlpatterns = [


    path('year/<int:year>', views.article_year, name='article_year'),
    
    path('<int:year>/<int:month>/<slug:flag>', views.article_flag, name='article_flag'),

    # 正则表达式
    re_path(r'^(?P<year>[0-9]{4})/(?P<month>[0-9]{2})$', views.article_month, name='article_month'),

    path('current',views.get_current_datetime, name='get_current_datetime'),
    path('list',views.list, name='list'),

    path('addarticle',views.addarticle, name='addarticle')
]






