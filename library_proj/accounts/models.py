from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True, verbose_name='Số điện thoại')
    address = models.TextField(blank=True, verbose_name='Địa chỉ')
    id_number = models.CharField(max_length=20, blank=True, verbose_name='Số CMND/CCCD')
    date_of_birth = models.DateField(null=True, blank=True, verbose_name='Ngày sinh')
    
    # Kiểm tra lần đầu đăng nhập
    is_first_login = models.BooleanField(default=True, verbose_name='Lần đầu đăng nhập')
    must_change_password = models.BooleanField(default=False, verbose_name='Bắt buộc đổi mật khẩu')
    
    # Thông tin thành viên
    is_member = models.BooleanField(default=False, verbose_name='Là thành viên')
    membership_expires_at = models.DateTimeField(null=True, blank=True, verbose_name='Hết hạn thành viên')
    
    created_at = models.DateTimeField(null=True, blank=True, verbose_name='Ngày tạo')
    updated_at = models.DateTimeField(null=True, blank=True, verbose_name='Ngày cập nhật')

    class Meta:
        verbose_name = 'Hồ sơ'
        verbose_name_plural = 'Hồ sơ'

    def __str__(self):
        return self.user.username
    
    def is_membership_active(self):
        """Kiểm tra thành viên còn hạn không"""
        if not self.is_member:
            return False
        if self.membership_expires_at:
            return self.membership_expires_at > timezone.now()
        return True
    is_membership_active.boolean = True
    is_membership_active.short_description = 'Thành viên còn hạn'


class Membership(models.Model):
    """Gói thành viên"""
    name = models.CharField(max_length=100, verbose_name='Tên gói')
    price = models.DecimalField(max_digits=10, decimal_places=0, verbose_name='Giá (VNĐ)')
    duration_days = models.IntegerField(verbose_name='Thời hạn (ngày)')
    description = models.TextField(blank=True, verbose_name='Mô tả')
    is_active = models.BooleanField(default=True, verbose_name='Đang bán')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Gói thành viên'
        verbose_name_plural = 'Gói thành viên'
        ordering = ['price']

    def __str__(self):
        return f"{self.name} - {self.price:,.0f} VNĐ"


class Payment(models.Model):
    """Thanh toán thành viên"""
    STATUS_CHOICES = [
        ('pending', 'Chờ thanh toán'),
        ('completed', 'Đã thanh toán'),
        ('failed', 'Thất bại'),
        ('cancelled', 'Đã hủy'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('bank_transfer', 'Chuyển khoản'),
        ('qr_code', 'QR Code'),
        ('cash', 'Tiền mặt'),
    ]
    
    # Có thể chưa có user (nếu đăng ký mới)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, 
                             related_name='payments', verbose_name='Người dùng')
    email = models.EmailField(verbose_name='Email đăng ký')
    first_name = models.CharField(max_length=100, blank=True, verbose_name='Họ')
    last_name = models.CharField(max_length=100, blank=True, verbose_name='Tên')
    phone = models.CharField(max_length=20, blank=True, verbose_name='Số điện thoại')
    
    membership = models.ForeignKey(Membership, on_delete=models.PROTECT, verbose_name='Gói thành viên')
    amount = models.DecimalField(max_digits=10, decimal_places=0, verbose_name='Số tiền')
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES, 
                                     default='bank_transfer', verbose_name='Phương thức')
    
    payment_code = models.CharField(max_length=50, unique=True, verbose_name='Mã thanh toán')
    transaction_id = models.CharField(max_length=100, blank=True, verbose_name='Mã giao dịch')
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='Trạng thái')
    
    # Thông tin tài khoản được tạo (nếu đăng ký mới)
    account_created = models.BooleanField(default=False, verbose_name='Đã tạo tài khoản')
    username_created = models.CharField(max_length=150, blank=True, verbose_name='Username được tạo')
    
    notes = models.TextField(blank=True, verbose_name='Ghi chú')
    paid_at = models.DateTimeField(null=True, blank=True, verbose_name='Thời gian thanh toán')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Ngày tạo')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Ngày cập nhật')

    class Meta:
        verbose_name = 'Thanh toán'
        verbose_name_plural = 'Thanh toán'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['payment_code', 'status']),
            models.Index(fields=['email', 'status']),
        ]

    def __str__(self):
        return f"{self.payment_code} - {self.amount:,.0f} VNĐ - {self.get_status_display()}"
