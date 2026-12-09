# BẢNG PHÂN CÔNG NHIỆM VỤ GIAI ĐOẠN 1 

* **Học phần:** Lập trình Python
* **Đề tài 19:** Hệ thống quản lý tour và lịch trình du lịch
* **Giai đoạn thực hiện:** Giai đoạn 1 – Thiết kế lớp hướng đối tượng, xây dựng chức năng nghiệp vụ và lưu trữ file JSON 

---

### 1. Bảng tổng hợp phân công nhiệm vụ và tỷ lệ đóng góp

| STT | Họ và tên | File phụ trách | Nhiệm vụ chính | Tỷ lệ đóng góp |
|:---:|:---|:---|:---|:---:|
| 1 | **Nguyễn Thị Phương Uyên** | `models/tour.py` | Xây dựng lớp `Tour`, `TourNoiDia`, `TourQuocTe` (Kế thừa và đa hình tính giá vé) | 25% |
| 2 | **Trương Lý Bảo Ngân** | `models/customer.py` | Xây dựng lớp `KhachHang` (Regex kiểm tra SĐT, Email), lớp `DichVu` | 25% |
| 3 | **Đỗ Yến Nhi** | `models/booking.py` | Xây dựng lớp `LichTrinhNgay`, lớp `PhieuDatTour` (Xử lý đặt chỗ và tính tiền) | 25% |
| 4 | **Nguyễn Hữu Phương Uyên** | `controllers/tour_manager.py`<br>`utils/file_helper.py` | Xây dựng lớp `QuanLyTour` (CRUD, tìm kiếm, thống kê) và module xử lý file JSON, CSV, Text | 25% |

---

### 2. Chi tiết phân công nhiệm vụ từng thành viên

#### 1. Nguyễn Thị Phương Uyên
* **File phụ trách:** `models/tour.py`
* **Chi tiết nhiệm vụ:**
  * Xây dựng lớp cha `Tour`: khai báo các thuộc tính mã tour, tên tour, điểm đến, số ngày, ngày khởi hành, giá vé cơ bản, số chỗ tối đa, số chỗ đã đặt.
  * Viết các phương thức nghiệp vụ của lớp cha: `kiem_tra_con_cho(so_ve)`, `dat_cho(so_ve)`, `huy_cho(so_ve)`, `tinh_gia_ve()`, `to_dict()` để phục vụ xuất dữ liệu sang JSON.
  * Xây dựng lớp con `TourNoiDia` (kế thừa `Tour`): bổ sung thuộc tính phụ thu mùa cao điểm (`phu_thu`), thực hiện ghi đè (override) phương thức `tinh_gia_ve() = gia_co_ban + phu_thu`.
  * Xây dựng lớp con `TourQuocTe` (kế thừa `Tour`): bổ sung thuộc tính chi phí visa (`phi_visa`), thực hiện ghi đè (override) phương thức `tinh_gia_ve() = gia_co_ban + phi_visa`.

#### 2. Trương Lý Bảo Ngân
* **File phụ trách:** `models/customer.py`
* **Chi tiết nhiệm vụ:**
  * Xây dựng lớp `KhachHang`: khai báo các thuộc tính mã khách hàng, họ tên, số điện thoại, email.
  * Thực hiện đóng gói dữ liệu và tích hợp Regular Expression (`re`) để kiểm tra dữ liệu: số điện thoại hợp lệ gồm 10 chữ số (đầu số di động Việt Nam), email đúng định dạng; chủ động ném ngoại lệ `ValueError` nếu người dùng nhập sai.
  * Xây dựng lớp `DichVu`: khai báo các thuộc tính mã dịch vụ, tên dịch vụ, đơn giá.
  * Viết phương thức `to_dict()` cho cả 2 lớp để chuyển đổi đối tượng sang từ điển phục vụ lưu trữ file JSON.

#### 3. Đỗ Yến Nhi
* **File phụ trách:** `models/booking.py`
* **Chi tiết nhiệm vụ:**
  * Xây dựng lớp `LichTrinhNgay`: khai báo thứ tự ngày (Ngày 1, Ngày 2...), tiêu đề hoạt động, nội dung chi tiết theo từng buổi; phương thức `to_dict()` để hiển thị và lưu trữ.
  * Xây dựng lớp `PhieuDatTour`: khai báo mã đặt chỗ, khách hàng, tour được chọn, số lượng vé đăng ký, danh sách dịch vụ đi kèm.
  * Viết phương thức `xac_nhan_dat()`: gọi hàm kiểm tra số chỗ và cập nhật trừ ghế của Tour.
  * Viết phương thức `tinh_tong_tien()`: tính tổng tiền theo công thức `(tour.tinh_gia_ve() * so_ve) + tong_tien_dich_vu` dựa trên tính đa hình giá vé.
  * Viết phương thức `to_dict()` để xuất thông tin đơn đặt vé.

#### 4. Nguyễn Hữu Phương Uyên
* **File phụ trách:** `controllers/tour_manager.py` và `utils/file_helper.py`
* **Chi tiết nhiệm vụ:**
  * Xây dựng module xử lý file `utils/file_helper.py`: dùng cú pháp `with open(...)` an toàn để viết các hàm `luu_json()`, `doc_json()`, `xuat_bao_cao_csv()` và `xuat_lich_trinh_text()`.
  * Xây dựng lớp quản lý trung tâm `QuanLyTour` trong `controllers/tour_manager.py`: khởi tạo và quản lý danh sách tour, danh sách phiếu đặt vé.
  * Viết các chức năng nghiệp vụ CRUD và tìm kiếm: `them_tour()`, `xoa_tour()`, `cap_nhat_tour()`, `tim_kiem()` đa tiêu chí theo điểm đến và mức giá.
  * Viết các chức năng tổng hợp và thống kê: `thong_ke_doanh_thu()`, `thong_ke_ty_le_lap_day()`.






# BẢNG PHÂN CÔNG NHIỆM VỤ GIAI ĐOẠN 2

* **Học phần:** Lập trình Python
* **Đề tài 19:** Hệ thống quản lý tour và lịch trình du lịch
* **Giai đoạn thực hiện:** Giai đoạn 2 – Hoàn thiện chức năng nghiệp vụ, lưu trữ dữ liệu JSON, xử lý ngoại lệ, liên kết các module nghiệp vụ, kiểm thử bước đầu và viết báo cáo tiến độ tuần 10.

---

### 1. Bảng tổng hợp phân công nhiệm vụ và tỷ lệ đóng góp

| STT | Họ và tên | File phụ trách | Nhiệm vụ chính | Tỷ lệ đóng góp dự kiến |
|:---:|:---|:---|:---|:---:|
| 1 | **Nguyễn Thị Phương Uyên** | `models/tour.py`<br>`utils/api_helper.py` | Hoàn thiện lớp Tour, quản lý lịch trình nhiều ngày, Crawl/API và sơ đồ lớp | 25% |
| 2 | **Trương Lý Bảo Ngân** | `models/customer.py`<br>`models/user.py` | Hoàn thiện các lớp khách hàng, dịch vụ, tài khoản, phân quyền và phân tích yêu cầu hệ thống | 25% |
| 3 | **Đỗ Yến Nhi** | `models/booking.py` | Hoàn thiện lịch trình ngày, nghiệp vụ đặt tour, hủy tour, tính tổng chi phí, phác thảo giao diện và tổng hợp kiểm thử bước đầu | 25% |
| 4 | **Nguyễn Hữu Phương Uyên** | `controllers/tour_manager.py`<br>`utils/file_helper.py`<br>`config.py` | Hoàn thiện lớp quản lý nghiệp vụ, quản lý tour, khách hàng, dịch vụ và phiếu đặt, thống kê, lưu trữ JSON, xử lý file và liên kết các module nghiệp vụ | 25% |
| | **Tổng cộng** | | | **100%** |

---

### 2. Chi tiết phân công nhiệm vụ từng thành viên

#### 1. Nguyễn Thị Phương Uyên

* **File phụ trách:**
  * `models/tour.py` (bổ sung).
  * `utils/api_helper.py` (tạo mới).

* **Chi tiết nhiệm vụ lập trình:**

**a. Bổ sung chức năng quản lý lịch trình nhiều ngày**

