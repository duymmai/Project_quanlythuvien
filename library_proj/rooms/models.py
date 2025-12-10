from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import time


class Room(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name='Tên phòng')
    capacity = models.IntegerField(
        default=4,
        validators=[MinValueValidator(1), MaxValueValidator(50)],
        verbose_name='Sức chứa'
    )
    description = models.TextField(blank=True, verbose_name='Mô tả')
    equipment = models.CharField(max_length=200, blank=True, verbose_name='Thiết bị')
    is_active = models.BooleanField(default=True, verbose_name='Đang hoạt động')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Ngày tạo')
    
    class Meta:
        verbose_name = 'Phòng'
        verbose_name_plural = 'Phòng'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class RoomBooking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Chờ xác nhận'),
        ('confirmed', 'Đã xác nhận'),
        ('cancelled', 'Đã hủy'),
    ]
    
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings', verbose_name='Phòng')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='room_bookings', verbose_name='Người đặt')
    booking_date = models.DateField(verbose_name='Ngày đặt')
    start_time = models.TimeField(verbose_name='Giờ bắt đầu')
    end_time = models.TimeField(verbose_name='Giờ kết thúc')
    purpose = models.CharField(max_length=200, blank=True, verbose_name='Mục đích sử dụng')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed', verbose_name='Trạng thái')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Ngày tạo')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Ngày cập nhật')
    
    class Meta:
        verbose_name = 'Đặt phòng'
        verbose_name_plural = 'Đặt phòng'
        ordering = ['booking_date', 'start_time']
        indexes = [
            models.Index(fields=['booking_date', 'room', 'start_time']),
        ]
    
    def __str__(self):
        return f"{self.room.name} - {self.booking_date} {self.start_time}-{self.end_time}"
    
    def clean(self):
        from django.core.exceptions import ValidationError
        if self.end_time <= self.start_time:
            raise ValidationError('Giờ kết thúc phải sau giờ bắt đầu.')
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
