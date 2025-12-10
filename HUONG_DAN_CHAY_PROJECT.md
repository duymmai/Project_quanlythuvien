# 📚 HƯỚNG DẪN CHẠY PROJECT THƯ VIỆN

## Bước 1: Kích hoạt Virtual Environment

Mở PowerShell hoặc Command Prompt và chạy:

**Windows PowerShell:**
```powershell
cd "N:\A Project"
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**
```cmd
cd "N:\A Project"
venv\Scripts\activate.bat
```

Khi kích hoạt thành công, bạn sẽ thấy `(venv)` ở đầu dòng lệnh.

---

## Bước 2: Di chuyển vào thư mục project

```powershell
cd library_proj
```

---

## Bước 3: Chạy Development Server

```powershell
python manage.py runserver
```

Hoặc chạy trên port khác (ví dụ: 8080):
```powershell
python manage.py runserver 8080
```

---

## Bước 4: Mở trình duyệt

Truy cập: **http://127.0.0.1:8000/**

---

## 📍 Các trang quan trọng

1. **Trang chủ**: http://127.0.0.1:8000/
2. **Danh sách sách**: http://127.0.0.1:8000/books/
3. **Đặt phòng**: http://127.0.0.1:8000/rooms/
4. **Admin Panel**: http://127.0.0.1:8000/admin/
5. **Admin Dashboard**: http://127.0.0.1:8000/admin/dashboard/

---

## 🔑 Tài khoản Demo (nếu đã chạy seed_demo)

**Quản trị viên:**
- Username: `admin1234`
- Password: `admin1234`

**Thủ thư:**
- Username: `thuthu`
- Password: `thuthu123`

**Khách hàng:**
- Username: `khach`
- Password: `khach123`

---

## ⚡ Các lệnh hữu ích khác

### Tạo tài khoản demo:
```powershell
python manage.py seed_demo
```

### Tạo superuser mới:
```powershell
python manage.py createsuperuser
```

### Chạy migrations (nếu cần):
```powershell
python manage.py migrate
```

### Xem danh sách migrations:
```powershell
python manage.py showmigrations
```

### Dừng server:
Nhấn `Ctrl + C` trong terminal

---

## ⚠️ Lưu ý

- Đảm bảo virtual environment đã được kích hoạt trước khi chạy
- Nếu gặp lỗi port đã được sử dụng, đổi sang port khác: `runserver 8080`
- Database SQLite sẽ được tạo tự động tại `db.sqlite3`

---

## 🐛 Xử lý lỗi thường gặp

**Lỗi: ModuleNotFoundError**
- Kiểm tra virtual environment đã kích hoạt chưa
- Chạy: `pip install -r requirements.txt`

**Lỗi: Port already in use**
- Đổi port: `python manage.py runserver 8080`
- Hoặc tắt process đang dùng port 8000

**Lỗi: No module named 'django'**
- Kích hoạt lại virtual environment
- Cài đặt lại: `pip install Django`

