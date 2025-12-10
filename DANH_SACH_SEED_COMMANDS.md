# 📦 DANH SÁCH SEED COMMANDS

## ✅ Các file seed đã tạo:

### 1. **seed_all.py** ⭐ (Chạy tất cả)
```powershell
python manage.py seed_all
```
**Mô tả:** Chạy tất cả các seed commands cùng lúc

---

### 2. **seed_demo.py** (Tài khoản)
```powershell
python manage.py seed_demo
```
**Tạo:**
- `admin1234` / `admin1234` - Admin
- `thuthu` / `thuthu123` - Thủ thư  
- `khach` / `khach123` - Khách hàng (thành viên)
- `thanhvien1` / `member123` - Thành viên
- `sinhvien1` / `student123` - Sinh viên (cần đổi mật khẩu)
- `khachmoi` / `newpass123` - Khách mới

**Với đầy đủ Profile:**
- Thông tin cá nhân (phone, address, CMND)
- Trạng thái thành viên
- Trạng thái đăng nhập lần đầu

---

### 3. **seed_membership.py** ✅ (Gói thành viên)
```powershell
python manage.py seed_membership
```
**Tạo 5 gói:**
- Gói 1 tháng - 50,000 VNĐ
- Gói 3 tháng - 130,000 VNĐ
- Gói 6 tháng - 250,000 VNĐ  
- Gói 12 tháng - 480,000 VNĐ
- Gói tuần - 15,000 VNĐ (tạm ngừng)

---

### 4. **seed_payment.py** (Thanh toán)
```powershell
python manage.py seed_payment
```
**Tạo các thanh toán mẫu:**
- ⏳ Chờ thanh toán (pending)
- ✅ Đã thanh toán (completed)
- Có cả thanh toán từ user đã có và email mới

**Lưu ý:** Cần chạy `seed_membership` trước

---

### 5. **seed_books.py** (Sách) - Đã có sẵn
```powershell
python manage.py seed_books
```
**Tạo 15+ đầu sách** đa dạng thể loại

---

### 6. **seed_rooms.py** (Phòng) - Đã có sẵn
```powershell
python manage.py seed_rooms
```
**Tạo:**
- 17 phòng học
- Booking mẫu cho hôm nay

---

## 🚀 Khuyến nghị:

**Lần đầu setup:**
```powershell
python manage.py seed_all
```

**Hoặc chạy từng bước:**
```powershell
# Bước 1: Tài khoản
python manage.py seed_demo

# Bước 2: Gói thành viên
python manage.py seed_membership

# Bước 3: Sách
python manage.py seed_books

# Bước 4: Phòng
python manage.py seed_rooms

# Bước 5: Thanh toán (cần membership trước)
python manage.py seed_payment
```

---

## 📍 Vị trí file:

- `accounts/management/commands/seed_demo.py`
- `accounts/management/commands/seed_membership.py`
- `accounts/management/commands/seed_payment.py`
- `accounts/management/commands/seed_all.py`
- `books/management/commands/seed_books.py`
- `rooms/management/commands/seed_rooms.py`

---

Xem chi tiết trong file: `HUONG_DAN_SEED_DATA.md`

