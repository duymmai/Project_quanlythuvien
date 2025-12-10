from django.contrib import admin
from django.urls import path, include
from django.contrib.admin.views.decorators import staff_member_required

from . import views
from accounts import admin_views

urlpatterns = [
    path('admin/dashboard/', staff_member_required(admin_views.admin_dashboard), name='admin_dashboard'),
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('books/', include('books.urls')),  # books URLs
    path('rooms/', include('rooms.urls')),  # rooms URLs
    path('accounts/', include('accounts.urls')),   # custom urls
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout/password-reset
]