* Bổ sung thuộc tính `ds_lich_trinh` có kiểu List trong lớp `Tour` để lưu danh sách các đối tượng `LichTrinhNgay` đã được xây dựng trong `booking.py`, không tạo lại lớp này.
* Viết phương thức `them_lich_trinh(lich_trinh)`: nhận đối tượng lịch trình của một ngày, kiểm tra số thứ tự ngày không bị trùng và không vượt quá số ngày của tour trước khi thêm vào danh sách.
* Viết phương thức `sua_lich_trinh(ngay_thu, ...)`: tìm lịch trình theo số thứ tự ngày và cập nhật tiêu đề, nội dung hoạt động của ngày đó.
* Viết phương thức `xoa_lich_trinh(ngay_thu)`: tìm và xóa lịch trình của ngày được chọn; thông báo nếu không tìm thấy.
* Viết phương thức `lay_lich_trinh()`: trả về danh sách lịch trình theo thứ tự ngày tăng dần.
* Cập nhật phương thức `to_dict()` để lưu đầy đủ thông tin tour và danh sách lịch trình phục vụ lưu trữ JSON.
* Đảm bảo phương thức `to_dict()` của `TourNoiDia` và `TourQuocTe` vẫn lưu đầy đủ thông tin riêng của từng loại tour, bao gồm phụ thu và phí visa.

Ví dụ: Tour Đà Lạt 3 ngày chỉ được thêm lịch trình ngày 1, ngày 2 và ngày 3; không được thêm trùng ngày hoặc thêm ngày 4.

**b. Hoàn thiện kiểm tra dữ liệu lớp Tour**

* Kiểm tra mã tour, tên tour và điểm đến không được bỏ trống.
* Kiểm tra giá vé cơ bản phải lớn hơn 0; số ngày và số chỗ tối đa phải là số nguyên dương.
* Kiểm tra số chỗ đã đặt không được âm hoặc vượt quá số chỗ tối đa.
* Kiểm tra ngày khởi hành đúng định dạng ngày tháng do nhóm thống nhất và là ngày hợp lệ.
* Kiểm tra phụ thu của `TourNoiDia` và phí visa của `TourQuocTe` không được âm.
* Kiểm tra lại các phương thức `kiem_tra_con_cho()`, `dat_cho()` và `huy_cho()` để không xảy ra trường hợp đặt vượt số chỗ, đặt số lượng vé không hợp lệ hoặc hủy nhiều hơn số chỗ đã đặt.
* Sử dụng câu lệnh điều kiện và ngoại lệ `ValueError` để xử lý dữ liệu không hợp lệ.

**c. Tìm hiểu và xây dựng chức năng Crawl/API**

* Tạo file `utils/api_helper.py` để lấy dữ liệu điểm đến du lịch từ một website hoặc API công khai phù hợp.
* Lựa chọn một phương pháp thực hiện: Crawl dữ liệu hoặc sử dụng API, không cần thực hiện cả hai.
* Viết hàm `lay_du_lieu_diem_den(tu_khoa)` để lấy thông tin địa điểm du lịch dựa trên từ khóa được nhập.
* Sử dụng List, Dictionary và vòng lặp để trích xuất các thông tin cần thiết như tên địa điểm, địa chỉ và tọa độ nếu nguồn dữ liệu có cung cấp.
* Kiểm tra và loại bỏ dữ liệu trùng lặp hoặc không hợp lệ.
* Sử dụng `try...except` để xử lý lỗi kết nối, thời gian chờ hoặc trường hợp không lấy được dữ liệu.
* Trả về danh sách điểm đến đã xử lý; phối hợp với thành viên phụ trách `tour_manager.py` để lưu vào danh sách `destinations` trong file `data.json`.
* Ghi lại nguồn dữ liệu và thư viện sử dụng để phục vụ viết báo cáo.

Ví dụ: Nhập từ khóa "Đà Lạt", chương trình lấy thông tin các địa điểm phù hợp từ nguồn bên ngoài để hỗ trợ xây dựng lịch trình du lịch.

* **Nhiệm vụ kiểm thử:**
  * Kiểm thử thêm, sửa và xóa lịch trình.
  * Kiểm thử thêm lịch trình trùng ngày hoặc vượt số ngày của tour.
  * Kiểm thử giá vé âm, số chỗ không hợp lệ và đặt vượt số chỗ.
  * Kiểm thử tính giá vé tour nội địa và tour quốc tế.
  * Kiểm thử chức năng Crawl/API theo tiến độ thực tế.
  * Gửi kết quả kiểm thử cho Đỗ Yến Nhi tổng hợp.

* **Nội dung báo cáo phụ trách:**

**Đợt 1 – Viết song song với lập trình**

* **Mục 2.3.5. Xây dựng lịch trình du lịch:**
  * Mô tả chức năng quản lý lịch trình nhiều ngày.
  * Trình bày dữ liệu đầu vào, quá trình xử lý và kết quả đầu ra.
  * Vẽ Flowchart cho các thao tác thêm, sửa và xóa lịch trình.
  * Đưa ra ví dụ minh họa lịch trình của một tour du lịch.

* **Sơ đồ lớp (Class Diagram):**
  * Thể hiện các lớp, thuộc tính, phương thức và mối quan hệ theo mã nguồn nghiệp vụ.

* **Mục 2.5. Phương pháp Crawl dữ liệu hoặc sử dụng API:**
  * Giới thiệu website hoặc API được lựa chọn.
  * Trình bày thư viện và phương pháp thu thập dữ liệu.
  * Mô tả cách xử lý và lưu trữ dữ liệu vào JSON.
  * Ghi rõ nguồn dữ liệu được sử dụng.
  * Trình bày theo tiến độ thực tế.

---

#### 2. Trương Lý Bảo Ngân

* **File phụ trách:**
  * `models/customer.py` (bổ sung).
  * `models/user.py` (tạo mới).

* **Chi tiết nhiệm vụ lập trình:**

**a. Hoàn thiện lớp KhachHang và DichVu**

* Bổ sung kiểm tra mã khách hàng và họ tên không được bỏ trống.
* Kiểm tra lại Regular Expression (`re`) dùng để kiểm tra số điện thoại và email đã xây dựng trong giai đoạn 1.
* Đảm bảo thông tin khách hàng được kiểm tra khi khởi tạo hoặc cập nhật.
* Bổ sung kiểm tra mã dịch vụ, tên dịch vụ không được bỏ trống và đơn giá phải là số không âm.
* Sử dụng ngoại lệ `ValueError` khi thông tin khách hàng hoặc dịch vụ không hợp lệ.
* Kiểm tra lại phương thức `to_dict()` của hai lớp để đảm bảo lưu đầy đủ thông tin vào JSON.
* Thống nhất với thành viên phụ trách `booking.py` về cách tính phí dịch vụ. Các dịch vụ bổ sung được tính theo người.

**b. Xây dựng lớp TaiKhoan**

* Tạo file `models/user.py` và xây dựng lớp `TaiKhoan` gồm các thuộc tính:
  * `ma_tai_khoan`: mã định danh tài khoản.
  * `ten_dang_nhap`: tên dùng để đăng nhập.
  * `mat_khau_hash`: mật khẩu đã được băm.
  * `ho_ten`: họ tên người dùng.
  * `vai_tro`: Admin hoặc User.
  * `ma_khach_hang`: mã khách hàng liên kết với tài khoản User.
* Sử dụng constructor và tính đóng gói để quản lý thông tin tài khoản.
* Kiểm tra tên đăng nhập và mật khẩu không được bỏ trống.
* Viết phương thức `kiem_tra_mat_khau(mat_khau)` để kiểm tra mật khẩu người dùng nhập.
* Viết phương thức `doi_mat_khau(mat_khau_moi)` để cập nhật mật khẩu mới.
* Viết phương thức `to_dict()` để chuyển thông tin tài khoản thành Dictionary phục vụ lưu JSON.
* Tìm hiểu thư viện hỗ trợ băm mật khẩu có sẵn, không tự xây dựng thuật toán bảo mật.
* Sử dụng các hằng số vai trò được khai báo trong `config.py`.

**c. Xây dựng lớp QuanLyTaiKhoan**

