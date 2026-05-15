from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import path, include
from django.views.generic import TemplateView

import users.views

urlpatterns = [
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('admin/', admin.site.urls),
    path('register/', users.views.register_view, name='register'),
    path('login/', users.views.login_view, name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
]