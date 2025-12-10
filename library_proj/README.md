# Hệ thống quản lý thư viện

Dự án Django quản lý thư viện với các chức năng:
- Quản lý sách và tra cứu
- Đặt phòng học nhóm
- Quản lý tài khoản người dùng
- Admin dashboard

## Yêu cầu

- Python 3.8+
- Django 4.2

## Cài đặt và chạy dự án

### 1. Kích hoạt virtual environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 2. Cài đặt dependencies (nếu chưa có)

```bash
pip install -r requirements.txt
```

### 3. Chạy migrations

```bash
cd library_proj
python manage.py migrate
```

### 4. Tạo tài khoản demo (tùy chọn)

```bash
python manage.py seed_demo
```

Điều này sẽ tạo các tài khoản:
- **Admin**: `admin1234` / `admin1234`
- **Thủ thư**: `thuthu` / `thuthu123`
- **Khách hàng**: `khach` / `khach123`

### 5. Chạy development server

```bash
python manage.py runserver
```

Server sẽ chạy tại: **http://127.0.0.1:8000/**

### 6. Truy cập các trang

- **Trang chủ**: http://127.0.0.1:8000/
- **Admin**: http://127.0.0.1:8000/admin/
- **Dashboard Admin**: http://127.0.0.1:8000/admin/dashboard/
- **Danh sách sách**: http://127.0.0.1:8000/books/
- **Đặt phòng**: http://127.0.0.1:8000/rooms/

## Cấu trúc dự án

```
library_proj/
├── accounts/          # Quản lý tài khoản
├── books/            # Quản lý sách
├── rooms/            # Đặt phòng
├── library_proj/     # Settings và config
├── templates/        # HTML templates
└── manage.py         # Django management script
```

## Lưu ý

- Database: SQLite (file `db.sqlite3`)
- Email: Console backend (email sẽ hiển thị trong terminal)
- DEBUG: True (chỉ cho development)