* Xây dựng lớp `QuanLyTaiKhoan` ngay trong file `models/user.py`, không tạo thêm file quản lý tài khoản.
* Khai báo thuộc tính `ds_tai_khoan` có kiểu List để quản lý danh sách tài khoản và `tai_khoan_hien_tai` để lưu tài khoản đang đăng nhập.
* Viết phương thức `dang_ky()`: nhận thông tin đăng ký, kiểm tra tên đăng nhập không bị trùng, tạo tài khoản mới với vai trò User và lưu dữ liệu.
* Viết phương thức `dang_nhap(ten_dang_nhap, mat_khau)`: sử dụng vòng lặp để tìm tài khoản theo tên đăng nhập, kiểm tra mật khẩu và ghi nhận tài khoản đang đăng nhập nếu thông tin chính xác.
* Viết phương thức `dang_xuat()`: đưa tài khoản đang đăng nhập về `None`.
* Viết phương thức `doi_mat_khau()`: kiểm tra người dùng đã đăng nhập và mật khẩu hiện tại trước khi cập nhật mật khẩu mới.
* Viết phương thức `kiem_tra_quyen()` sử dụng câu lệnh điều kiện để kiểm tra vai trò của tài khoản.
* Sử dụng các hàm `luu_json()` và `doc_json()` trong `file_helper.py` để lưu và đọc danh sách tài khoản từ file `users.json`.
* Sử dụng đường dẫn file tài khoản được khai báo trong `config.py`.

**d. Xây dựng chức năng phân quyền**

Phân chia chức năng theo hai vai trò:

| Chức năng | Admin | User |
|:---|:---:|:---:|
| Xem và tìm kiếm tour | Có | Có |
| Xem lịch trình | Có | Có |
| Thêm, sửa, xóa tour | Có | Không |
| Quản lý lịch trình | Có | Không |
| Đặt tour | Có | Có |
| Xem và hủy phiếu đặt cá nhân | Có | Có |
| Quản lý tất cả phiếu đặt tour | Có | Không |
| Thống kê doanh thu và tỷ lệ lấp đầy | Có | Không |
| Xuất báo cáo | Có | Không |
| Đổi mật khẩu cá nhân | Có | Có |
| Quản lý khách hàng | Có | Không |
| Quản lý dịch vụ bổ sung | Có | Không |
| Tra cứu điểm đến qua API | Có | Có |

* Tài khoản đăng ký mới mặc định có vai trò User, không cho phép người dùng tự cấp quyền Admin.
* Chuẩn bị tài khoản Admin mẫu để kiểm thử.
* Liên kết tài khoản User với mã khách hàng để xác định phiếu đặt tour thuộc về người dùng nào.
* Phối hợp với thành viên phụ trách `tour_manager.py` để thống nhất cách tạo hoặc liên kết thông tin khách hàng khi đăng ký tài khoản.
* Xây dựng và kiểm thử cơ chế kiểm tra quyền và quyền sở hữu phiếu đặt.

* **Nhiệm vụ kiểm thử:**
  * Kiểm thử số điện thoại và email hợp lệ, không hợp lệ.
  * Kiểm thử khách hàng bỏ trống họ tên và dịch vụ có đơn giá âm.
  * Kiểm thử đăng ký thành công, đăng ký trùng tên đăng nhập và đăng nhập sai mật khẩu.
  * Kiểm thử đổi mật khẩu và phân quyền Admin, User theo tiến độ thực tế.
  * Gửi kết quả kiểm thử cho Đỗ Yến Nhi tổng hợp.

* **Nội dung báo cáo phụ trách:**

**Đợt 1 – Viết song song với lập trình**

* **Mục 1.2. Thông tin về đồ án:**
  * Giới thiệu tên đề tài, mục tiêu, phạm vi và đối tượng sử dụng.
  * Liệt kê và mô tả ngắn gọn các chức năng của hệ thống.
  * Xác định chức năng của Admin và User.
  * Xây dựng Use Case Diagram minh họa các chức năng của hệ thống.

* **Mục 2.6. Chức năng quản trị ứng dụng:**
  * Mô tả chức năng đăng ký tài khoản, đăng nhập, đăng xuất và đổi mật khẩu.
  * Trình bày bảng phân quyền Admin và User.
  * Vẽ Flowchart cho các chức năng quản trị đã xây dựng.
  * Mô tả cách kiểm tra thông tin tài khoản và lưu trữ trong file `users.json`.
  * Trình bày theo tiến độ thực tế.

---

#### 3. Đỗ Yến Nhi

* **File phụ trách:** `models/booking.py` (bổ sung).

* **Chi tiết nhiệm vụ lập trình:**

**a. Hoàn thiện lớp LichTrinhNgay**

* Kiểm tra số thứ tự ngày phải là số nguyên dương.
* Kiểm tra tiêu đề hoạt động không được bỏ trống.
* Kiểm tra nội dung hoạt động của từng buổi phải đúng kiểu dữ liệu và không được bỏ trống toàn bộ hoạt động trong ngày.
* Đảm bảo lưu đầy đủ thông tin hoạt động theo từng buổi sáng, chiều và tối dựa trên các thuộc tính đã xây dựng.
* Kiểm tra lại phương thức `to_dict()` để chuyển đầy đủ thông tin lịch trình thành Dictionary.
* Phối hợp với thành viên phụ trách `tour.py` để liên kết các đối tượng `LichTrinhNgay` với tour.

Lớp `LichTrinhNgay` quản lý thông tin của một ngày; lớp `Tour` quản lý danh sách lịch trình nhiều ngày.

**b. Hoàn thiện lớp PhieuDatTour**

* Bổ sung các thuộc tính còn thiếu:
  * `ngay_dat`: ngày khách hàng đặt tour.
  * `tong_tien`: tổng tiền được ghi nhận khi xác nhận đặt tour.
  * `trang_thai`: Chờ xác nhận, Đã xác nhận hoặc Đã hủy.
* Sử dụng các hằng số trạng thái được khai báo trong `config.py`.
* Kiểm tra mã phiếu đặt không được bỏ trống và số lượng vé phải là số nguyên dương.
* Hoàn thiện phương thức `xac_nhan_dat()`: kiểm tra phiếu đang chờ xác nhận và tour còn đủ số chỗ.
* Tính tổng chi phí và gọi phương thức `dat_cho()` của Tour để cập nhật số chỗ đã đặt.
* Ghi nhận tổng tiền và chuyển trạng thái phiếu thành Đã xác nhận nếu đặt tour thành công.
* Nếu đặt tour thất bại thì giữ nguyên số chỗ và trạng thái phiếu.
* Không cho phép xác nhận một phiếu nhiều lần hoặc xác nhận phiếu đã hủy.

Ví dụ: Tour có 20 chỗ, đã đặt 15 chỗ. Khách đăng ký 3 vé thì tour còn 2 chỗ. Nếu đăng ký 6 vé thì thông báo không đủ chỗ.

**c. Bổ sung chức năng hủy đặt tour**

* Viết phương thức `huy_dat()` sử dụng câu lệnh điều kiện để kiểm tra trạng thái phiếu.
* Nếu phiếu đang chờ xác nhận thì chỉ chuyển trạng thái thành Đã hủy, không thay đổi số chỗ.
* Nếu phiếu đã xác nhận thì gọi phương thức `huy_cho()` của Tour để hoàn trả số chỗ và chuyển trạng thái thành Đã hủy.
* Nếu phiếu đã hủy thì thông báo không thể tiếp tục hủy để tránh hoàn trả số chỗ nhiều lần.

Ví dụ: Tour đang còn 2 chỗ, khách hủy phiếu đã đặt 3 vé thì tour phải còn lại 5 chỗ.

**d. Hoàn thiện chức năng tính tổng chi phí**

* Kiểm tra lại phương thức `tinh_tong_tien()` theo công thức:

  `tong_tien = (tour.tinh_gia_ve() * so_ve) + tong_tien_dich_vu`

* Sử dụng vòng lặp để tính tổng đơn giá các dịch vụ mà khách hàng lựa chọn.
* Tổng tiền dịch vụ bằng tổng đơn giá các dịch vụ nhân với số lượng vé.
* Sử dụng phương thức `tinh_gia_ve()` để áp dụng đúng tính đa hình của tour nội địa và tour quốc tế.
* Kiểm tra trường hợp khách hàng không lựa chọn dịch vụ bổ sung.
* Lưu tổng tiền tại thời điểm xác nhận để không bị thay đổi khi giá tour được cập nhật sau đó.
* Cập nhật phương thức `to_dict()` để lưu mã phiếu, mã tour, mã khách hàng, danh sách mã dịch vụ, số lượng vé, ngày đặt, tổng tiền và trạng thái.
* Phối hợp với thành viên phụ trách `tour_manager.py` để thống nhất cách khôi phục phiếu đặt từ JSON.

Ví dụ: Giá tour 2.000.000 đồng/người, dịch vụ bổ sung 300.000 đồng/người và khách đặt 3 vé thì tổng tiền là 6.900.000 đồng.

**e. Phác thảo giao diện**

