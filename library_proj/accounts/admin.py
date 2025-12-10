from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from .models import Profile, Membership, Payment

# Đăng ký Profile inline với User
class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = 'Thông tin bổ sung'
    fields = ('phone', 'address', 'id_number', 'date_of_birth', 'is_member', 'membership_expires_at', 
              'is_first_login', 'must_change_password')

# Custom Admin Actions cho phân quyền
@admin.action(description='Gán quyền Thủ thư (Librarian) cho người dùng đã chọn')
def make_librarian(modeladmin, request, queryset):
    """Gán quyền thủ thư: is_staff=True"""
    queryset.update(is_staff=True)
    modeladmin.message_user(request, f'Đã gán quyền Thủ thư cho {queryset.count()} người dùng.')

@admin.action(description='Gỡ quyền Thủ thư khỏi người dùng đã chọn')
def remove_librarian(modeladmin, request, queryset):
    """Gỡ quyền thủ thư: is_staff=False, không gỡ superuser"""
    queryset.filter(is_superuser=False).update(is_staff=False)
    modeladmin.message_user(request, f'Đã gỡ quyền Thủ thư khỏi {queryset.filter(is_superuser=False).count()} người dùng.')

@admin.action(description='Kích hoạt tài khoản đã chọn')
def activate_users(modeladmin, request, queryset):
    queryset.update(is_active=True)
    modeladmin.message_user(request, f'Đã kích hoạt {queryset.count()} tài khoản.')

@admin.action(description='Vô hiệu hóa tài khoản đã chọn')
def deactivate_users(modeladmin, request, queryset):
    # Không vô hiệu hóa superuser
    queryset.filter(is_superuser=False).update(is_active=False)
    modeladmin.message_user(request, f'Đã vô hiệu hóa {queryset.filter(is_superuser=False).count()} tài khoản.')

# Tùy chỉnh UserAdmin
class CustomUserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_superuser', 'is_active', 'date_joined', 'get_groups')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined', 'groups')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-date_joined',)
    actions = [make_librarian, remove_librarian, activate_users, deactivate_users]
    
    # Nhóm thông tin trong form
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Thông tin cá nhân', {'fields': ('first_name', 'last_name', 'email')}),
        ('Quyền truy cập', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'description': 'Quản lý quyền truy cập và phân quyền cho người dùng'
        }),
        ('Ngày tháng', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2'),
        }),
    )
    
    def save_model(self, request, obj, form, change):
        """Khi tạo user mới, tự động set bắt buộc đổi mật khẩu"""
        super().save_model(request, obj, form, change)
        if not change:  # Nếu là tạo mới
            profile, created = Profile.objects.get_or_create(user=obj)
            if created:
                profile.is_first_login = True
                profile.must_change_password = True
                profile.created_at = timezone.now()
                profile.save()
    
    def get_groups(self, obj):
        """Hiển thị các nhóm của user"""
        groups = obj.groups.all()
        if groups:
            return ', '.join([g.name for g in groups])
        return 'Không có nhóm'
    get_groups.short_description = 'Nhóm'

# Bỏ đăng ký User mặc định và đăng ký lại với CustomUserAdmin
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Admin cho Membership
@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration_days', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('price',)
    
    fieldsets = (
        ('Thông tin gói', {
            'fields': ('name', 'price', 'duration_days', 'description')
        }),
        ('Trạng thái', {
            'fields': ('is_active',)
        }),
    )


