from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'total_copies', 'available_copies', 'status', 'is_available', 'created_at')
    list_filter = ('status', 'category', 'created_at', 'publication_year')
    search_fields = ('title', 'author', 'isbn', 'publisher', 'description')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Thông tin cơ bản', {
            'fields': ('title', 'author', 'isbn', 'category')
        }),
        ('Chi tiết xuất bản', {
            'fields': ('publisher', 'publication_year', 'cover_image')
        }),
        ('Mô tả', {
            'fields': ('description',)
        }),
        ('Quản lý kho', {
            'fields': ('total_copies', 'available_copies', 'status'),
            'description': 'Quản lý số lượng và trạng thái sách'
        }),
        ('Thông tin hệ thống', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        # Đảm bảo available_copies không vượt quá total_copies
        if obj.available_copies > obj.total_copies:
            obj.available_copies = obj.total_copies
        super().save_model(request, obj, form, change)
