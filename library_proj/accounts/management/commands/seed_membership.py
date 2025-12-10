from django.core.management.base import BaseCommand
from accounts.models import Membership


class Command(BaseCommand):
    help = "Seed các gói thành viên mẫu vào hệ thống."

    def handle(self, *args, **options):
        memberships_data = [
            {
                "name": "Gói 1 tháng",
                "price": 50000,
                "duration_days": 30,
                "description": "Gói thành viên 1 tháng với đầy đủ quyền lợi sử dụng thư viện.",
                "is_active": True,
            },
            {
                "name": "Gói 3 tháng",
                "price": 130000,
                "duration_days": 90,
                "description": "Gói thành viên 3 tháng, tiết kiệm 20.000 VNĐ so với đóng 3 tháng riêng lẻ.",
                "is_active": True,
            },
            {
                "name": "Gói 6 tháng",
                "price": 250000,
                "duration_days": 180,
                "description": "Gói thành viên 6 tháng, tiết kiệm 50.000 VNĐ. Phù hợp cho học sinh, sinh viên.",
                "is_active": True,
            },
            {
                "name": "Gói 12 tháng",
                "price": 480000,
                "duration_days": 365,
                "description": "Gói thành viên 1 năm, tiết kiệm 120.000 VNĐ. Gói ưu đãi nhất!",
                "is_active": True,
            },
            {
                "name": "Gói tuần",
                "price": 15000,
                "duration_days": 7,
                "description": "Gói thử nghiệm 1 tuần cho người dùng mới.",
                "is_active": False,  # Tạm ngừng bán
            },
        ]

        created_count = 0
        updated_count = 0

        for idx, membership_data in enumerate(memberships_data, 1):
            membership, created = Membership.objects.update_or_create(
                name=membership_data['name'],
                defaults=membership_data
            )
            if created:
                created_count += 1
                status_msg = f'[{idx}] [OK] Created membership: ID {membership.id} - {membership.price:,.0f} VND ({membership.duration_days} days)'
                self.stdout.write(self.style.SUCCESS(status_msg))
            else:
                updated_count += 1
                status_msg = f'[{idx}] [UPDATE] Updated membership: ID {membership.id} - {membership.price:,.0f} VND'
                self.stdout.write(self.style.WARNING(status_msg))

        self.stdout.write(
            self.style.SUCCESS(
                f'\n[DONE] Created {created_count} new memberships, updated {updated_count} memberships.'
            )
        )

