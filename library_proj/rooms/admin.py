from django.contrib import admin
from .models import Room, RoomBooking


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity', 'equipment', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description', 'equipment')
    ordering = ('name',)


@admin.register(RoomBooking)
class RoomBookingAdmin(admin.ModelAdmin):
    list_display = ('room', 'user', 'booking_date', 'start_time', 'end_time', 'status', 'created_at')
    list_filter = ('status', 'booking_date', 'room', 'created_at')
    search_fields = ('room__name', 'user__username', 'user__email', 'purpose')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-booking_date', '-start_time')
    
    fieldsets = (
        ('Thông tin đặt phòng', {
            'fields': ('room', 'user', 'booking_date', 'start_time', 'end_time')
        }),
        ('Chi tiết', {
            'fields': ('purpose', 'status')
        }),
        ('Thông tin hệ thống', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
