
from django.contrib import admin
from django.urls import path
from studentDataApp.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', indexPage, name='home'),
    path('form/', formPage, name='form'),
]
