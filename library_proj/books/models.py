from django.db import models
from django.core.validators import MinValueValidator

class Book(models.Model):
    STATUS_CHOICES = [
        ('available', 'Còn sách'),
        ('borrowed', 'Đã mượn'),
        ('reserved', 'Đã đặt trước'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Tên sách')
    author = models.CharField(max_length=100, verbose_name='Tác giả')
    isbn = models.CharField(max_length=20, unique=True, blank=True, null=True, verbose_name='ISBN')
    publisher = models.CharField(max_length=100, blank=True, verbose_name='Nhà xuất bản')
    publication_year = models.IntegerField(
        blank=True, 
        null=True, 
        validators=[MinValueValidator(1000)],
        verbose_name='Năm xuất bản'
    )
    description = models.TextField(blank=True, verbose_name='Mô tả')
    category = models.CharField(max_length=50, blank=True, verbose_name='Thể loại')
    total_copies = models.IntegerField(default=1, validators=[MinValueValidator(0)], verbose_name='Tổng số bản')
    available_copies = models.IntegerField(default=1, validators=[MinValueValidator(0)], verbose_name='Số bản còn lại')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available', verbose_name='Trạng thái')
    cover_image = models.URLField(blank=True, verbose_name='Ảnh bìa (URL)')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Ngày thêm')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Ngày cập nhật')
    
    class Meta:
        verbose_name = 'Sách'
        verbose_name_plural = 'Sách'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['title', 'author']),
            models.Index(fields=['status', 'available_copies']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.author}"
    
    def is_available(self):
        """Kiểm tra sách còn có thể mượn không"""
        return self.available_copies > 0 and self.status == 'available'
    is_available.boolean = True
    is_available.short_description = 'Có thể mượn'
    
    def save(self, *args, **kwargs):
        # Tự động cập nhật status dựa trên available_copies
        if self.available_copies <= 0:
            self.status = 'borrowed'
        elif self.status == 'borrowed' and self.available_copies > 0:
            self.status = 'available'
        super().save(*args, **kwargs)
