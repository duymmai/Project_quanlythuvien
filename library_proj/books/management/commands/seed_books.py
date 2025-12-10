from django.core.management.base import BaseCommand
from books.models import Book


class Command(BaseCommand):
    help = "Seed dữ liệu sách mẫu vào hệ thống."

    def handle(self, *args, **options):
        books_data = [
            {
                "title": "Đắc Nhân Tâm",
                "author": "Dale Carnegie",
                "isbn": "978-0-671-02703-2",
                "publisher": "NXB Trẻ",
                "publication_year": 2020,
                "description": "Cuốn sách nổi tiếng về nghệ thuật ứng xử và giao tiếp trong cuộc sống.",
                "category": "Kỹ năng sống",
                "total_copies": 5,
                "available_copies": 3,
                "cover_image": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400",
            },
            {
                "title": "Nhà Giả Kim",
                "author": "Paulo Coelho",
                "isbn": "978-0-06-112241-5",
                "publisher": "NXB Hội Nhà Văn",
                "publication_year": 2019,
                "description": "Câu chuyện về hành trình tìm kiếm kho báu và ý nghĩa cuộc sống của cậu bé chăn cừu.",
                "category": "Văn học",
                "total_copies": 4,
                "available_copies": 2,
                "cover_image": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400",
            },
            {
                "title": "Tôi Tài Giỏi, Bạn Cũng Thế",
                "author": "Adam Khoo",
                "isbn": "978-604-1-00123-4",
                "publisher": "NXB Phụ Nữ",
                "publication_year": 2021,
                "description": "Phương pháp học tập hiệu quả và phát triển tư duy.",
                "category": "Giáo dục",
                "total_copies": 6,
                "available_copies": 4,
                "cover_image": "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=400",
            },
            {
                "title": "Sapiens: Lược Sử Loài Người",
                "author": "Yuval Noah Harari",
                "isbn": "978-0-06-231609-7",
                "publisher": "NXB Trẻ",
                "publication_year": 2020,
                "description": "Lịch sử tiến hóa của loài người từ thời kỳ đồ đá đến hiện đại.",
                "category": "Lịch sử",
                "total_copies": 3,
                "available_copies": 1,
                "cover_image": "https://images.unsplash.com/photo-1532012197267-da84d127e765?w=400",
            },
            {
                "title": "Clean Code",
                "author": "Robert C. Martin",
                "isbn": "978-0-13-235088-4",
                "publisher": "Prentice Hall",
                "publication_year": 2019,
                "description": "Hướng dẫn viết code sạch và dễ bảo trì cho lập trình viên.",
                "category": "Công nghệ",
                "total_copies": 4,
                "available_copies": 2,
                "cover_image": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=400",
            },
            {
                "title": "Dế Mèn Phiêu Lưu Ký",
                "author": "Tô Hoài",
                "isbn": "978-604-1-00001-1",
                "publisher": "NXB Kim Đồng",
                "publication_year": 2022,
                "description": "Câu chuyện phiêu lưu của chú dế mèn qua các vùng đất khác nhau.",
                "category": "Văn học thiếu nhi",
                "total_copies": 8,
                "available_copies": 6,
                "cover_image": "https://images.unsplash.com/photo-1532012197267-da84d127e765?w=400",
            },
            {
                "title": "Tư Duy Nhanh và Chậm",
                "author": "Daniel Kahneman",
                "isbn": "978-0-374-27563-1",
                "publisher": "NXB Trẻ",
                "publication_year": 2021,
                "description": "Khám phá về hai hệ thống tư duy của con người: nhanh và chậm.",
                "category": "Tâm lý học",
                "total_copies": 5,
                "available_copies": 3,
                "cover_image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400",
            },
            {
                "title": "Hackers & Painters",
                "author": "Paul Graham",
                "isbn": "978-0-596-00731-2",
                "publisher": "O'Reilly Media",
                "publication_year": 2020,
                "description": "Những suy nghĩ về lập trình, khởi nghiệp và sáng tạo.",
                "category": "Công nghệ",
                "total_copies": 3,
                "available_copies": 1,
                "cover_image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=400",
            },
            {
                "title": "Người Trồng Rừng",
                "author": "Jean Giono",
                "isbn": "978-2-07-036822-8",
                "publisher": "NXB Hội Nhà Văn",
                "publication_year": 2019,
                "description": "Câu chuyện cảm động về một người đàn ông trồng rừng suốt đời.",
                "category": "Văn học",
                "total_copies": 4,
                "available_copies": 4,
                "cover_image": "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=400",
            },
            {
                "title": "Atomic Habits",
                "author": "James Clear",
                "isbn": "978-0-7352-1129-2",
                "publisher": "Avery",
                "publication_year": 2021,
                "description": "Xây dựng thói quen tốt và loại bỏ thói quen xấu một cách hiệu quả.",
                "category": "Kỹ năng sống",
                "total_copies": 6,
                "available_copies": 4,
                "cover_image": "https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?w=400",
            },
            {
                "title": "Lập Trình Python Cơ Bản",
                "author": "Nguyễn Văn A",
                "isbn": "978-604-1-00234-5",
                "publisher": "NXB Giáo Dục",
                "publication_year": 2022,
                "description": "Giáo trình Python từ cơ bản đến nâng cao cho người mới bắt đầu.",
                "category": "Công nghệ",
                "total_copies": 7,
                "available_copies": 5,
                "cover_image": "https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=400",
            },
            {
                "title": "Truyện Kiều",
                "author": "Nguyễn Du",
                "isbn": "978-604-1-00056-7",
                "publisher": "NXB Văn Học",
                "publication_year": 2020,
                "description": "Tác phẩm kinh điển của văn học Việt Nam, kể về cuộc đời Thúy Kiều.",
                "category": "Văn học",
                "total_copies": 5,
                "available_copies": 3,
                "cover_image": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400",
            },
            {
                "title": "Design Patterns",
                "author": "Gang of Four",
                "isbn": "978-0-201-63361-0",
                "publisher": "Addison-Wesley",
                "publication_year": 2019,
                "description": "Các mẫu thiết kế phổ biến trong lập trình hướng đối tượng.",
                "category": "Công nghệ",
                "total_copies": 4,
                "available_copies": 2,
                "cover_image": "https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=400",
            },
            {
                "title": "Sống Đẹp",
                "author": "Thích Nhất Hạnh",
                "isbn": "978-604-1-00145-6",
                "publisher": "NXB Phương Đông",
                "publication_year": 2021,
                "description": "Những bài học về sống đẹp và hạnh phúc từ thiền sư Thích Nhất Hạnh.",
                "category": "Tâm linh",
                "total_copies": 6,
                "available_copies": 4,
                "cover_image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400",
            },
            {
                "title": "Lịch Sử Việt Nam",
                "author": "Nhiều tác giả",
                "isbn": "978-604-1-00345-8",
                "publisher": "NXB Giáo Dục",
                "publication_year": 2022,
                "description": "Tổng hợp lịch sử Việt Nam từ thời kỳ dựng nước đến hiện đại.",
                "category": "Lịch sử",
                "total_copies": 5,
                "available_copies": 3,
                "cover_image": "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=400",
            },
        ]

        created_count = 0
        updated_count = 0

        for idx, book_data in enumerate(books_data, 1):
            book, created = Book.objects.update_or_create(
                isbn=book_data.get('isbn'),
                defaults=book_data
            )
            if created:
                created_count += 1
                self.stdout.write(f'[{idx}] Created book: ID {book.id}')
            else:
                updated_count += 1
                self.stdout.write(f'[{idx}] Updated book: ID {book.id}')

        self.stdout.write(
            self.style.SUCCESS(
                f'\nDone! Created {created_count} new books, updated {updated_count} books.'
            )
        )

