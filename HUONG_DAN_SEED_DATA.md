# 🌱 HƯỚNG DẪN SEED DỮ LIỆU MẪU

## 📋 Tổng quan

Dự án có các file seed để tạo dữ liệu mẫu cho từng chức năng, giúp bạn test và demo dễ dàng hơn.

---

## 🚀 Cách sử dụng

### **Cách 1: Chạy tất cả seed cùng lúc (KHUYẾN NGHỊ)**

```powershell
cd library_proj
python manage.py seed_all
```

Lệnh này sẽ chạy tất cả các seed commands:
- ✅ Tài khoản demo (admin, thủ thư, khách hàng)
- ✅ Gói thành viên
- ✅ Sách mẫu
- ✅ Phòng và booking
- ✅ Thanh toán mẫu

---

### **Cách 2: Chạy từng seed riêng lẻ**

#### 1. **Seed tài khoản demo**
```powershell
python manage.py seed_demo
```

**Tạo các tài khoản:**
- `admin1234` / `admin1234` - Admin
- `thuthu` / `thuthu123` - Thủ thư
- `khach` / `khach123` - Khách hàng (thành viên)
- `thanhvien1` / `member123` - Thành viên
- `sinhvien1` / `student123` - Sinh viên (cần đổi mật khẩu)
- `khachmoi` / `newpass123` - Khách mới (chưa là thành viên)

---

#### 2. **Seed gói thành viên**
```powershell
python manage.py seed_membership
```

**Tạo các gói:**
- Gói 1 tháng - 50,000 VNĐ
- Gói 3 tháng - 130,000 VNĐ (tiết kiệm 20k)
- Gói 6 tháng - 250,000 VNĐ (tiết kiệm 50k)
- Gói 12 tháng - 480,000 VNĐ (tiết kiệm 120k)
- Gói tuần - 15,000 VNĐ (tạm ngừng)

---

#### 3. **Seed sách mẫu**
```powershell
python manage.py seed_books
```

**Tạo 15+ đầu sách** thuộc nhiều thể loại:
- Văn học
- Kỹ năng sống
- Công nghệ
- Lịch sử
- Giáo dục
- v.v.

---

#### 4. **Seed phòng và booking**
```powershell
python manage.py seed_rooms
```

**Tạo:**
- 17 phòng học (Phòng 03-20, trừ 16-18)
- Booking ngẫu nhiên cho hôm nay
- Mỗi phòng có 30-40% khả năng bị đặt ở mỗi slot thời gian

---

#### 5. **Seed thanh toán mẫu**
```powershell
python manage.py seed_payment
```

**Tạo các thanh toán với trạng thái khác nhau:**
- ⏳ Chờ thanh toán (pending)
- ✅ Đã thanh toán (completed)
- Có cả thanh toán từ user đã có và email mới

**Lưu ý:** Cần chạy `seed_membership` trước để có gói thành viên.

---

## 📊 Dữ liệu được tạo

### **Tài khoản:**
- 3 tài khoản quản trị (admin, thủ thư)
- 3-4 tài khoản khách hàng với các trạng thái khác nhau

### **Gói thành viên:**
- 4-5 gói thành viên với giá và thời hạn khác nhau

### **Sách:**
- 15+ đầu sách đa dạng thể loại

### **Phòng:**
- 17 phòng học với booking mẫu

### **Thanh toán:**
- 3-4 thanh toán với các trạng thái khác nhau

---

## 🔄 Chạy lại seed

**Nếu muốn chạy lại seed:**
- Dữ liệu sẽ được **cập nhật** (update) nếu đã tồn tại
- Hoặc **tạo mới** nếu chưa có

**Để xóa dữ liệu cũ:**
- Vào Django Admin và xóa thủ công
- Hoặc dùng Django shell:
  ```python
  python manage.py shell
  >>> from accounts.models import *
  >>> User.objects.filter(username__in=['khach', 'thanhvien1']).delete()
  ```

---

## ⚠️ Lưu ý

1. **Chạy migrations trước:**
   ```powershell
   python manage.py migrate
   ```

2. **Thứ tự chạy seed (nếu chạy riêng):**
   1. `seed_demo` - Tạo tài khoản
   2. `seed_membership` - Tạo gói thành viên
   3. `seed_books` - Tạo sách
   4. `seed_rooms` - Tạo phòng (cần có user)
   5. `seed_payment` - Tạo thanh toán (cần có membership)

3. **Mật khẩu mặc định:**
   - Tất cả mật khẩu đều là demo
   - **Nhớ đổi mật khẩu** trước khi deploy thực tế!

---

## 🎯 Kiểm tra dữ liệu

Sau khi seed, bạn có thể:

1. **Vào Admin:** http://127.0.0.1:8000/admin/
   - Xem tất cả dữ liệu đã được tạo
   
2. **Đăng nhập với tài khoản demo:**
   - Admin: `admin1234` / `admin1234`
   - Thủ thư: `thuthu` / `thuthu123`
   - Khách: `khach` / `khach123`

3. **Kiểm tra các chức năng:**
   - Xem danh sách sách
   - Xem phòng và booking
   - Xem thanh toán và gói thành viên

---

## 📝 Các file seed commands

- `accounts/management/commands/seed_demo.py` - Tài khoản
- `accounts/management/commands/seed_membership.py` - Gói thành viên
- `accounts/management/commands/seed_payment.py` - Thanh toán
- `accounts/management/commands/seed_all.py` - Chạy tất cả
- `books/management/commands/seed_books.py` - Sách
- `rooms/management/commands/seed_rooms.py` - Phòng

---

## 💡 Tips

- Chạy `seed_all` lần đầu để có đầy đủ dữ liệu
- Có thể chạy từng seed riêng để thêm dữ liệu cụ thể
- Xem log để biết dữ liệu nào được tạo/cập nhật

