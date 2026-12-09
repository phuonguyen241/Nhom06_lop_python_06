# QUY CHUẨN GIAO DIỆN – NHÓM 06

Đề tài 19: Hệ thống quản lý tour và lịch trình du lịch.

Các bạn xem nhiệm vụ và deadline trong `PHAN_CONG.md`. File này chỉ hướng dẫn cách làm giao diện để sau này dễ ghép code.

## 1. Màu sắc và kích thước

| Thành phần | Quy ước |
|---|---|
| Menu, tiêu đề, nút thêm | `#12465B` |
| Nút sửa, menu đang chọn | `#29667B` |
| Nền giao diện | `#F1F5F9` |
| Nền form và bảng | `#FFFFFF` |
| Chữ nội dung | `#334155` |
| Nút xóa | `#DC2626` |
| Nút nhập lại, quay lại | `#E2E8F0` |
| Font | Arial |
| Cỡ chữ tiêu đề | 20–24, bold |
| Cỡ chữ tiêu đề phụ | 13–16, bold |
| Cỡ chữ nội dung và nút | 11–12 |

- Cửa sổ chính dự kiến 1200 × 700 px; vùng nội dung Admin khoảng 970 × 700 px.
- Giao diện tiếng Việt có dấu, tên biến và hàm không dấu.
- Các nút cùng nhóm nên có kích thước tương đương, khoảng cách hợp lý.
- Ưu tiên `pack()` hoặc `grid()` để dễ co giãn; không dùng cả hai trên cùng một Frame cha.

## 2. Mỗi người thiết kế phần nào?

```text
ADMIN
+-----------+--------------------------+
| Menu trái | Nội dung chức năng       |
| Bạn làm   | Từng thành viên làm      |
+-----------+--------------------------+

USER
+--------------------------------------+
| Menu ngang - Bạn làm                 |
+--------------------------------------+
| Nội dung - Từng thành viên làm       |
+--------------------------------------+
```

- Nguyễn Hữu Phương Uyên làm khung Admin/User, menu và chuyển trang.
- Các bạn còn lại chỉ thiết kế phần nội dung chức năng của mình, không cần tạo menu chung. Đăng nhập và đăng ký có bố cục riêng.
- File giao diện lưu trong `views/`; riêng Custom Widget TourCard của Nhi lưu trong `widgets/tour_card.py`.
- Giữ nguyên các thư mục nghiệp vụ cũ. Chỉ sửa file thuộc phần mình phụ trách.

## 3. Cách viết code để dễ ghép

Mở `views/giao_dien_mau.py` để tham khảo. Mỗi giao diện viết thành một lớp kế thừa `tk.Frame`, ví dụ:

```python
import tkinter as tk

class GiaoDienKhachHang(tk.Frame):
    def __init__(self, parent, quan_ly_tour):
        super().__init__(parent, bg="#F1F5F9")
        self.quan_ly_tour = quan_ly_tour

        tk.Label(self, text="QUẢN LÝ KHÁCH HÀNG").pack()
        # Viết form, nút và bảng ở đây
```

Hiểu đơn giản: `parent` là khung chứa giao diện; `quan_ly_tour` là đối tượng quản lý dữ liệu do chương trình chính truyền vào. Tạo Label, Entry, Button như bình thường, nhưng đặt chúng trong `self` hoặc Frame con thay vì `root`.

Chỉ cần đặt đúng tên lớp và tham số theo bảng bên dưới (các tên này là quy ước cho code sắp viết, không phải lớp đã có sẵn). Tham số trong bảng đặt sau `self`.

### Nguyễn Thị Phương Uyên

| File trong views/ | Tên lớp | Tham số |
|---|---|---|
| tour_view.py | GiaoDienTour | parent, quan_ly_tour |
| itinerary_view.py | GiaoDienLichTrinh | parent, quan_ly_tour |
| destination_view.py | GiaoDienDiemDen | parent, quan_ly_tour |
| search_view.py | GiaoDienTimKiem | parent, quan_ly_tour, chuyen_trang |
| tour_detail_view.py | GiaoDienChiTietTour | parent, quan_ly_tour, chuyen_trang, ma_tour |

### Trương Lý Bảo Ngân

| File trong views/ | Tên lớp | Tham số |
|---|---|---|
| auth_view.py | GiaoDienTaiKhoan | parent, quan_ly_tour, quan_ly_tai_khoan, chuyen_trang |
| customer_view.py | GiaoDienKhachHang | parent, quan_ly_tour |
| service_view.py | GiaoDienDichVu | parent, quan_ly_tour |
| profile_view.py | GiaoDienCaNhan | parent, quan_ly_tour, quan_ly_tai_khoan |

