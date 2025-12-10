from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import date, timedelta, time
from .models import Room, RoomBooking


def room_reservation(request):
    """Trang đặt phòng với grid thời gian"""
    # Lấy ngày được chọn (mặc định là hôm nay)
    selected_date_str = request.GET.get('date', '')
    if selected_date_str:
        try:
            selected_date = date.fromisoformat(selected_date_str)
        except ValueError:
            selected_date = date.today()
    else:
        selected_date = date.today()
    
    # Lấy tất cả phòng
    rooms = Room.objects.filter(is_active=True).order_by('name')
    
    # Tạo danh sách time slots (7:00 - 16:00, mỗi slot 1 giờ)
    time_slots = []
    for hour in range(7, 17):  # 7:00 đến 16:00
        time_slots.append(time(hour, 0))
    
    # Lấy tất cả booking của ngày được chọn
    bookings = RoomBooking.objects.filter(
        booking_date=selected_date,
        status='confirmed'
    ).select_related('room', 'user')
    
    # Tạo dict để tra cứu nhanh: {room_id: {start_time: booking}}
    booking_dict = {}
    for booking in bookings:
        if booking.room_id not in booking_dict:
            booking_dict[booking.room_id] = {}
        booking_dict[booking.room_id][booking.start_time] = booking
    
    # Room và time slot được chọn (từ form)
    selected_room_id = request.GET.get('room')
    selected_time = request.GET.get('time')
    
    # Tạo availability grid đơn giản: {room_id: {time_str: booking_or_none}}
    availability_grid = {}
    for room in rooms:
        availability_grid[room.id] = {}
        for time_slot in time_slots:
            time_str = time_slot.strftime('%H:%M')
            booking = booking_dict.get(room.id, {}).get(time_slot)
            availability_grid[room.id][time_str] = booking
    
    # Tạo helper function để check booking trong template
    def is_booked(room_id, time_str):
        return availability_grid.get(room_id, {}).get(time_str) is not None
    
    # Tính thống kê
    total_slots = len(rooms) * len(time_slots)
    booked_count = 0
    for room_id in availability_grid:
        for time_str, booking in availability_grid[room_id].items():
            if booking is not None:
                booked_count += 1
    available_count = total_slots - booked_count
    selected_count = 1 if selected_room_id and selected_time else 0
    
    stats = {
        'booked_count': booked_count,
        'available_count': available_count,
        'selected_count': selected_count,
        'total_slots': total_slots,
    }
    
    context = {
        'rooms': rooms,
        'time_slots': time_slots,
        'selected_date': selected_date,
        'today': date.today(),
        'availability_grid': availability_grid,
        'is_booked': is_booked,
        'selected_room_id': int(selected_room_id) if selected_room_id and selected_room_id.isdigit() else None,
        'selected_time': selected_time,
        'prev_date': selected_date - timedelta(days=1),
        'next_date': selected_date + timedelta(days=1),
        'stats': stats,
    }
    
    return render(request, 'rooms/room_reservation.html', context)


@login_required
def book_room(request):
    """Xử lý đặt phòng"""
    if request.method == 'POST':
        room_id = request.POST.get('room_id')
        booking_date = request.POST.get('booking_date')
        start_time = request.POST.get('start_time')
        
        if not all([room_id, booking_date, start_time]):
            messages.error(request, 'Vui lòng điền đầy đủ thông tin.')
            return redirect('room_reservation')
        
        try:
            room = get_object_or_404(Room, id=room_id, is_active=True)
            booking_date_obj = date.fromisoformat(booking_date)
            start_time_obj = time.fromisoformat(start_time)
            end_time_obj = time(start_time_obj.hour + 1, 0)  # Mỗi slot 1 giờ
            
            # Kiểm tra xem slot đã bị đặt chưa
            existing_booking = RoomBooking.objects.filter(
                room=room,
                booking_date=booking_date_obj,
                start_time=start_time_obj,
                status='confirmed'
            ).exists()
            
            if existing_booking:
                messages.error(request, 'Khung giờ này đã được đặt. Vui lòng chọn khung giờ khác.')
                return redirect(f"{'room_reservation'}?date={booking_date}&room={room_id}&time={start_time}")
            
            # Tạo booking
            booking = RoomBooking.objects.create(
                room=room,
                user=request.user,
                booking_date=booking_date_obj,
                start_time=start_time_obj,
                end_time=end_time_obj,
                purpose=request.POST.get('purpose', 'Học nhóm'),
                status='confirmed'
            )
            
            messages.success(request, f'Đã đặt phòng {room.name} thành công!')
            return redirect(f"{'room_reservation'}?date={booking_date}")
            
        except Exception as e:
            messages.error(request, f'Có lỗi xảy ra: {str(e)}')
            return redirect('room_reservation')
    
    return redirect('room_reservation')