* Phác thảo bố cục các màn hình đăng nhập, quản lý tour, lịch trình, đặt tour, quản lý phiếu đặt và thống kê.
* Thể hiện vị trí các ô nhập thông tin, nút chức năng và khu vực hiển thị dữ liệu.
* Phối hợp với các thành viên để thống nhất bố cục giao diện.
* Có thể sử dụng Canva, Figma hoặc vẽ trên giấy, không yêu cầu thiết kế quá chi tiết.

* **Nhiệm vụ kiểm thử:**
  * Kiểm thử đặt tour thành công, đặt vượt số chỗ và số lượng vé không hợp lệ.
  * Kiểm thử xác nhận một phiếu hai lần.
  * Kiểm thử hủy phiếu đã xác nhận, phiếu chưa xác nhận và hủy hai lần.
  * Kiểm thử tính tổng tiền khi có hoặc không có dịch vụ.
  * Thu thập và tổng hợp kết quả kiểm thử bước đầu của các thành viên thành bảng tối thiểu 10 trường hợp tiêu biểu.
  * Bảng kiểm thử gồm chức năng, dữ liệu đầu vào, kết quả mong đợi, kết quả thực tế và trạng thái Pass/Fail.
  * Lưu kết quả và minh chứng kiểm thử.

* **Nội dung báo cáo phụ trách:**

**Đợt 1 – Viết song song với lập trình**

* **Mục 2.3.6. Đăng ký đặt tour:**
  * Mô tả quá trình nhập thông tin khách hàng, lựa chọn tour, số lượng vé và dịch vụ bổ sung.
  * Trình bày cách kiểm tra số chỗ còn trống, lập phiếu và xác nhận đặt tour.
  * Vẽ Flowchart chức năng đặt tour.

* **Mục 2.3.7. Hủy đặt tour:**
  * Mô tả quá trình kiểm tra trạng thái phiếu, hủy phiếu và hoàn trả số chỗ.
  * Vẽ Flowchart chức năng hủy đặt tour.

* **Mục 2.3.8. Tính tổng chi phí đặt tour:**
  * Trình bày công thức tính tiền vé và chi phí dịch vụ.
  * Đưa ra ví dụ minh họa kết quả tính tiền.
  * Vẽ Flowchart chức năng tính tổng chi phí.

---

#### 4. Nguyễn Hữu Phương Uyên

* **File phụ trách:**
  * `controllers/tour_manager.py` (bổ sung).
  * `utils/file_helper.py` (bổ sung).
  * `config.py` (tạo mới).

* **Chi tiết nhiệm vụ lập trình:**

**a. Xây dựng file cấu hình config.py**

* Tạo file `config.py` để khai báo các hằng số sử dụng chung:
  * `DATA_FILE`: đường dẫn đến `data/data.json`.
  * `USERS_FILE`: đường dẫn đến `data/users.json`.
  * `ROLE_ADMIN`: vai trò Admin.
  * `ROLE_USER`: vai trò User.
  * `STATUS_PENDING`: trạng thái Chờ xác nhận.
  * `STATUS_CONFIRMED`: trạng thái Đã xác nhận.
  * `STATUS_CANCELLED`: trạng thái Đã hủy.
* Sử dụng đường dẫn dựa trên thư mục project để chương trình có thể chạy trên các máy tính khác nhau.
* Thống nhất các hằng số với các thành viên để sử dụng chung thông qua câu lệnh `import`.
* Hoàn thành và chia sẻ file cấu hình trước khi các thành viên sử dụng các hằng số trong module của mình.

**b. Hoàn thiện chức năng CRUD và tìm kiếm tour**

* Kiểm tra lại phương thức `them_tour()` để đảm bảo không thêm tour trùng mã.
* Hoàn thiện phương thức `cap_nhat_tour()`: kiểm tra thông tin cập nhật hợp lệ, không cho phép giảm số chỗ tối đa xuống thấp hơn số chỗ đã đặt hoặc giảm số ngày không phù hợp với lịch trình hiện tại.
* Hoàn thiện phương thức `xoa_tour()`: kiểm tra tour có tồn tại hay không; không cho phép xóa tour đang có phiếu đặt liên quan để tránh mất liên kết dữ liệu.
* Bổ sung tiêu chí ngày khởi hành vào phương thức `tim_kiem()` đã xây dựng trong giai đoạn 1.
* Sử dụng vòng lặp và câu lệnh điều kiện để tìm kiếm theo điểm đến, ngày khởi hành và mức giá.
* Sử dụng phương thức `tinh_gia_ve()` để tìm kiếm theo giá vé thực tế thay vì giá vé cơ bản.
* Cho phép tìm kiếm theo từng tiêu chí hoặc kết hợp nhiều tiêu chí.

Ví dụ: Tìm các tour đi Đà Lạt có giá không vượt quá 3.000.000 đồng và khởi hành vào ngày được nhập.

**c. Bổ sung chức năng quản lý khách hàng, dịch vụ và phiếu đặt tour**

* Bổ sung hoặc hoàn thiện thuộc tính `ds_phieu_dat` có kiểu List trong lớp `QuanLyTour` để quản lý các đối tượng `PhieuDatTour`.
* Bổ sung các danh sách `ds_khach_hang`, `ds_dich_vu` và `ds_diem_den` để quản lý dữ liệu sử dụng khi lập phiếu đặt và xây dựng tour.
* Viết các phương thức thêm và tìm khách hàng, dịch vụ theo mã; kiểm tra mã không bị trùng lặp.
* Viết phương thức `them_phieu_dat(phieu)`: kiểm tra mã phiếu không bị trùng, thông tin tour, khách hàng và dịch vụ hợp lệ trước khi thêm phiếu vào danh sách.
* Viết phương thức `lay_ds_phieu_dat()`: trả về danh sách phiếu đặt tour.
* Viết phương thức `tim_phieu_dat(ma_phieu)`: sử dụng vòng lặp để tìm phiếu theo mã.
* Viết phương thức `tim_phieu_theo_khach(ma_khach)`: tìm danh sách phiếu đặt thuộc về một khách hàng.
* Viết phương thức `xac_nhan_phieu_dat(ma_phieu)`: tìm phiếu theo mã và gọi phương thức `xac_nhan_dat()` trong `booking.py`.
* Viết phương thức `huy_phieu_dat(ma_phieu)`: tìm phiếu theo mã và gọi phương thức `huy_dat()` trong `booking.py`.
* Lưu dữ liệu sau khi thêm, xác nhận hoặc hủy phiếu đặt thành công.

Không viết lại nghiệp vụ đặt chỗ, hủy chỗ và tính tiền đã được xây dựng trong `booking.py`.

**d. Hoàn thiện chức năng thống kê**

* Chỉnh sửa phương thức `thong_ke_doanh_thu()`: sử dụng vòng lặp để cộng tổng tiền của các phiếu đặt có trạng thái Đã xác nhận, bao gồm cả chi phí dịch vụ.
* Không tính các phiếu Chờ xác nhận hoặc Đã hủy vào doanh thu.
* Kiểm tra lại phương thức `thong_ke_ty_le_lap_day()` theo công thức:

  `ty_le_lap_day = (tong_so_cho_da_dat / tong_so_cho_toi_da) * 100`

* Xử lý trường hợp số chỗ tối đa không hợp lệ để tránh lỗi chia cho 0.
* Đảm bảo doanh thu và tỷ lệ lấp đầy thay đổi chính xác sau khi xác nhận hoặc hủy đặt tour.

Ví dụ: Tour có 20 chỗ, đã đặt 15 chỗ thì tỷ lệ lấp đầy là 75%. Sau khi hủy phiếu gồm 3 vé, tỷ lệ lấp đầy còn 60%.

**e. Hoàn thiện chức năng lưu trữ dữ liệu JSON**

* Tạo thư mục `data/` để lưu hai file JSON:

| File | Nội dung lưu trữ |
|:---|:---|
| `data.json` | Tour, lịch trình, khách hàng, dịch vụ, phiếu đặt tour và điểm đến từ Crawl/API |
| `users.json` | Danh sách tài khoản và vai trò người dùng |

* Thống nhất cấu trúc `data.json` sử dụng Dictionary chứa các List:

      {
          "tours": [],
          "customers": [],
          "services": [],
          "bookings": [],
          "destinations": []
      }