### Đỗ Yến Nhi

| File | Tên lớp | Tham số |
|---|---|---|
| views/booking_view.py | GiaoDienDatTour | parent, quan_ly_tour, quan_ly_tai_khoan, chuyen_trang, ma_tour |
| views/booking_history_view.py | GiaoDienLichSuDat | parent, quan_ly_tour, quan_ly_tai_khoan |
| views/booking_manager_view.py | GiaoDienQuanLyPhieu | parent, quan_ly_tour, quan_ly_tai_khoan |
| widgets/tour_card.py | TourCard | parent, tour, xem_chi_tiet |

### Nguyễn Hữu Phương Uyên

| File trong views/ | Tên lớp | Tham số |
|---|---|---|
| admin_view.py | GiaoDienAdmin | parent, quan_ly_tour, quan_ly_tai_khoan, chuyen_trang |
| user_view.py | GiaoDienUser | parent, quan_ly_tour, quan_ly_tai_khoan, chuyen_trang |
| statistics_view.py | GiaoDienThongKe | parent, quan_ly_tour |
| report_view.py | GiaoDienBaoCao | parent, quan_ly_tour |

### Khi cần chuyển sang trang khác

Gọi hàm `chuyen_trang(ten_trang, ma_tour=None)` do chương trình chính truyền vào. Ví dụ:

```python
chuyen_trang("chi_tiet_tour", tour.ma_tour)
chuyen_trang("dat_tour", tour.ma_tour)
```

- Các trang khác dùng tên file bỏ `_view.py`, ví dụ `customer`, `service`, `search`.
- Đăng nhập thành công: gọi `chuyen_trang("admin")` hoặc `chuyen_trang("user")` theo quyền thực tế. Đăng xuất: xóa phiên đăng nhập rồi gọi `chuyen_trang("auth")`.
- TourCard gọi `xem_chi_tiet(tour.ma_tour)`.
- Không import `main.py` hay import chéo các màn hình để chuyển trang. Không tạo `Tk()` hoặc gọi `mainloop()` trong lớp; cửa sổ phụ nếu cần dùng `Toplevel`.

## 4. Dữ liệu và kết nối chức năng

- Khi thiết kế, mỗi người được dùng dữ liệu giả định hoặc file JSON kiểm thử riêng. Không ghi đè JSON chung.
- Ngân tổng hợp dữ liệu mẫu chính thức theo deadline trong `PHAN_CONG.md`; Uyên và Nhi cung cấp dữ liệu phần mình.
- Khi ghép code, dùng chung `quan_ly_tour` và `quan_ly_tai_khoan` do main truyền vào, không tự tạo manager mới.
- Tận dụng các hàm nghiệp vụ giai đoạn 2. Không tự ghi JSON từ giao diện; kiểm tra kết quả lưu trước khi báo thành công và cập nhật bảng.
- Ngày lưu `YYYY-MM-DD`, hiển thị `DD/MM/YYYY`. DateEntry sử dụng thư viện `tkcalendar`.
- Dùng Messagebox báo lỗi và xác nhận xóa/hủy. Kiểm tra quyền trước khi thực hiện chức năng; User chỉ được thao tác phiếu của mình. Không lưu mật khẩu dạng thô.
- Sau khi API lưu thành công, cập nhật lại danh sách điểm đến trong manager.
- Các hàm sửa/xóa khách hàng, dịch vụ, lưu lịch trình và đồng bộ điểm đến cần đợi Nguyễn Hữu Phương Uyên cập nhật `tour_manager.py`. Trong lúc chờ, cứ thiết kế và kết nối các hàm đã có.

## 5. Chạy thử và bàn giao

Chạy file mẫu từ thư mục gốc project:

```bash
python views/giao_dien_mau.py
```

Mỗi bạn có thể chạy thử file của mình trước khi có main.py: đặt phần tạo `Tk()`, dữ liệu kiểm thử, khởi tạo giao diện và `mainloop()` trong `if __name__ == "__main__":` như file mẫu. Khi import vào main, phần chạy thử này sẽ không tự chạy.

Khi bàn giao, kiểm tra đúng tên file, tên lớp, tham số; tự chạy thử các nút và nghiệp vụ đã kết nối. Nếu cần đổi quy ước, báo nhóm trưởng trước để tránh lỗi khi ghép.

Đây là quy ước nội bộ của nhóm, không phải yêu cầu bổ sung của giảng viên.
