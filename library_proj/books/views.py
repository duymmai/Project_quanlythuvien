from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Book


def book_list(request):
    """Danh sách tất cả sách với tìm kiếm và lọc"""
    books = Book.objects.all()
    
    # Tìm kiếm
    search_query = request.GET.get('q', '')
    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(author__icontains=search_query) |
            Q(isbn__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(category__icontains=search_query)
        )
    
    # Lọc theo thể loại
    category = request.GET.get('category', '')
    if category:
        books = books.filter(category=category)
    
    # Lọc theo trạng thái
    status = request.GET.get('status', '')
    if status:
        books = books.filter(status=status)
    
    # Lấy danh sách thể loại để hiển thị filter
    categories = Book.objects.values_list('category', flat=True).distinct().exclude(category='')
    
    # Phân trang đơn giản (có thể cải thiện sau)
    context = {
        'books': books,
        'search_query': search_query,
        'selected_category': category,
        'selected_status': status,
        'categories': categories,
        'total_books': books.count(),
    }
    
    return render(request, 'books/book_list.html', context)


def book_detail(request, book_id):
    """Chi tiết một cuốn sách"""
    book = get_object_or_404(Book, id=book_id)
    
    # Lấy các sách cùng thể loại (gợi ý)
    related_books = Book.objects.filter(
        category=book.category
    ).exclude(id=book_id)[:4]
    
    context = {
        'book': book,
        'related_books': related_books,
    }
    
    return render(request, 'books/book_detail.html', context)