* Lịch trình từng ngày được lưu bên trong thông tin của mỗi tour, không tạo file JSON riêng cho lịch trình.
* Hoàn thiện phương thức `luu_du_lieu()`: sử dụng `to_dict()` của các lớp để chuyển đối tượng thành Dictionary và lưu toàn bộ dữ liệu nghiệp vụ vào `data.json`.
* Hoàn thiện phương thức `tai_du_lieu()`: đọc JSON và sử dụng vòng lặp để khôi phục các đối tượng tour, khách hàng, dịch vụ, lịch trình và phiếu đặt.
* Khôi phục đúng đối tượng `TourNoiDia` hoặc `TourQuocTe` dựa trên loại tour đã lưu.
* Khi khôi phục phiếu đặt, tìm đúng đối tượng tour, khách hàng và dịch vụ tương ứng theo mã đã lưu.
* Không gọi lại phương thức xác nhận đặt tour khi đọc JSON để tránh cộng số chỗ đã đặt nhiều lần.
* Phối hợp với thành viên phụ trách `user.py` để lưu và đọc dữ liệu tài khoản riêng trong `users.json`.
* Phối hợp với thành viên phụ trách `api_helper.py` để lưu dữ liệu điểm đến vào danh sách `destinations` mà không làm mất các dữ liệu khác.

**f. Hoàn thiện module xử lý file**

* Tái sử dụng các hàm `luu_json()` và `doc_json()` đã xây dựng ở giai đoạn 1.
* Sử dụng `with open(...)`, `json.dump()` và `json.load()` để đọc và ghi dữ liệu.
* Sử dụng `try...except` để xử lý các trường hợp file không tồn tại, file rỗng, JSON sai định dạng, không có quyền truy cập hoặc ghi file thất bại.
* Bổ sung cách sao lưu dữ liệu đơn giản trước khi ghi đè file.
* Không tự động ghi đè file dữ liệu bị lỗi bằng danh sách rỗng.
* Không thông báo lưu thành công nếu ghi file thất bại; có cách khôi phục dữ liệu trước khi thay đổi nếu lưu không thành công.
* Kiểm tra lại hàm `xuat_bao_cao_csv()` để đảm bảo xuất đúng dữ liệu thống kê và hiển thị được tiếng Việt.
* Cập nhật hàm `xuat_lich_trinh_text()` để xuất thông tin tour và nội dung lịch trình theo từng ngày.

**g. Liên kết các module nghiệp vụ và kiểm thử bước đầu**

* Liên kết các lớp Tour, KhachHang, DichVu, LichTrinhNgay và PhieuDatTour thông qua lớp QuanLyTour.
* Sử dụng các hàm xử lý file trong `file_helper.py` để đọc, ghi, sao lưu và xuất dữ liệu.
* Xây dựng các kịch bản kiểm thử trong `tour_manager.py` và `file_helper.py` thông qua `if __name__ == "__main__":`.
* Chuẩn bị dữ liệu và file kiểm thử riêng, không làm ảnh hưởng đến dữ liệu chính thức.
* Kiểm tra sự phối hợp giữa các module trong quá trình quản lý tour, khách hàng, dịch vụ, lịch trình, phiếu đặt, thống kê và lưu trữ dữ liệu.
* Phối hợp với các thành viên xử lý lỗi khi liên kết các module nghiệp vụ.
* Cập nhật hướng dẫn chạy kiểm thử trong `README.md`.

* **Nhiệm vụ kiểm thử:**
  * Kiểm thử thêm tour trùng mã, cập nhật tour không hợp lệ và xóa tour đang có phiếu đặt.
  * Kiểm thử tìm kiếm theo điểm đến, mức giá và ngày khởi hành.
  * Kiểm thử quản lý khách hàng, dịch vụ và phiếu đặt.
  * Kiểm thử thống kê doanh thu và tỷ lệ lấp đầy.
  * Kiểm thử đọc, ghi JSON và xuất file CSV, TXT.
  * Kiểm thử khả năng sao lưu và bảo toàn dữ liệu khi xảy ra lỗi.
  * Kiểm thử lưu và khôi phục dữ liệu JSON bằng cách khởi tạo lại đối tượng quản lý.
  * Phối hợp với các thành viên kiểm thử tích hợp bước đầu giữa các module nghiệp vụ.
  * Gửi kết quả kiểm thử cho Đỗ Yến Nhi tổng hợp.

* **Nội dung báo cáo phụ trách:**

**Đợt 1 – Viết song song với lập trình**

* **Mục 1.1. Nhóm thực hiện:**
  * Mục 1.1.1. Thông tin thành viên nhóm: lập bảng họ tên, mã sinh viên và lớp của từng thành viên.
  * Mục 1.1.2. Phân công nhiệm vụ: trình bày bảng tổng hợp nhiệm vụ lập trình, nội dung báo cáo và tỷ lệ đóng góp dự kiến của từng thành viên.

* **Mục 2.3.1. Thêm mới tour:**
  * Mô tả quá trình nhập thông tin tour, kiểm tra dữ liệu, kiểm tra trùng mã, thêm vào danh sách và lưu JSON.
  * Vẽ Flowchart chức năng thêm mới tour.

* **Mục 2.3.2. Cập nhật tour:**
  * Mô tả quá trình tìm tour theo mã, kiểm tra thông tin cập nhật và lưu dữ liệu mới.
  * Vẽ Flowchart chức năng cập nhật tour.

* **Mục 2.3.3. Xóa tour:**
  * Mô tả quá trình tìm tour, kiểm tra phiếu đặt liên quan và xóa dữ liệu.
  * Vẽ Flowchart chức năng xóa tour.

* **Mục 2.3.4. Tìm kiếm tour:**
  * Mô tả các tiêu chí tìm kiếm theo điểm đến, ngày khởi hành và mức giá.
  * Trình bày cách duyệt danh sách và trả về kết quả phù hợp.
  * Vẽ Flowchart chức năng tìm kiếm tour.

* **Mục 2.3.9. Thống kê doanh thu và tỷ lệ lấp đầy:**
  * Trình bày công thức thống kê doanh thu và tỷ lệ lấp đầy.
  * Giải thích cách sử dụng dữ liệu tour và phiếu đặt để thống kê.
  * Vẽ Flowchart cho các chức năng thống kê.

* **Mục 2.3.10. Xuất báo cáo và lịch trình:**
  * Mô tả chức năng xuất báo cáo thống kê CSV và lịch trình TXT.
  * Trình bày nội dung dữ liệu được xuất.
  * Vẽ Flowchart cho các chức năng xuất file.

* **Mục 2.4. Cách thức lưu trữ, quản lý dữ liệu:**
  * Mục 2.4.1. Cấu trúc dữ liệu JSON: mô tả cấu trúc `data.json`, `users.json`, vị trí lưu trữ và ý nghĩa các trường dữ liệu.
  * Mục 2.4.2. Hàm đọc ghi dữ liệu: mô tả các hàm `luu_json()`, `doc_json()`, `luu_du_lieu()` và `tai_du_lieu()`.
  * Giải thích cách chuyển đổi đối tượng thành Dictionary và khôi phục đối tượng từ JSON.
  * Trình bày cách xử lý lỗi khi đọc và ghi file.
  * Phối hợp với thành viên phụ trách tài khoản để mô tả chính xác cấu trúc `users.json`.


---

# BẢNG PHÂN CÔNG NHIỆM VỤ GIAI ĐOẠN 3

* Học phần: Lập trình Python
* Đề tài 19: Hệ thống quản lý tour và lịch trình du lịch
* Giai đoạn thực hiện: Hoàn thiện giao diện Tkinter, tích hợp nghiệp vụ, kiểm thử, đóng gói và hoàn thiện báo cáo.
* Thời gian: 09/12 – 18/12/2026.
* Deadline bàn giao code cá nhân: **12h00 ngày 12/12/2026**.
* Deadline hoàn thành toàn bộ ứng dụng: **21h00 ngày 13/12/2026 (Chủ nhật)**.
* Deadline hoàn thành báo cáo và chuẩn bị in: **16h00 ngày 17/12/2026**.
* Deadline nộp báo cáo: **18/12/2026**.

Giữ nguyên nghiệp vụ giai đoạn 2, chỉ bổ sung khi cần để đáp ứng đề tài hoặc tích hợp. Giao diện chính thức bắt đầu từ đầu. Ưu tiên kiến thức đã học. Mỗi thành viên tự kết nối nghiệp vụ, kiểm thử và sửa lỗi phần mình; không chờ toàn bộ main.py mới làm giao diện. Khi tích hợp, dùng chung đối tượng quản lý và tài khoản, chỉ main.py tạo Tk và gọi mainloop. Tên file mới là quy ước dự kiến cần thống nhất trong ngày 09/12.