# Admin Actions cho Payment
@admin.action(description='Xác nhận thanh toán và tạo tài khoản cho các thanh toán đã chọn')
def confirm_payment_and_create_account(modeladmin, request, queryset):
    """Xác nhận thanh toán và tạo tài khoản nếu chưa có"""
    from django.contrib.auth.models import User
    import random
    import string
    
    confirmed = 0
    accounts_created = 0
    
    for payment in queryset.filter(status='pending'):
        payment.status = 'completed'
        payment.paid_at = timezone.now()
        payment.save()
        confirmed += 1
        
        # Tạo tài khoản nếu chưa có user và chưa tạo
        if not payment.user and not payment.account_created:
            # Tạo username từ email
            base_username = payment.email.split('@')[0]
            username = base_username
            counter = 1
            while User.objects.filter(username=username).exists():
                username = f"{base_username}{counter}"
                counter += 1
            
            # Tạo password tạm thời (8 ký tự random)
            temp_password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
            
            # Tạo user
            user = User.objects.create_user(
                username=username,
                email=payment.email,
                password=temp_password,
                first_name=payment.first_name,
                last_name=payment.last_name,
                is_active=True
            )
            
            # Tạo profile với thông tin thành viên
            profile, created = Profile.objects.get_or_create(user=user)
            profile.phone = payment.phone
            profile.is_member = True
            profile.membership_expires_at = timezone.now() + timedelta(days=payment.membership.duration_days)
            profile.is_first_login = True
            profile.must_change_password = True
            profile.created_at = timezone.now()
            profile.save()
            
            # Cập nhật payment
            payment.user = user
            payment.account_created = True
            payment.username_created = username
            payment.notes = f"Tài khoản: {username}, Mật khẩu tạm: {temp_password}"
            payment.save()
            
            accounts_created += 1
        elif payment.user and not payment.account_created:
            # Cập nhật thành viên cho user đã có
            profile, created = Profile.objects.get_or_create(user=payment.user)
            profile.is_member = True
            if profile.membership_expires_at and profile.membership_expires_at > timezone.now():
                # Gia hạn từ ngày hết hạn hiện tại
                profile.membership_expires_at += timedelta(days=payment.membership.duration_days)
            else:
                # Gia hạn từ bây giờ
                profile.membership_expires_at = timezone.now() + timedelta(days=payment.membership.duration_days)
            profile.save()
            
            payment.account_created = True
            payment.save()
    
    modeladmin.message_user(request, 
        f'Đã xác nhận {confirmed} thanh toán. Tạo {accounts_created} tài khoản mới.')

@admin.action(description='Hủy các thanh toán đã chọn')
def cancel_payments(modeladmin, request, queryset):
    queryset.update(status='cancelled')
    modeladmin.message_user(request, f'Đã hủy {queryset.count()} thanh toán.')

# Admin cho Payment
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('payment_code', 'email', 'membership', 'amount', 'payment_method', 
                   'status', 'account_created', 'created_at', 'paid_at')
    list_filter = ('status', 'payment_method', 'account_created', 'created_at')
    search_fields = ('payment_code', 'email', 'transaction_id', 'phone', 'username_created')
    readonly_fields = ('payment_code', 'created_at', 'updated_at', 'account_created', 'username_created')
    ordering = ('-created_at',)
    actions = [confirm_payment_and_create_account, cancel_payments]
    
    fieldsets = (
        ('Thông tin thanh toán', {
            'fields': ('payment_code', 'membership', 'amount', 'payment_method', 'status')
        }),
        ('Thông tin đăng ký', {
            'fields': ('email', 'first_name', 'last_name', 'phone', 'user')
        }),
        ('Giao dịch', {
            'fields': ('transaction_id', 'paid_at')
        }),
        ('Tài khoản', {
            'fields': ('account_created', 'username_created')
        }),
        ('Ghi chú', {
            'fields': ('notes',)
        }),
        ('Thông tin hệ thống', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('user', 'membership')

# Cập nhật Profile Admin
# Unregister nếu đã được đăng ký trước đó
try:
    admin.site.unregister(Profile)
except admin.sites.NotRegistered:
    pass

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'get_email', 'get_full_name', 'is_member', 
                   'is_membership_active', 'is_first_login', 'must_change_password')
    list_filter = ('is_member', 'is_first_login', 'must_change_password', 
                  'user__is_staff', 'user__is_superuser', 'user__is_active')
    search_fields = ('user__username', 'user__email', 'user__first_name', 'user__last_name', 
                    'phone', 'id_number')
    readonly_fields = ('user', 'created_at', 'updated_at')
    
    fieldsets = (
        ('Thông tin cơ bản', {
            'fields': ('user', 'phone', 'address', 'id_number', 'date_of_birth')
        }),
        ('Thành viên', {
            'fields': ('is_member', 'membership_expires_at')
        }),
        ('Trạng thái đăng nhập', {
            'fields': ('is_first_login', 'must_change_password')
        }),
        ('Thông tin hệ thống', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_email(self, obj):
        return obj.user.email
    get_email.short_description = 'Email'
    
    def get_full_name(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}".strip() or obj.user.username
    get_full_name.short_description = 'Họ tên'
    
    def is_membership_active(self, obj):
        return obj.is_membership_active()
    is_membership_active.boolean = True
    is_membership_active.short_description = 'Thành viên còn hạn'

# Tùy chỉnh Admin Site
admin.site.site_header = "Hệ thống quản lý thư viện"
admin.site.site_title = "Admin Library"
admin.site.index_title = "Trang quản trị"
