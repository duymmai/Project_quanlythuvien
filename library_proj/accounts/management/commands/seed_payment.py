from django.core.management.base import BaseCommand
from django.utils import timezone
from accounts.models import Payment, Membership
from django.contrib.auth.models import User
import random
import string


class Command(BaseCommand):
    help = "Seed các thanh toán mẫu với nhiều trạng thái khác nhau."

    def generate_payment_code(self):
        """Tạo mã thanh toán ngẫu nhiên"""
        prefix = "PAY"
        random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        return f"{prefix}{random_part}"

    def handle(self, *args, **options):
        # Lấy gói thành viên 1 tháng
        membership_1month = Membership.objects.filter(name="Gói 1 tháng").first()
        if not membership_1month:
            self.stdout.write(
                self.style.ERROR('❌ Chưa có gói thành viên. Vui lòng chạy: python manage.py seed_membership')
            )
            return

        # Lấy một số user mẫu (nếu có)
        users = User.objects.filter(is_staff=False, is_superuser=False)[:3]

        payments_data = [
            {
                "email": "nguyenvana@example.com",
                "first_name": "Nguyễn",
                "last_name": "Văn A",
                "phone": "0901234567",
                "membership": membership_1month,
                "amount": membership_1month.price,
                "payment_method": "bank_transfer",
                "status": "pending",
                "notes": "Đang chờ thanh toán",
            },
            {
                "email": "tranthib@example.com",
                "first_name": "Trần",
                "last_name": "Thị B",
                "phone": "0912345678",
                "membership": membership_1month,
                "amount": membership_1month.price,
                "payment_method": "qr_code",
                "status": "pending",
                "notes": "Chưa thanh toán",
            },
            {
                "email": "levanc@example.com",
                "first_name": "Lê",
                "last_name": "Văn C",
                "phone": "0923456789",
                "membership": membership_1month,
                "amount": membership_1month.price,
                "payment_method": "bank_transfer",
                "status": "completed",
                "paid_at": timezone.now() - timezone.timedelta(days=2),
                "transaction_id": "TXN123456789",
                "notes": "Đã thanh toán thành công",
            },
        ]

        # Thêm thanh toán từ user đã có (nếu có)
        if users.exists():
            user = users.first()
            payments_data.append({
                "user": user,
                "email": user.email,
                "first_name": user.first_name or "Người",
                "last_name": user.last_name or "Dùng",
                "phone": "",
                "membership": membership_1month,
                "amount": membership_1month.price,
                "payment_method": "bank_transfer",
                "status": "completed",
                "paid_at": timezone.now() - timezone.timedelta(days=1),
                "transaction_id": "TXN987654321",
                "account_created": True,
                "notes": "Đã tạo tài khoản tự động",
            })

        created_count = 0
        updated_count = 0

        for idx, payment_data in enumerate(payments_data, 1):
            # Tạo mã thanh toán duy nhất
            payment_code = self.generate_payment_code()
            while Payment.objects.filter(payment_code=payment_code).exists():
                payment_code = self.generate_payment_code()

            payment_data['payment_code'] = payment_code

            # Kiểm tra email đã có payment chưa (để tránh trùng)
            existing = Payment.objects.filter(email=payment_data['email']).first()
            if existing:
                # Cập nhật payment cũ
                for key, value in payment_data.items():
                    if key != 'payment_code':  # Giữ mã cũ
                        setattr(existing, key, value)
                existing.save()
                updated_count += 1
                self.stdout.write(
                    self.style.WARNING(
                        f'[{idx}] ↻ Đã cập nhật thanh toán: {existing.payment_code} - {payment_data["email"]}'
                    )
                )
                continue

            payment = Payment(**payment_data)
            payment.save()
            created_count += 1

            status_text = {
                'pending': '[PENDING]',
                'completed': '[COMPLETED]',
                'failed': '[FAILED]',
                'cancelled': '[CANCELLED]',
            }.get(payment.status, '[UNKNOWN]')

            self.stdout.write(
                self.style.SUCCESS(
                    f'[{idx}] {status_text} Đã tạo thanh toán: {payment.payment_code} - '
                    f'{payment.email} - {payment.get_status_display()}'
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n[HOAN THANH] Đã tạo {created_count} thanh toán mới, cập nhật {updated_count} thanh toán.'
            )
        )
        self.stdout.write(
            self.style.NOTICE(
                '\n[LUU Y] Bạn có thể xác nhận thanh toán trong Admin để tự động tạo tài khoản.'
            )
        )