---

### 1. Bảng tổng hợp phân công nhiệm vụ và tỷ lệ đóng góp

| STT | Họ và tên | File/module phụ trách | Nhiệm vụ chính | Tỷ lệ dự kiến |
|:---:|:---|:---|:---|:---:|
| 1 | Nguyễn Thị Phương Uyên | `tour.py`, `api_helper.py`, các giao diện tour, lịch trình, tìm kiếm, điểm đến | Tour, lịch trình, DateEntry, Canvas tuyến đường, API, Random, đóng gói | 25% |
| 2 | Trương Lý Bảo Ngân | `customer.py`, `user.py`, các giao diện tài khoản, khách hàng, dịch vụ, `sample_data.py` | Đăng nhập, đăng ký, phân quyền, khách hàng, dịch vụ, dữ liệu mẫu | 25% |
| 3 | Đỗ Yến Nhi | `booking.py`, các giao diện phiếu đặt, `tour_card.py`, `README.md`, `requirements.txt` | Đặt tour, Custom Widget, tổng hợp kiểm thử, hướng dẫn sử dụng, định dạng và in báo cáo | 25% |
| 4 | Nguyễn Hữu Phương Uyên | `main.py`, `config.py`, `tour_manager.py`, `file_helper.py`, giao diện Admin/User, thống kê, xuất file | Khung chương trình, quản lý nghiệp vụ, thống kê, tích hợp, tổng hợp nội dung báo cáo | 25% |
| | Tổng cộng | | | 100% |

Tỷ lệ đóng góp trên là dự kiến, điều chỉnh theo kết quả thực tế.

---

### 2. Chi tiết phân công nhiệm vụ từng thành viên

#### 1. Nguyễn Thị Phương Uyên

* File phụ trách:
  * `models/tour.py`, `utils/api_helper.py` (bổ sung khi cần).
  * `views/tour_view.py`, `views/itinerary_view.py`, `views/search_view.py`, `views/tour_detail_view.py`, `views/destination_view.py` (tạo mới).
  * Các file phục vụ đóng gói.

##### Chi tiết nhiệm vụ lập trình

###### a. Thống nhất nghiệp vụ và cách kết nối

* Rà soát Tour, TourNoiDia, TourQuocTe và API; giữ nguyên công thức giá vé. Thống nhất định dạng ngày lưu JSON và cách gọi hàm quản lý với Nguyễn Hữu Phương Uyên.
* Gửi Nhi quy ước truyền đối tượng Tour, mã tour, giá vé, số chỗ còn lại và thống nhất cách gọi TourCard. Không cần chờ giao diện hoàn thành.
* Nhận quy chuẩn giao diện từ Nguyễn Hữu Phương Uyên lúc **12h ngày 09/12**, khung `main.py` và quy ước hàm lúc **22h ngày 09/12**. Trong khi chờ, rà soát `tour.py`, `api_helper.py` và phác thảo form.
* Deadline: **22h ngày 09/12**.

###### b. Giao diện quản lý tour – `views/tour_view.py`

* Tạo form nhập mã, tên, điểm đến, loại tour, số ngày, ngày khởi hành, giá cơ bản, số chỗ tối đa, phụ thu hoặc phí visa; sử dụng Treeview và DateEntry.
* Thực hiện thêm, sửa, xóa, xem danh sách, tìm kiếm, nhập lại; chọn dòng để điền form; kiểm tra đầu vào và dùng Messagebox.
* Kết nối các hàm CRUD hiện có trong `tour_manager.py`, lưu JSON. Nếu chưa nhận main.py, chạy thử giao diện độc lập bằng manager hiện có.
* Deadline thiết kế: **12h ngày 10/12**; kết nối nghiệp vụ: **22h ngày 10/12**.

###### c. Giao diện lịch trình – `views/itinerary_view.py`

* Chọn tour, nhập số thứ tự ngày, tiêu đề, hoạt động sáng/chiều/tối; hiển thị Treeview; thêm, sửa, xóa từng ngày và lưu JSON.
* Cần Nguyễn Hữu Phương Uyên gửi `controllers/tour_manager.py` có hàm lưu lịch trình và hoàn tác trước **22h ngày 10/12**. Trong lúc chờ, thiết kế form và thử các phương thức lịch trình có sẵn trong `tour.py`.
* Deadline: **12h ngày 11/12**.

###### d. Tìm kiếm, chi tiết tour và Canvas tuyến đường

* Viết `views/search_view.py`, `views/tour_detail_view.py`: lọc theo điểm đến, ngày (DateEntry), giá bằng hàm `tim_kiem()`; xem giá thực tế, số chỗ, lịch trình; nút đặt tour chuyển sang màn hình của Nhi.
* Dùng Canvas minh họa các điểm/hoạt động theo thứ tự hành trình bằng hình và đường nối; không cần bản đồ trực tuyến.
* Nhận `widgets/tour_card.py` từ Nhi trước **18h ngày 11/12**; phối hợp kết nối `views/booking_view.py` (Nhi hoàn thành trước **22h ngày 10/12**). Trong lúc chờ, viết bộ lọc, trang chi tiết và Canvas; dùng Label/Button tạm để hiển thị tour.
* Deadline: **22h ngày 11/12**.

###### e. API và Random – `views/destination_view.py`

* Kết nối `api_helper.py`, tìm điểm đến theo từ khóa, hiển thị tên, địa chỉ, tọa độ, nguồn; thông báo lỗi mạng hoặc lỗi lưu. Đồng bộ danh sách điểm đến sau khi lưu thành công.
* Dùng random gợi ý một điểm đến từ danh sách; xử lý danh sách rỗng.
* Cần hàm làm mới điểm đến trong `tour_manager.py` từ Nguyễn Hữu Phương Uyên trước **22h ngày 10/12**. Trong lúc chờ, làm form API và Random bằng dữ liệu thử.
* Deadline: **12h ngày 12/12**.

###### f. Dữ liệu mẫu

* Gửi Ngân danh sách tour nội địa, quốc tế, lịch trình và điểm đến, đúng cấu trúc JSON; thống nhất mã với Ngân và Nhi từ ngày 09/12. Không ghi đè JSON chung khi Ngân đang tổng hợp.
* Deadline bàn giao: **18h ngày 11/12**.

###### g. Đóng gói ứng dụng

* Chuẩn bị công cụ đóng gói, thử với giao diện riêng, kiểm tra đường dẫn JSON và thư viện. Nhận `requirements.txt` sơ bộ từ Nhi trước **12h ngày 12/12**, bản chính thức trước **12h ngày 13/12**.
* Cần Nguyễn Hữu Phương Uyên bàn giao mã nguồn tích hợp và Ngân bàn giao JSON mẫu; chỉ đóng gói chính thức sau khi có bản tích hợp lúc **12h ngày 13/12**. Trong lúc chờ, thử công cụ, kiểm tra tài nguyên và cấu hình đường dẫn.
* Tạo file thực thi, phối hợp Nhi chạy trên máy khác, kiểm tra đăng nhập, đọc ghi JSON, API và xuất file. Báo lỗi cho đúng người phụ trách rồi đóng gói lại.
* Deadline thử công cụ: **22h ngày 12/12**; bản đóng gói đầu: **15h ngày 13/12**; bản cuối: **21h ngày 13/12**.

##### Nhiệm vụ kiểm thử

* Kiểm thử CRUD tour, lịch trình, tìm kiếm, DateEntry, Treeview, Canvas, API, Random, chuyển sang đặt tour và khả năng lưu/đọc lại JSON. Ghi đầu vào, kết quả mong đợi, thực tế, Pass/Fail.
* Bàn giao code và kết quả cá nhân cho Nhi: **12h ngày 12/12**. Phối hợp tích hợp và gửi kết quả kiểm thử ứng dụng: **16h ngày 13/12**; bổ sung kết quả đóng gói: **21h ngày 13/12**.


---

#### 2. Trương Lý Bảo Ngân

* File phụ trách:
  * `models/customer.py`, `models/user.py` (bổ sung khi cần).
  * `views/auth_view.py`, `views/customer_view.py`, `views/service_view.py`, `views/profile_view.py` (tạo mới).
  * `utils/sample_data.py`, `data/data.json`, `data/users.json` (dữ liệu mẫu).

##### Chi tiết nhiệm vụ lập trình

###### a. Thống nhất nghiệp vụ tài khoản, khách hàng và dịch vụ

