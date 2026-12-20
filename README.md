# TRAVEL TOUR – Hệ thống quản lý tour và lịch trình du lịch

**Đồ án Python – Nhóm 06 | Lớp 15DHTMDT06**

## 1. Giới thiệu

TRAVEL TOUR là ứng dụng quản lý tour và lịch trình du lịch, được xây dựng bằng Python theo hướng lập trình hướng đối tượng (OOP), sử dụng Tkinter để thiết kế giao diện và JSON để lưu trữ dữ liệu. Chương trình phân quyền Admin và User, hỗ trợ quản lý tour nội địa, tour quốc tế và nghiệp vụ đặt tour.

## 2. Chức năng chính

### Admin

- Quản lý tour, lịch trình, khách hàng và dịch vụ.
- Quản lý phiếu đặt tour: xem, xác nhận và hủy phiếu theo ràng buộc nghiệp vụ.
- Tra cứu thông tin điểm đến qua API.
- Xem tổng quan, thống kê doanh thu và tỷ lệ lấp đầy.
- Xuất báo cáo thống kê CSV và lịch trình TXT.
- Xem thông tin tài khoản và đổi mật khẩu.

### User

- Đăng ký, đăng nhập và đăng xuất.
- Xem, tìm kiếm tour nội địa và quốc tế; xem chi tiết tour và lịch trình.
- Khám phá, tra cứu điểm đến.
- Đặt tour, nhập số lượng vé, chọn dịch vụ và xem tổng tiền dự kiến.
- Xem lịch sử và hủy phiếu đặt của mình theo quy định.
- Xem thông tin cá nhân và đổi mật khẩu.

Phiếu mới có trạng thái Chờ xác nhận. Chỉ phiếu Đã xác nhận mới chiếm chỗ và được tính vào doanh thu; hủy phiếu đã xác nhận sẽ hoàn trả số chỗ.

## 3. Cài đặt và chạy chương trình

**Yêu cầu:** Python 3 có hỗ trợ Tkinter và kết nối Internet khi sử dụng chức năng tra cứu API.

1. Tải hoặc clone repository của nhóm. Nếu tải ZIP, giải nén toàn bộ thư mục.
2. Mở Command Prompt hoặc Terminal tại thư mục gốc chứa `main.py` và `requirements.txt`.
3. Cài đặt thư viện cần thiết:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Khởi chạy ứng dụng:

   ```bash
   python main.py
   ```

Nếu sử dụng Spyder, đặt Working Directory tại thư mục gốc của đồ án, mở `main.py` và nhấn F5. Cần cài thư viện vào đúng môi trường Python đang sử dụng.

## 4. Tài khoản demo

| Vai trò | Tên đăng nhập | Mật khẩu | Mã khách hàng |
| --- | --- | --- | --- |
| Admin | `admin` | `admin123` | Không có |
| User 1 | `user_test` | `Test123456` | KH001 |
| User 2 | `user_test_02` | `Test123456` | KH002 |

Các tài khoản trên chỉ phục vụ kiểm thử và trình diễn đồ án, không sử dụng cho hệ thống thực tế. Bộ dữ liệu mẫu được cung cấp sẵn trong `data/data.json` và `data/users.json`.

Với bộ sáu phiếu đặt mẫu ban đầu, Admin được phép xem cả sáu phiếu; mỗi User chỉ được xem ba phiếu liên kết với mã khách hàng của mình.

## 5. Dữ liệu chương trình

- `data/data.json`: lưu tour, khách hàng, dịch vụ, phiếu đặt và điểm đến.
- `data/users.json`: lưu thông tin tài khoản.

- `utils/sample_data.py`: công cụ tạo lại bộ dữ liệu mẫu.

Để khôi phục dữ liệu ban đầu, đóng ứng dụng, sao lưu hai file JSON rồi mở Terminal tại thư mục gốc và chạy:

```bash
python utils/sample_data.py
```

Nhập `YES` khi được yêu cầu xác nhận. **Lưu ý: thao tác này ghi đè cả hai file JSON, làm mất các thay đổi và tài khoản phát sinh trong quá trình sử dụng.** Sau khi hoàn thành, chạy lại `python main.py`. Không cần khởi tạo lại nếu bộ dữ liệu mẫu vẫn còn nguyên.

## 6. Hướng dẫn sử dụng bản đóng gói

Ứng dụng được đóng gói bằng PyInstaller theo chế độ onedir,
hỗ trợ chạy trực tiếp trên hệ điều hành Windows mà không cần
cài đặt Python hoặc các thư viện bổ sung.

### Các bước khởi chạy

1. Giải nén toàn bộ thư mục `dist` được cung cấp.
2. Truy cập thư mục `dist/main`.
3. Nhấp đúp vào tệp `main.exe` để khởi chạy ứng dụng.
4. Đăng nhập bằng tài khoản demo tại mục 4 để sử dụng
   các chức năng tương ứng.

### Lưu ý

- Giữ nguyên cấu trúc thư mục và các thư viện, dữ liệu,
  hình ảnh đi kèm bản đóng gói.
- Không di chuyển riêng tệp `main.exe` ra khỏi thư mục chứa ứng dụng.
- Chức năng tra cứu điểm đến qua API yêu cầu kết nối Internet.
- Nên sao lưu dữ liệu JSON trước khi khôi phục hoặc thay thế dữ liệu.
