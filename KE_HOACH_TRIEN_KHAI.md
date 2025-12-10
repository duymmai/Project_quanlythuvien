# 📋 KẾ HOẠCH TRIỂN KHAI HỆ THỐNG THÀNH VIÊN

## 🎯 Yêu cầu chính:

1. **Admin/Thủ thư cấp tài khoản** → Khách đăng nhập → Làm thủ tục
2. **Khách tự đăng ký thành viên** → Thanh toán 50k/tháng → Tự động cấp tài khoản
3. **Lần đầu đăng nhập:** Bắt buộc cập nhật thông tin + đổi mật khẩu

---

## 📊 Models cần tạo/cập nhật:

### 1. Profile (cập nhật)
- `is_first_login` (Boolean) - Kiểm tra lần đầu đăng nhập
- `must_change_password` (Boolean) - Bắt buộc đổi mật khẩu
- `address` (CharField) - Địa chỉ
- `id_number` (CharField) - Số CMND/CCCD (tùy chọn)
- `date_of_birth` (DateField) - Ngày sinh

### 2. Membership (mới)
- `name` - Tên gói (ví dụ: "Gói 1 tháng")
- `price` - Giá (50000)
- `duration_days` - Số ngày (30)
- `is_active` - Có đang bán không

### 3. Payment (mới)
- `user` - Người thanh toán (ForeignKey, null=True - có thể chưa có tài khoản)
- `membership` - Gói thành viên
- `amount` - Số tiền
- `payment_method` - Phương thức thanh toán (bank_transfer, qr_code)
- `payment_code` - Mã thanh toán (để tra cứu)
- `status` - Trạng thái (pending, completed, failed)
- `transaction_id` - Mã giao dịch từ ngân hàng
- `paid_at` - Thời gian thanh toán thành công
- `created_at` - Thời gian tạo

---

## 🔄 Flow hoạt động:

### Flow 1: Admin/Thủ thư cấp tài khoản
1. Admin tạo tài khoản trong Django Admin
2. Tạo tài khoản với username/password mặc định
3. `is_active=True`, `is_first_login=True`, `must_change_password=True`
4. Khách nhận thông tin đăng nhập
5. Đăng nhập lần đầu → Bắt buộc cập nhật thông tin + đổi mật khẩu

### Flow 2: Khách tự đăng ký + thanh toán
1. Khách vào trang đăng ký thành viên
2. Chọn gói (50k/tháng)
3. Điền thông tin: email, họ tên, số điện thoại
4. Nhận QR code / Thông tin chuyển khoản
5. Khách chuyển khoản / Quét QR
6. Admin xác nhận thanh toán (hoặc tự động nếu có webhook)
7. Tự động tạo tài khoản:
   - Username tự động (dựa trên email)
   - Password tạm thời (gửi qua email)
   - `is_active=True`, `is_first_login=True`, `must_change_password=True`
8. Gửi email thông báo + thông tin đăng nhập
9. Khách đăng nhập lần đầu → Bắt buộc cập nhật thông tin + đổi mật khẩu

---

## 🛠️ Các tính năng cần triển khai:

1. ✅ Cập nhật Profile model
2. ✅ Tạo Membership model
3. ✅ Tạo Payment model
4. ✅ Trang đăng ký thành viên
5. ✅ Trang thanh toán (QR code/Chuyển khoản)
6. ✅ Middleware kiểm tra lần đầu đăng nhập
7. ✅ Trang bắt buộc cập nhật thông tin lần đầu
8. ✅ Admin xác nhận thanh toán
9. ✅ Tự động tạo tài khoản sau khi thanh toán thành công
10. ✅ Gửi email thông tin đăng nhập