* Rà soát KhachHang, DichVu, TaiKhoan, QuanLyTaiKhoan; giữ cơ chế băm mật khẩu. Thống nhất liên kết mã khách hàng, xử lý lỗi lưu khi đăng ký và ràng buộc xóa với Nguyễn Hữu Phương Uyên.
* Gửi Nhi quy ước lấy khách hàng hiện tại, danh sách dịch vụ và kiểm tra quyền phiếu đặt. Nhận quy chuẩn giao diện lúc **12h ngày 09/12**, khung main.py lúc **22h ngày 09/12** từ Nguyễn Hữu Phương Uyên. Trong lúc chờ, kiểm thử `customer.py`, `user.py`.
* Deadline: **22h ngày 09/12**.

###### b. Đăng nhập, đăng ký – `views/auth_view.py`

* Form đăng nhập, đăng ký (họ tên, SĐT, email, tên đăng nhập, mật khẩu, xác nhận); hiện/ẩn mật khẩu, kiểm tra rỗng, Regex, trùng tài khoản, xác nhận mật khẩu. Có thể bổ sung Enter, nhập lại, ghi nhớ tên đăng nhập.
* Kết nối QuanLyTaiKhoan và QuanLyTour; đăng ký User gắn khách hàng tương ứng, xử lý lỗi lưu hai file, không cho tự đăng ký Admin. Trả tài khoản/quyền cho main.py để điều hướng.
* Trong lúc chờ khung main.py hoặc hàm hỗ trợ đăng ký, làm form và thử đăng nhập/đăng ký với dữ liệu riêng; thống nhất cách gọi hàm với Nguyễn Hữu Phương Uyên từ ngày 09/12. Bàn giao `auth_view.py` cho bạn ấy ngay khi hoàn thành.
* Deadline thiết kế: **12h ngày 10/12**; kết nối và bàn giao: **22h ngày 10/12**.

###### c. Quản lý khách hàng – `views/customer_view.py`

* Form theo thuộc tính KhachHang, Treeview, thêm, sửa, xóa, xem, tìm kiếm, nhập lại; kiểm tra email/SĐT bằng Regex. Không xóa khách hàng còn tài khoản hoặc phiếu đặt liên quan.
* Cần Nguyễn Hữu Phương Uyên gửi `controllers/tour_manager.py` có hàm sửa/xóa khách hàng trước **22h ngày 10/12**. Trong lúc chờ, viết form, bảng, kết nối thêm/tìm khách hàng đã có.
* Deadline: **12h ngày 11/12**.

###### d. Quản lý dịch vụ – `views/service_view.py`

* Form mã, tên, đơn giá và thuộc tính hiện có; Treeview, thêm, sửa, xóa, xem, nhập lại; kiểm tra dữ liệu và ràng buộc phiếu đặt.
* Cần hàm sửa/xóa dịch vụ trong `tour_manager.py` từ Nguyễn Hữu Phương Uyên trước **22h ngày 10/12**. Trong lúc chờ, làm bảng và chức năng thêm/hiển thị; Nhi lấy danh sách từ manager dùng chung.
* Deadline: **22h ngày 11/12**.

###### e. Thông tin cá nhân, đổi mật khẩu và phân quyền

* Viết `views/profile_view.py`: hiển thị tài khoản, thông tin khách hàng tương ứng; đổi mật khẩu với kiểm tra mật khẩu hiện tại và xác nhận mới, lưu an toàn.
* Phối hợp Nguyễn Hữu Phương Uyên kết nối quyền Admin/User trong main.py; phối hợp Nhi kiểm tra quyền xem/hủy phiếu. Kiểm tra quyền trước thao tác nghiệp vụ, không chỉ ẩn nút; đăng xuất xóa phiên hiện tại.
* Trong lúc chờ các màn hình hoàn chỉnh, thử `profile_view.py` và các hàm kiểm tra quyền trong `user.py` bằng tài khoản thử.
* Deadline profile và kiểm thử quyền: **12h ngày 12/12**; tích hợp quyền: **22h ngày 12/12**.

###### f. Tạo và tổng hợp dữ liệu mẫu

* Viết `utils/sample_data.py` để tạo lại dữ liệu; chuẩn bị Admin/User, khách hàng, dịch vụ; mật khẩu được băm theo code hiện có.
* Nhận dữ liệu tour, lịch trình, điểm đến từ Nguyễn Thị Phương Uyên và phiếu đặt từ Nhi trước **18h ngày 11/12**. Trong lúc chờ, tạo tài khoản, khách hàng, dịch vụ và thống nhất mã liên kết.
* Tổng hợp `data.json`, `users.json`; đảm bảo mã liên kết đúng, số chỗ đã đặt khớp phiếu xác nhận, có phiếu chờ xác nhận/đã xác nhận/đã hủy. Gửi cả nhóm bộ dữ liệu và thông tin tài khoản demo.
* Deadline: **12h ngày 12/12**.

##### Nhiệm vụ kiểm thử

* Kiểm thử đăng ký, đăng nhập đúng/sai, đổi mật khẩu, đăng xuất, liên kết khách hàng, lỗi lưu, Regex, CRUD khách hàng/dịch vụ, phân quyền, dữ liệu mẫu và đọc lại JSON.
* Gửi code và kết quả cá nhân cho nhóm trưởng/Nhi trước **12h ngày 12/12**. Sửa lỗi tích hợp trước **12h ngày 13/12**, gửi kết quả tích hợp cho Nhi trước **16h ngày 13/12**; kiểm tra lại bản cuối trước **21h ngày 13/12**.
* 

#### 3. Đỗ Yến Nhi

* File phụ trách:
  * `models/booking.py` (bổ sung khi cần).
  * `views/booking_view.py`, `views/booking_history_view.py`, `views/booking_manager_view.py` (tạo mới).
  * `widgets/tour_card.py` (tạo mới).
  * `README.md`, `requirements.txt`.

##### Chi tiết nhiệm vụ lập trình

###### a. Thống nhất nghiệp vụ đặt tour

* Rà soát PhieuDatTour, LichTrinhNgay, tính tiền, số chỗ, xác nhận/hủy; không đổi công thức tính tiền hiện tại.
* Nhận quy ước Tour và TourCard từ Nguyễn Thị Phương Uyên, khách hàng hiện tại, dịch vụ và quyền từ Ngân trước **22h ngày 09/12**. Nhận quy chuẩn giao diện lúc **12h ngày 09/12**, khung main.py lúc **22h ngày 09/12** từ Nguyễn Hữu Phương Uyên.
* Trong lúc chờ, kiểm thử `booking.py` và các hàm đặt tour trong `tour_manager.py` hiện có bằng đối tượng mẫu.
* Deadline: **22h ngày 09/12**.

###### b. Giao diện đặt tour – `views/booking_view.py`

* Hiển thị tour, giá vé, số chỗ, số lượng vé, danh sách dịch vụ lựa chọn và tổng tiền; kiểm tra dữ liệu, tạo phiếu chờ xác nhận và lưu JSON qua QuanLyTour.
* Không cần chờ giao diện tìm kiếm hoặc đăng nhập hoàn chỉnh: dùng Tour, KhachHang, DichVu mẫu để thử. Kết nối đối tượng được truyền theo quy ước ở mục a; gửi cách gọi màn hình cho Nguyễn Thị Phương Uyên.
* Deadline thiết kế: **12h ngày 10/12**; kết nối nghiệp vụ: **22h ngày 10/12**.

###### c. Lịch sử đặt tour – `views/booking_history_view.py`

* Hiển thị bằng Treeview các phiếu thuộc khách hàng đang đăng nhập, tổng tiền, số vé, trạng thái; xem chi tiết, hủy phiếu theo nghiệp vụ và quyền hiện có.
* Cần Ngân cung cấp cách lấy tài khoản và kiểm tra quyền trong `user.py` từ ngày 09/12; nếu chưa có auth_view.py, kiểm thử bằng hai tài khoản mẫu để đảm bảo không xem/hủy phiếu người khác.
* Deadline: **12h ngày 11/12**.

###### d. Custom Widget – `widgets/tour_card.py`

* Viết lớp TourCard kế thừa `tk.Frame`, hiển thị tên tour, điểm đến, giá, số chỗ, nút xem chi tiết; nhận đối tượng Tour và hàm xử lý từ giao diện gọi widget.
* Thống nhất cách sử dụng với Nguyễn Thị Phương Uyên từ ngày 09/12; thử widget độc lập, không chờ trang tìm kiếm hoàn thành.
* Deadline bàn giao cho Nguyễn Thị Phương Uyên: **18h ngày 11/12**.

