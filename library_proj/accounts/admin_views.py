from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.contrib.auth.models import User, Group
from django.db.models import Count, Q
from django.utils import timezone
from datetime import timedelta
from .models import Profile

@staff_member_required
def admin_dashboard(request):
    """Dashboard giám sát hệ thống cho Admin"""
    
    # Thống kê người dùng
    total_users = User.objects.count()
    active_users = User.objects.filter(is_active=True).count()
    staff_users = User.objects.filter(is_staff=True).count()
    superusers = User.objects.filter(is_superuser=True).count()
    regular_users = User.objects.filter(is_staff=False, is_superuser=False).count()
    
    # Người dùng mới trong 7 ngày qua
    week_ago = timezone.now() - timedelta(days=7)
    new_users_week = User.objects.filter(date_joined__gte=week_ago).count()
    
    # Người dùng mới trong 30 ngày qua
    month_ago = timezone.now() - timedelta(days=30)
    new_users_month = User.objects.filter(date_joined__gte=month_ago).count()
    
    # Phân bố theo nhóm
    groups_stats = Group.objects.annotate(
        user_count=Count('user')
    ).values('name', 'user_count')
    
    # Người dùng có đăng nhập gần đây (7 ngày)
    recent_login = User.objects.filter(last_login__gte=week_ago).count()
    
    # Người dùng chưa bao giờ đăng nhập
    never_logged_in = User.objects.filter(last_login__isnull=True).count()
    
    # Thống kê Profile
    profiles_with_phone = Profile.objects.exclude(phone='').count()
    profiles_without_phone = Profile.objects.filter(phone='').count()
    
    context = {
        'total_users': total_users,
        'active_users': active_users,
        'staff_users': staff_users,
        'superusers': superusers,
        'regular_users': regular_users,
        'new_users_week': new_users_week,
        'new_users_month': new_users_month,
        'groups_stats': groups_stats,
        'recent_login': recent_login,
        'never_logged_in': never_logged_in,
        'profiles_with_phone': profiles_with_phone,
        'profiles_without_phone': profiles_without_phone,
    }
    
    return render(request, 'admin/dashboard.html', context)

