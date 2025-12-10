from django.core.management.base import BaseCommand
from rooms.models import Room, RoomBooking
from django.contrib.auth.models import User
from datetime import date, time, timedelta
import random


class Command(BaseCommand):
    help = "Seed dữ liệu phòng và booking mẫu."

    def handle(self, *args, **options):
        # Tạo phòng
        rooms_data = []
        for i in range(3, 21):
            if i not in [16, 17, 18]:  # Bỏ qua phòng 16, 17, 18 như trong hình
                room_name = f"Phòng {i:02d}"
                capacity = random.randint(4, 12)
                equipment = "Máy chiếu, Bảng, Wi-Fi" if i % 2 == 0 else "Bảng, Wi-Fi"
                room, created = Room.objects.get_or_create(
                    name=room_name,
                    defaults={
                        'capacity': capacity,
                        'equipment': equipment,
                        'description': f'Phòng học nhóm với sức chứa {capacity} người',
                    }
                )
                rooms_data.append(room)
                if created:
                    self.stdout.write(f'Created: {room.name}')
        
        # Tạo booking mẫu cho hôm nay
        today = date.today()
        users = User.objects.all()
        
        if not users.exists():
            self.stdout.write(self.style.WARNING('No users found. Please create users first.'))
            return
        
        # Giờ làm việc: 7:00 - 16:00
        time_slots = [
            (time(7, 0), time(8, 0)),
            (time(8, 0), time(9, 0)),
            (time(9, 0), time(10, 0)),
            (time(10, 0), time(11, 0)),
            (time(11, 0), time(12, 0)),
            (time(12, 0), time(13, 0)),
            (time(13, 0), time(14, 0)),
            (time(14, 0), time(15, 0)),
            (time(15, 0), time(16, 0)),
        ]
        
        # Xóa booking cũ của hôm nay
        RoomBooking.objects.filter(booking_date=today).delete()
        
        # Tạo booking ngẫu nhiên
        booking_count = 0
        for room in rooms_data:
            # Mỗi phòng có 30-50% khả năng bị đặt ở mỗi slot
            for start, end in time_slots:
                if random.random() < 0.4:  # 40% khả năng bị đặt
                    user = random.choice(users)
                    booking, created = RoomBooking.objects.get_or_create(
                        room=room,
                        booking_date=today,
                        start_time=start,
                        end_time=end,
                        defaults={
                            'user': user,
                            'purpose': 'Học nhóm',
                            'status': 'confirmed',
                        }
                    )
                    if created:
                        booking_count += 1
        
        self.stdout.write(
            self.style.SUCCESS(
                f'\nDone! Created {len(rooms_data)} rooms and {booking_count} bookings for today.'
            )
        )

