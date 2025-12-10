# 📋 PHÂN TÍCH: LOGIC TÀI KHOẢN KHÁCH

## 🔍 Tình trạng hiện tại

**Hiện tại:** Tự đăng ký (Self-Registration)
- Người dùng tự đăng ký qua form tại `/accounts/register/`
- Tài khoản được **kích hoạt ngay lập tức** (`is_active=True`)
- Có thể đăng nhập và sử dụng ngay sau khi đăng ký
- Không cần phê duyệt

---

## 📊 So sánh các phương án

### 1️⃣ **Tự đăng ký hoàn toàn** (Hiện tại)

**Ưu điểm:**
- ✅ Người dùng tự chủ, thuận tiện
- ✅ Giảm tải công việc cho admin/thủ thư
- ✅ Tăng trải nghiệm người dùng
- ✅ Phù hợp cho thư viện công cộng/quy mô lớn

**Nhược điểm:**
- ❌ Khó kiểm soát chất lượng tài khoản
- ❌ Dễ bị spam, fake accounts
- ❌ Không xác minh danh tính
- ❌ Rủi ro bảo mật cao hơn

---

### 2️⃣ **Admin/Thủ thư cấp tài khoản** (Thủ công)

**Ưu điểm:**
- ✅ Kiểm soát chặt chẽ
- ✅ Xác minh danh tính tốt
- ✅ Tránh spam/fake accounts
- ✅ Quản lý tập trung

**Nhược điểm:**
- ❌ Tốn thời gian của admin/thủ thư
- ❌ Người dùng phải đến thư viện
- ❌ Không thuận tiện, chậm trễ
- ❌ Không phù hợp thời đại số

---

### 3️⃣ **Hybrid: Tự đăng ký + Phê duyệt** ⭐ (KHUYẾN NGHỊ)

**Ưu điểm:**
- ✅ Người dùng tự đăng ký (tiện lợi)
- ✅ Admin/Thủ thư phê duyệt (kiểm soát)
- ✅ Cân bằng giữa tiện lợi và bảo mật
- ✅ Có thể xác minh email/CMND trước khi phê duyệt
- ✅ Phù hợp với thực tế thư viện

**Nhược điểm:**
- ⚠️ Có độ trễ (chờ phê duyệt)
- ⚠️ Cần thêm logic phê duyệt

---

## 💡 ĐỀ XUẤT GIẢI PHÁP

### **Phương án khuyến nghị: Hybrid (Tự đăng ký + Phê duyệt)**

#### **Logic hoạt động:**

1. **Người dùng đăng ký:**
   - Điền form đăng ký (username, email, họ tên, số điện thoại)
   - Tài khoản được tạo với `is_active=False` (chưa kích hoạt)
   - Gửi email xác nhận (nếu có)

2. **Admin/Thủ thư phê duyệt:**
   - Xem danh sách tài khoản chờ phê duyệt trong Admin
   - Kiểm tra thông tin (có thể yêu cầu CMND, thẻ sinh viên...)
   - Phê duyệt → `is_active=True`
   - Từ chối → Gửi thông báo lý do

3. **Sau khi phê duyệt:**
   - Người dùng nhận email thông báo
   - Có thể đăng nhập và sử dụng

---

## 🎯 CÁC TÙY CHỌN TRIỂN KHAI

### **Option A: Hybrid đơn giản** (Phù hợp khởi đầu)
- Tự đăng ký, tài khoản `is_active=False`
- Admin phê duyệt trong Django Admin
- Email thông báo (tùy chọn)

### **Option B: Hybrid + Email verification** (Nâng cao)
- Tự đăng ký
- Xác minh email trước
- Admin phê duyệt sau
- Double verification

### **Option C: Hybrid + Student ID verification** (Thư viện trường học)
- Tự đăng ký với mã sinh viên
- Tự động xác minh mã sinh viên (nếu có hệ thống)
- Admin chỉ phê duyệt trường hợp đặc biệt

---

## 🚀 LỰA CHỌN CHO DỰ ÁN

**Tôi khuyến nghị: Option A (Hybrid đơn giản)**

Lý do:
- ✅ Cân bằng tốt giữa tiện lợi và kiểm soát
- ✅ Dễ triển khai, không phức tạp
- ✅ Phù hợp với mọi loại thư viện
- ✅ Có thể nâng cấp sau

**Cần bổ sung:**
1. Thêm trạng thái tài khoản vào Profile (pending/approved/rejected)
2. Trang admin để xem danh sách chờ phê duyệt
3. Actions để phê duyệt/từ chối tài khoản
4. Thông báo cho người dùng sau khi đăng ký

---

## ❓ Câu hỏi để quyết định:

1. **Loại thư viện?**
   - Thư viện trường học → Cần xác minh sinh viên
   - Thư viện công cộng → Tự đăng ký là đủ
   - Thư viện nội bộ → Cần kiểm soát chặt

2. **Quy mô?**
   - < 1000 người dùng → Admin phê duyệt được
   - > 1000 người dùng → Nên tự đăng ký

3. **Yêu cầu bảo mật?**
   - Cao → Hybrid + Email verification
   - Trung bình → Hybrid đơn giản
   - Thấp → Tự đăng ký như hiện tại

