from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from django.contrib.auth.views import LogoutView


def home(request):
    return render(request, 'home.html')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('home/', home, name='home_page'),
    path('accounts/logout/', LogoutView.as_view(next_page='home'), name='logout'),
]