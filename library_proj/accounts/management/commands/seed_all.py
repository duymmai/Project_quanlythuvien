from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = "Chạy tất cả các seed commands để tạo dữ liệu mẫu đầy đủ."

    def add_arguments(self, parser):
        parser.add_argument(
            '--skip-existing',
            action='store_true',
            help='Bỏ qua các dữ liệu đã tồn tại',
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('=' * 60))
        self.stdout.write(self.style.WARNING('🌱 BẮT ĐẦU SEED DỮ LIỆU MẪU'))
        self.stdout.write(self.style.WARNING('=' * 60))

        commands = [
            ('accounts', 'seed_demo', 'Tạo tài khoản demo'),
            ('accounts', 'seed_membership', 'Tạo gói thành viên'),
            ('books', 'seed_books', 'Tạo sách mẫu'),
            ('rooms', 'seed_rooms', 'Tạo phòng và booking'),
            ('accounts', 'seed_payment', 'Tạo thanh toán mẫu'),
        ]

        for app, command, description in commands:
            try:
                self.stdout.write(f'\n📦 [{app}] {description}...')
                call_command(command, verbosity=0)
                self.stdout.write(self.style.SUCCESS(f'✓ Hoàn thành: {description}'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'❌ Lỗi khi chạy {command}: {str(e)}'))
                continue

        self.stdout.write(self.style.SUCCESS('\n' + '=' * 60))
        self.stdout.write(self.style.SUCCESS('✅ HOÀN THÀNH TẤT CẢ SEED COMMANDS'))
        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write(self.style.NOTICE('\n💡 Bạn có thể truy cập Admin để xem dữ liệu đã được tạo.'))

