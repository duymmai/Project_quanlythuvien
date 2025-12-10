from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from accounts.models import Profile


class Command(BaseCommand):
    help = "Seed demo accounts for admin, thủ thư và khách hàng với đầy đủ thông tin Profile."

    def handle(self, *args, **options):
        User = get_user_model()
        accounts = [
            {
                "username": "admin1234",
                "email": "admin@example.com",
                "first_name": "Quản",
                "last_name": "Trị",
                "password": "admin1234",
                "is_staff": True,
                "is_superuser": True,
                "profile": {
                    "phone": "0901111111",
                    "address": "123 Đường Admin, Quận 1, TP.HCM",
                    "id_number": "001234567890",
                    "date_of_birth": None,
                    "is_first_login": False,
                    "must_change_password": False,
                    "is_member": False,
                }
            },
            {
                "username": "thuthu",
                "email": "librarian@example.com",
                "first_name": "Thu",
                "last_name": "Thư",
                "password": "thuthu123",
                "is_staff": True,
                "is_superuser": False,
                "profile": {
                    "phone": "0902222222",
                    "address": "456 Đường Thủ Thư, Quận 2, TP.HCM",
                    "id_number": "002234567890",
                    "date_of_birth": None,
                    "is_first_login": False,
                    "must_change_password": False,
                    "is_member": False,
                }
            },
            {
                "username": "khach",
                "email": "customer@example.com",
                "first_name": "Khách",
                "last_name": "Hàng",
                "password": "khach123",
                "is_staff": False,
                "is_superuser": False,
                "profile": {
                    "phone": "0903333333",
                    "address": "789 Đường Khách Hàng, Quận 3, TP.HCM",
                    "id_number": "003234567890",
                    "date_of_birth": None,
                    "is_first_login": False,
                    "must_change_password": False,
                    "is_member": True,
                    "membership_expires_at": timezone.now() + timedelta(days=30),
                }
            },
            {
                "username": "thanhvien1",
                "email": "member1@example.com",
                "first_name": "Thành",
                "last_name": "Viên Một",
                "password": "member123",
                "is_staff": False,
                "is_superuser": False,
                "profile": {
                    "phone": "0904444444",
                    "address": "101 Đường Thành Viên, Quận 4, TP.HCM",
                    "id_number": "004234567890",
                    "date_of_birth": None,
                    "is_first_login": False,
                    "must_change_password": False,
                    "is_member": True,
                    "membership_expires_at": timezone.now() + timedelta(days=15),
                }
            },
            {
                "username": "sinhvien1",
                "email": "student1@example.com",
                "first_name": "Sinh",
                "last_name": "Viên Một",
                "password": "student123",
                "is_staff": False,
                "is_superuser": False,
                "profile": {
                    "phone": "0905555555",
                    "address": "202 Đường Sinh Viên, Quận 5, TP.HCM",
                    "id_number": "005234567890",
                    "date_of_birth": None,
                    "is_first_login": True,  # Chưa đăng nhập lần đầu
                    "must_change_password": True,  # Bắt buộc đổi mật khẩu
                    "is_member": True,
                    "membership_expires_at": timezone.now() + timedelta(days=25),
                }
            },
            {
                "username": "khachmoi",
                "email": "newcustomer@example.com",
                "first_name": "Khách",
                "last_name": "Mới",
                "password": "newpass123",
                "is_staff": False,
                "is_superuser": False,
                "profile": {
                    "phone": "0906666666",
                    "address": "",
                    "id_number": "",
                    "date_of_birth": None,
                    "is_first_login": True,
                    "must_change_password": True,
                    "is_member": False,  # Chưa là thành viên
                    "membership_expires_at": None,
                }
            },
        ]

        created_count = 0
        updated_count = 0

        for idx, data in enumerate(accounts, 1):
            user, user_created = User.objects.get_or_create(
                username=data["username"],
                defaults={"email": data["email"]}
            )
            
            # Cập nhật thông tin user
            user.first_name = data["first_name"]
            user.last_name = data["last_name"]
            user.email = data["email"]
            user.is_staff = data["is_staff"]
            user.is_superuser = data["is_superuser"]
            user.set_password(data["password"])
            user.save()

            # Tạo hoặc cập nhật Profile
            profile_data = data.get("profile", {})
            profile, profile_created = Profile.objects.get_or_create(
                user=user,
                defaults={
                    "phone": profile_data.get("phone", ""),
                    "address": profile_data.get("address", ""),
                    "id_number": profile_data.get("id_number", ""),
                    "date_of_birth": profile_data.get("date_of_birth"),
                    "is_first_login": profile_data.get("is_first_login", True),
                    "must_change_password": profile_data.get("must_change_password", False),
                    "is_member": profile_data.get("is_member", False),
                    "membership_expires_at": profile_data.get("membership_expires_at"),
                    "created_at": timezone.now() if profile_created else None,
                }
            )
            
            # Cập nhật các field nếu profile đã tồn tại
            if not profile_created:
                for key, value in profile_data.items():
                    if hasattr(profile, key):
                        setattr(profile, key, value)
                profile.updated_at = timezone.now()
                profile.save()

            if user_created:
                created_count += 1
                status = "[NEW] Tao moi"
            else:
                updated_count += 1
                status = "[UPDATE] Cap nhat"

            member_status = "[MEMBER] Thanh vien" if profile.is_member else "[NON-MEMBER] Chua la thanh vien"
            first_login = "[FIRST] Can dang nhap lan dau" if profile.is_first_login else "[OK] Da dang nhap"

            self.stdout.write(
                self.style.SUCCESS(
                    f'[{idx}] {status} tai khoan: {user.username} - {data["password"]} | '
                    f'{member_status} | {first_login}'
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n[HOAN THANH] Đã tạo {created_count} tài khoản mới, cập nhật {updated_count} tài khoản.'
            )
        )
        self.stdout.write(self.style.NOTICE("\n[LUU Y] Hãy đổi mật khẩu trước khi deploy thực tế."))