###### e. Quản lý phiếu đặt Admin – `views/booking_manager_view.py`

* Treeview danh sách phiếu, xem chi tiết, lọc trạng thái, xác nhận và hủy phiếu; kiểm tra quyền và số chỗ, cập nhật bảng và số liệu liên quan sau thao tác.
* Sử dụng các hàm xác nhận/hủy có sẵn trong `tour_manager.py`; trong lúc chờ main.py và tài khoản Admin thật, thử bằng dữ liệu riêng, không sửa JSON chung.
* Deadline: **22h ngày 11/12**.

###### f. Cung cấp dữ liệu phiếu đặt mẫu

* Thống nhất mã tour, khách hàng, dịch vụ với Uyên và Ngân từ ngày 09/12; gửi phiếu ở các trạng thái và thông tin liên kết cho Ngân tổng hợp. Trong lúc chờ danh sách mẫu cuối, chuẩn bị kịch bản đặt/xác nhận/hủy và dữ liệu tạm.
* Deadline bàn giao: **18h ngày 11/12**. Nhận bộ JSON mẫu hoàn chỉnh của Ngân lúc **12h ngày 12/12** để kiểm thử tích hợp.

###### g. README, requirements và kiểm thử toàn hệ thống

* Thu danh sách thư viện thực tế từ cả nhóm, viết `requirements.txt` sơ bộ gửi Uyên đóng gói trước **12h ngày 12/12**. Viết README hướng dẫn cài đặt, chạy main.py, tài khoản demo, chức năng, tạo lại dữ liệu; cập nhật hướng dẫn chạy bản đóng gói khi có kết quả.
* Nhận kết quả kiểm thử cá nhân của cả nhóm trước **12h ngày 12/12**, kết quả tích hợp trước **16h ngày 13/12**. Trong lúc chờ, chuẩn bị bảng test (đầu vào, mong đợi, thực tế, trạng thái) và các luồng Admin/User; không đánh dấu đạt khi chưa thử.
* Nhận bản đóng gói đầu từ Nguyễn Thị Phương Uyên lúc **15h ngày 13/12**, phối hợp chạy trên máy khác và cập nhật lỗi/kết quả.
* Deadline README và requirements chính thức phục vụ đóng gói: **12h ngày 13/12**; tổng hợp test: **18h ngày 13/12**; cập nhật kết quả cuối và hướng dẫn file thực thi: **21h ngày 13/12**.

##### Nhiệm vụ kiểm thử

* Kiểm thử tạo phiếu, tổng tiền, số lượng vé, dịch vụ, đủ/thiếu chỗ, xác nhận lại, hủy phiếu, quyền xem/hủy, lưu và khôi phục JSON, Custom Widget.
* Bàn giao code cá nhân đã thử trước **12h ngày 12/12**; phối hợp tích hợp tối 12/12 và sửa lỗi trước **12h ngày 13/12**. Tổng hợp kiểm thử của cả nhóm theo mục g.


---

#### 4. Nguyễn Hữu Phương Uyên

* File phụ trách:
  * `main.py` (tạo mới), `config.py`, `controllers/tour_manager.py`, `utils/file_helper.py` (bổ sung khi cần).
  * `views/admin_view.py`, `views/user_view.py`, `views/statistics_view.py`, `views/report_view.py` (tạo mới).

##### Chi tiết nhiệm vụ lập trình

###### a. Quy chuẩn giao diện và khung chương trình

* Chốt thư mục, màu, font, bố cục, cách viết lớp giao diện, cách truyền manager/tài khoản và chuyển màn hình; gửi cả nhóm trước **12h ngày 09/12**.
* Viết khung `main.py`, Admin/User và điều hướng, dùng chung QuanLyTour và QuanLyTaiKhoan. Chốt tên hàm, tham số, kết quả trả về với Uyên, Ngân, Nhi; gửi khung để mọi người tích hợp.
* Chưa cần đợi các giao diện khác: dùng màn hình tạm hoặc hàm chuyển trang giả lập.
* Deadline khung và quy ước hàm: **22h ngày 09/12**.

###### b. Bổ sung nghiệp vụ quản lý – `controllers/tour_manager.py`

* Bổ sung sửa/xóa khách hàng, dịch vụ, kiểm tra ràng buộc với phiếu đặt và tài khoản; thống nhất cơ chế đăng ký liên kết khách hàng với Ngân.
* Bổ sung quản lý lưu lịch trình, hoàn tác khi lưu thất bại, chuẩn hóa ngày tìm kiếm và làm mới điểm đến sau API. Giữ nguyên các chức năng đã hoạt động tốt.
* Nhận yêu cầu tham số và ràng buộc từ Ngân, Uyên trước **22h ngày 09/12**. Trong lúc chờ, làm khung main.py và kiểm thử manager hiện tại. Bàn giao bản manager cập nhật cho hai bạn trước **22h ngày 10/12**; nếu cần hàm cho đăng ký, thống nhất và bàn giao sớm để Ngân kịp kết nối.
* Deadline: **22h ngày 10/12**.

###### c. Tổng quan Admin và khung User

* Viết `views/admin_view.py`, `views/user_view.py`: menu theo quyền, vùng nội dung, đăng xuất; tổng quan hiển thị số tour, khách hàng, phiếu đặt, doanh thu. Khung User chứa vùng hiển thị tìm kiếm/chi tiết tour của Uyên.
* Nhận `views/auth_view.py` từ Ngân trước **22h ngày 10/12** để kết nối đăng nhập. Trong lúc chờ, xây dựng menu, tổng quan, thử với tài khoản và dữ liệu riêng.
* Deadline: **12h ngày 11/12**.

###### d. Thống kê – `views/statistics_view.py`

* Gọi các phương thức thống kê doanh thu, tỷ lệ lấp đầy đã có trong manager; vẽ biểu đồ Canvas, làm mới số liệu sau thao tác đặt/xác nhận/hủy. Xử lý dữ liệu rỗng.
* Có thể hoàn thành bằng dữ liệu kiểm thử hiện tại, không cần chờ giao diện đặt tour của Nhi.
* Deadline: **22h ngày 11/12**.

###### e. Xuất báo cáo – `views/report_view.py`

* Kết nối các hàm CSV, TXT trong `file_helper.py`; cho chọn nơi lưu và tour cần xuất lịch trình, thông báo kết quả/lỗi. Kiểm tra tiếng Việt và số liệu xuất.
* Sử dụng dữ liệu thử trong lúc chờ JSON mẫu của Ngân; không cần chờ các màn hình khác.
* Deadline: **12h ngày 12/12**.

###### f. Tích hợp chương trình

* Nhận dần các file đã hoàn thành; kết nối auth của Ngân trước, sau đó các màn hình tour, lịch trình, tìm kiếm, điểm đến của Uyên; khách hàng, dịch vụ, profile của Ngân; đặt tour, lịch sử, quản lý phiếu và widget của Nhi.
* Cần cả ba thành viên bàn giao code cá nhân đã kiểm thử và Ngân gửi `data.json`, `users.json` mẫu trước **12h ngày 12/12**. Trong lúc chờ, hoàn thiện thống kê, xuất file, menu và các phần đã nhận.
* Kết nối tất cả màn hình vào main.py, dùng chung manager, kiểm tra phân quyền, làm mới dữ liệu, xử lý ngoại lệ lúc khởi động; mỗi thành viên tự sửa lỗi module mình.
* Deadline tích hợp lần đầu: **22h ngày 12/12**; bàn giao bản ổn định cho Nguyễn Thị Phương Uyên đóng gói: **12h ngày 13/12**.
* Chốt phiên bản cuối trên GitHub sau khi nhận xác nhận sửa lỗi và kết quả đóng gói; thông báo mọi thay đổi để đóng gói lại đúng phiên bản.
* Deadline: **21h ngày 13/12**.

##### Nhiệm vụ kiểm thử

* Kiểm thử các hàm mới, ràng buộc xóa, lưu/hoàn tác JSON, chuẩn hóa ngày; tổng quan, thống kê Canvas, CSV/TXT, khởi động, điều hướng Admin/User, phân quyền và đồng bộ giữa màn hình.
* Gửi kết quả cá nhân cho Nhi trước **12h ngày 12/12**, kết quả tích hợp trước **16h ngày 13/12**. Phối hợp các thành viên xử lý lỗi, không sửa thay toàn bộ module của người khác.






