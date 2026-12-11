# -*- coding: utf-8 -*-
# Đỗ Yến Nhi - Giao diện đặt tour
import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

from config import ROLE_USER
from models.booking import PhieuDatTour

MAU_CHU_DAO = "#12465B"
MAU_PHU = "#29667B"
MAU_NEN = "#F1F5F9"
MAU_TRANG = "#FFFFFF"
MAU_CHU = "#334155"
MAU_QUAY_LAI = "#E2E8F0"


class GiaoDienDatTour(tk.Frame):
    def __init__(self, parent, quan_ly_tour, quan_ly_tai_khoan,
                 chuyen_trang, ma_tour):
        super().__init__(parent, bg=MAU_NEN)
        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan
        self.chuyen_trang = chuyen_trang
        self.ma_tour = ma_tour
        self.tour = quan_ly_tour.lay_tour_theo_ma(ma_tour)
        self.khach_hang = quan_ly_tai_khoan.lay_khach_hang_hien_tai(quan_ly_tour)
        self.ds_chon_dich_vu = []
        self.ds_checkbutton = []
        self.da_dat = False

        # Chỉ User có thông tin khách hàng hợp lệ mới được đặt tour.
        if not quan_ly_tai_khoan.kiem_tra_quyen(ROLE_USER):
            self.hien_thi_loi("Vui lòng đăng nhập bằng tài khoản User.")
            return
        if self.tour is None:
            self.hien_thi_loi("Không tìm thấy tour được chọn.")
            return
        if self.khach_hang is None:
            self.hien_thi_loi("Tài khoản chưa liên kết với khách hàng.")
            return

        self.tao_giao_dien()
        self.cap_nhat_tong_tien()

    # Định dạng tiền và ngày chỉ để hiển thị, không đổi dữ liệu gốc.
    def dinh_dang_tien(self, so_tien):
        return f"{so_tien:,.0f}".replace(",", ".") + " đ"

    def dinh_dang_ngay(self, ngay):
        ngay_chuan = self.quan_ly_tour.chuan_hoa_ngay(ngay)
        return datetime.strptime(ngay_chuan, "%Y-%m-%d").strftime("%d/%m/%Y")

    def hien_thi_loi(self, noi_dung):
        tk.Label(self, text="ĐẶT TOUR DU LỊCH", bg=MAU_NEN,
                 fg=MAU_CHU_DAO, font=("Arial", 20, "bold")).pack(
                     anchor="w", padx=12, pady=4)
        tk.Label(self, text=noi_dung, bg=MAU_NEN, fg=MAU_CHU,
                 font=("Arial", 12)).pack(padx=20, pady=20)
        tk.Button(self, text="Quay lại", bg=MAU_QUAY_LAI, fg=MAU_CHU,
                  font=("Arial", 11), command=self.quay_lai).pack()

    def tao_giao_dien(self):
        # Phần nội dung có thể cuộn khi khung User không đủ chiều cao.
        khung_noi_dung = tk.Frame(self, bg=MAU_NEN)
        khung_noi_dung.pack(fill="both", expand=True, padx=12, pady=(0, 4))
        canvas_noi_dung = tk.Canvas(khung_noi_dung, bg=MAU_NEN,
                                    highlightthickness=0, width=1, height=1)
        thanh_cuon_noi_dung = ttk.Scrollbar(khung_noi_dung, orient="vertical",
                                          command=canvas_noi_dung.yview)
        canvas_noi_dung.configure(yscrollcommand=thanh_cuon_noi_dung.set)
        thanh_cuon_noi_dung.pack(side="right", fill="y")
        canvas_noi_dung.pack(side="left", fill="both", expand=True)
        noi_dung = tk.Frame(canvas_noi_dung, bg=MAU_NEN)
        cua_so_noi_dung = canvas_noi_dung.create_window((0, 0), window=noi_dung,
                                                        anchor="nw")

        def cap_nhat_khung(event=None):
            # Không ép nội dung thấp hơn chiều cao cần thiết của các widget.
            chieu_cao = max(noi_dung.winfo_reqheight(), canvas_noi_dung.winfo_height())
            canvas_noi_dung.itemconfigure(cua_so_noi_dung,
                                         width=canvas_noi_dung.winfo_width(),
                                         height=chieu_cao)
            canvas_noi_dung.configure(scrollregion=canvas_noi_dung.bbox("all"))

        noi_dung.bind("<Configure>", cap_nhat_khung)
        canvas_noi_dung.bind("<Configure>", cap_nhat_khung)

        khung_tieu_de = tk.Frame(noi_dung, bg=MAU_NEN)
        khung_tieu_de.pack(fill="x", pady=(0, 4))
        tk.Label(khung_tieu_de, text="ĐẶT TOUR DU LỊCH", bg=MAU_NEN,
                 fg=MAU_CHU_DAO, font=("Arial", 20, "bold")).pack(side="left")
        tk.Label(khung_tieu_de, text="Kiểm tra thông tin và chọn dịch vụ cho chuyến đi.",
                 bg=MAU_NEN, fg=MAU_CHU, font=("Arial", 11)).pack(side="left", padx=12)

        # 1. Thông tin tour
        khung_tour = tk.Frame(noi_dung, bg=MAU_TRANG)
        khung_tour.pack(fill="x", pady=(0, 4))
        tk.Label(khung_tour, text=self.tour.ma_tour + " - " + self.tour.ten_tour,
                 bg=MAU_TRANG, fg=MAU_CHU_DAO, font=("Arial", 16, "bold"),
                 wraplength=850, justify="left").grid(row=0, column=0, columnspan=3,
                                                       sticky="w", padx=12, pady=(4, 1))
        thong_tin = [
            "Điểm đến: " + self.tour.diem_den,
            "Khởi hành: " + self.dinh_dang_ngay(self.tour.ngay_khoi_hanh),
            "Giá vé: " + self.dinh_dang_tien(self.tour.tinh_gia_ve()) + "/vé",
            f"Thời gian: {self.tour.so_ngay} ngày"
        ]
        for i in range(len(thong_tin)):
            tk.Label(khung_tour, text=thong_tin[i], bg=MAU_TRANG,
                     fg=MAU_CHU, font=("Arial", 11)).grid(
                         row=i // 3 + 1, column=i % 3, sticky="w", padx=12, pady=0)
        self.lbl_so_cho = tk.Label(khung_tour, bg=MAU_TRANG, fg=MAU_PHU,
                                   font=("Arial", 12, "bold"))
        self.lbl_so_cho.grid(row=2, column=1, columnspan=2,
                             sticky="w", padx=12, pady=(0, 4))
        khung_tour.columnconfigure(0, weight=1)
        khung_tour.columnconfigure(1, weight=1)
        khung_tour.columnconfigure(2, weight=1)

        # 2. Khách hàng và dịch vụ, đặt cạnh nhau để tiết kiệm diện tích.
        khung_form = tk.Frame(noi_dung, bg=MAU_NEN)
        khung_form.pack(fill="both", expand=True)
        khung_form.columnconfigure(0, weight=1)
        khung_form.columnconfigure(1, weight=1)
        khung_form.rowconfigure(0, weight=1)
        khung_khach = tk.Frame(khung_form, bg=MAU_TRANG)
        khung_khach.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        tk.Label(khung_khach, text="Thông tin khách hàng", bg=MAU_TRANG,
                 fg=MAU_CHU_DAO, font=("Arial", 14, "bold")).pack(
                     anchor="w", padx=12, pady=(4, 1))
        # Mã khách và SĐT nằm cùng một dòng để giảm chiều cao.
        khung_ma_sdt = tk.Frame(khung_khach, bg=MAU_TRANG)
        khung_ma_sdt.pack(fill="x", padx=12)
        tk.Label(khung_ma_sdt, text="Mã khách: " + self.khach_hang.ma_kh,
                 bg=MAU_TRANG, fg=MAU_CHU, font=("Arial", 11)).pack(side="left")
        tk.Label(khung_ma_sdt, text="SĐT: " + self.khach_hang.sdt,
                 bg=MAU_TRANG, fg=MAU_CHU, font=("Arial", 11)).pack(side="left", padx=(20, 0))
        for thong_tin_khach in ["Họ tên: " + self.khach_hang.ho_ten,
                                "Email: " + self.khach_hang.email]:
            tk.Label(khung_khach, text=thong_tin_khach, bg=MAU_TRANG, fg=MAU_CHU,
                     font=("Arial", 11), wraplength=420, justify="left").pack(
                         anchor="w", padx=12, pady=0)
        khung_ve = tk.Frame(khung_khach, bg=MAU_TRANG)
        khung_ve.pack(fill="x", padx=12, pady=(2, 4))
        tk.Label(khung_ve, text="Số lượng vé:", bg=MAU_TRANG, fg=MAU_CHU,
                 font=("Arial", 11, "bold")).pack(side="left", padx=(0, 10))
        self.entry_so_ve = tk.Entry(khung_ve, font=("Arial", 12), width=8)
        self.entry_so_ve.insert(0, "1")
        self.entry_so_ve.pack(side="left", ipady=1)
        self.entry_so_ve.bind("<KeyRelease>", self.cap_nhat_tong_tien)

        khung_dv = tk.Frame(khung_form, bg=MAU_TRANG)
        khung_dv.grid(row=0, column=1, sticky="nsew", padx=(5, 0))
        tk.Label(khung_dv, text="Dịch vụ đi kèm", bg=MAU_TRANG, fg=MAU_CHU_DAO,
                 font=("Arial", 14, "bold")).pack(anchor="w", padx=12, pady=(4, 1))
        tk.Label(khung_dv, text="Đơn giá tính theo từng khách", bg=MAU_TRANG,
                 fg=MAU_CHU, font=("Arial", 11)).pack(anchor="w", padx=12)

        # Canvas và thanh cuộn giúp hiển thị được danh sách dịch vụ dài.
        khung_cuon = tk.Frame(khung_dv, bg=MAU_TRANG)
        khung_cuon.pack(fill="both", expand=True, padx=12, pady=(2, 4))
        canvas = tk.Canvas(khung_cuon, bg=MAU_TRANG, height=75, width=320,
                           highlightthickness=0)
        thanh_cuon = ttk.Scrollbar(khung_cuon, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=thanh_cuon.set)
        thanh_cuon.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        danh_sach = tk.Frame(canvas, bg=MAU_TRANG)
        cua_so = canvas.create_window((0, 0), window=danh_sach, anchor="nw")
        danh_sach.bind("<Configure>", lambda event: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda event: canvas.itemconfigure(cua_so, width=event.width))
        for dich_vu in self.quan_ly_tour.ds_dich_vu:
            bien_chon = tk.BooleanVar(master=self, value=False)
            self.ds_chon_dich_vu.append((dich_vu, bien_chon))
            check = tk.Checkbutton(danh_sach, text=dich_vu.ten_dv + " - " + self.dinh_dang_tien(dich_vu.don_gia),
                           variable=bien_chon, command=self.cap_nhat_tong_tien,
                           bg=MAU_TRANG, fg=MAU_CHU, font=("Arial", 11),
                           activebackground=MAU_TRANG, anchor="w")
            check.pack(fill="x", pady=0)
            self.ds_checkbutton.append(check)
        if not self.ds_chon_dich_vu:
            tk.Label(danh_sach, text="Chưa có dịch vụ đi kèm.", bg=MAU_TRANG,
                     fg=MAU_CHU, font=("Arial", 11)).pack(anchor="w")

        # 3. Tổng tiền dự kiến và các nút chức năng
        khung_tien = tk.Frame(self, bg=MAU_TRANG)
        khung_tien.pack(fill="x", padx=12, pady=(0, 3))
        tk.Label(khung_tien, text="Tổng tiền dự kiến", bg=MAU_TRANG,
                 fg=MAU_CHU_DAO, font=("Arial", 14, "bold")).pack(side="left", padx=12, pady=3)
        self.lbl_tong_tien = tk.Label(khung_tien, text="---", bg=MAU_TRANG,
                                     fg=MAU_CHU_DAO, font=("Arial", 20, "bold"))
        self.lbl_tong_tien.pack(side="right", padx=12, pady=3)
        lbl_ghi_chu = tk.Label(self, text="Phiếu mới chờ Admin xác nhận. Số chỗ và tổng tiền chỉ được chốt khi xác nhận.",
                               bg=MAU_NEN, fg=MAU_CHU, font=("Arial", 11), wraplength=950,
                               justify="left")
        lbl_ghi_chu.pack(anchor="w", padx=12, pady=(0, 3))
        khung_nut = tk.Frame(self, bg=MAU_NEN)
        khung_nut.pack(fill="x", padx=12, pady=(0, 4))
        tk.Button(khung_nut, text="Quay lại", bg=MAU_QUAY_LAI, fg=MAU_CHU,
                  font=("Arial", 11), width=16, height=1, pady=3, relief="flat",
                  command=self.quay_lai).pack(side="left", padx=(0, 10))
        self.nut_tinh = tk.Button(khung_nut, text="Tính tổng tiền", bg=MAU_PHU, fg="white",
                                  font=("Arial", 11), width=16, height=1, pady=3, relief="flat",
                                  command=self.tinh_tong_tien)
        self.nut_tinh.pack(side="right", padx=(10, 0))
        self.nut_dat = tk.Button(khung_nut, text="Đặt tour", bg=MAU_CHU_DAO, fg="white",
                                 font=("Arial", 11, "bold"), width=16, height=1, pady=3, relief="flat",
                                 command=self.dat_tour)
        self.nut_dat.pack(side="right")

        # Ưu tiên giữ vùng tổng tiền và nút ở đáy khi cửa sổ co nhỏ.
        khung_nut.pack_configure(side="bottom", before=khung_noi_dung)
        lbl_ghi_chu.pack_configure(side="bottom", before=khung_noi_dung)
        khung_tien.pack_configure(side="bottom", before=khung_noi_dung)
        self.after_idle(cap_nhat_khung)

    # Tạo phiếu tạm trong bộ nhớ để dùng chung nghiệp vụ tính tiền.
    def tao_phieu(self, ma_dat_cho):
        if not self.quan_ly_tai_khoan.kiem_tra_quyen(ROLE_USER):
            raise ValueError("Bạn không có quyền đặt tour.")
        khach_hang = self.quan_ly_tai_khoan.lay_khach_hang_hien_tai(self.quan_ly_tour)
        if khach_hang is None or khach_hang.ma_kh != self.khach_hang.ma_kh:
            raise ValueError("Thông tin khách hàng đã thay đổi. Vui lòng mở lại trang.")
        tour = self.quan_ly_tour.lay_tour_theo_ma(self.ma_tour)
        if tour is None:
            raise ValueError("Tour không còn tồn tại.")
        try:
            so_ve = int(self.entry_so_ve.get().strip())
        except ValueError:
            raise ValueError("Số lượng vé phải là số nguyên dương.")
        if so_ve <= 0:
            raise ValueError("Số lượng vé phải là số nguyên dương.")
        if not tour.kiem_tra_con_cho(so_ve):
            raise ValueError("Tour không còn đủ chỗ cho số vé đã nhập.")
        ds_dich_vu = []
        for dich_vu, bien_chon in self.ds_chon_dich_vu:
            if bien_chon.get():
                dv = self.quan_ly_tour.lay_dich_vu_theo_ma(dich_vu.ma_dv)
                if dv is None:
                    raise ValueError("Dịch vụ không còn tồn tại. Vui lòng mở lại trang.")
                ds_dich_vu.append(dv)
        return PhieuDatTour(ma_dat_cho, khach_hang, tour, so_ve, ds_dich_vu)

    def cap_nhat_tong_tien(self, event=None):
        if self.da_dat:
            return
        tour = self.quan_ly_tour.lay_tour_theo_ma(self.ma_tour)
        if tour is None:
            self.lbl_so_cho.config(text="Tour không còn tồn tại")
        else:
            so_cho = tour.so_cho_toi_da - tour.so_cho_da_dat
            self.lbl_so_cho.config(text=f"Số chỗ còn lại: {so_cho}")
        try:
            phieu = self.tao_phieu("TAM")
            self.lbl_tong_tien.config(text=self.dinh_dang_tien(phieu.tinh_tong_tien()))
        except ValueError:
            self.lbl_tong_tien.config(text="---")

    def tinh_tong_tien(self):
        try:
            phieu = self.tao_phieu("TAM")
            self.lbl_tong_tien.config(text=self.dinh_dang_tien(phieu.tinh_tong_tien()))
        except ValueError as loi:
            messagebox.showwarning("Cảnh báo", str(loi), parent=self)

    # Đề xuất mã PD01, PD02... và kiểm tra trùng với manager.
    def tao_ma_phieu(self):
        stt = 1
        ma_phieu = f"PD{stt:02d}"
        while self.quan_ly_tour.tim_phieu_dat(ma_phieu) is not None:
            stt += 1
            ma_phieu = f"PD{stt:02d}"
        return ma_phieu

    def dat_tour(self):
        if self.da_dat:
            return
        try:
            phieu = self.tao_phieu(self.tao_ma_phieu())
            tong_tien = self.dinh_dang_tien(phieu.tinh_tong_tien())
            self.lbl_tong_tien.config(text=tong_tien)
            if not messagebox.askyesno("Xác nhận đặt tour",
                                       f"Đặt {phieu.so_luong_ve} vé?\nTổng tiền dự kiến: {tong_tien}",
                                       parent=self):
                return
            # Manager chịu trách nhiệm lưu JSON. Không xác nhận/trừ chỗ ở đây.
            if not self.quan_ly_tour.them_phieu_dat(phieu):
                messagebox.showerror("Lỗi", "Không lưu được phiếu đặt tour.", parent=self)
                return
            self.da_dat = True
            self.nut_dat.config(state="disabled")
            self.nut_tinh.config(state="disabled")
            self.entry_so_ve.config(state="disabled")
            # Không cho thay đổi dịch vụ sau khi đã gửi phiếu.
            for check in self.ds_checkbutton:
                check.config(state="disabled")
            messagebox.showinfo("Thành công", f"Mã phiếu: {phieu.ma_dat_cho}\n"
                                f"Trạng thái: {phieu.trang_thai}\n"
                                "Vui lòng chờ Admin xác nhận.", parent=self)
        except ValueError as loi:
            messagebox.showwarning("Cảnh báo", str(loi), parent=self)

    def quay_lai(self):
        if self.quan_ly_tai_khoan.kiem_tra_quyen(ROLE_USER):
            if self.quan_ly_tour.lay_tour_theo_ma(self.ma_tour) is not None:
                self.chuyen_trang("chi_tiet_tour", self.ma_tour)
            else:
                self.chuyen_trang("user")
        else:
            self.chuyen_trang("auth")


# Chạy riêng để kiểm thử. Không chạy khi main.py import lớp giao diện.
if __name__ == "__main__":
    from controllers.tour_manager import QuanLyTour
    from models.tour import TourNoiDia
    from models.customer import KhachHang, DichVu
    from models.user import QuanLyTaiKhoan, TaiKhoan

    # Dùng JSON kiểm thử riêng, tuyệt đối không ghi data/data.json.
    ql_tour = QuanLyTour("data/test_booking_view.json")
    if ql_tour.lay_tour_theo_ma("ND01") is None:
        ql_tour.them_tour(TourNoiDia("ND01", "Đà Nẵng - Hội An - Bà Nà Hills",
                                    "Đà Nẵng", 3, "2026-12-20", 3200000, 25, 200000))
    if ql_tour.lay_khach_hang_theo_ma("KH01") is None:
        ql_tour.them_khach_hang(KhachHang("KH01", "Nguyễn Văn An", "0901234567", "an@example.com"))
    if ql_tour.lay_dich_vu_theo_ma("DV01") is None:
        ql_tour.them_dich_vu(DichVu("DV01", "Ăn uống", 150000))
    if ql_tour.lay_dich_vu_theo_ma("DV02") is None:
        ql_tour.them_dich_vu(DichVu("DV02", "Bảo hiểm du lịch", 100000))
    if ql_tour.lay_dich_vu_theo_ma("DV03") is None:
        ql_tour.them_dich_vu(DichVu("DV03", "Nâng cấp khách sạn", 500000))

    # Tài khoản giả lập chỉ tồn tại trong bộ nhớ, không ghi users.json.
    ql_tk = QuanLyTaiKhoan()
    ql_tk.tai_khoan_hien_tai = TaiKhoan("TK_TEST", "user_test", "demo123",
                                       "Nguyễn Văn An", ROLE_USER, "KH01")

    def chuyen_trang_mau(ten_trang, ma_tour=None):
        messagebox.showinfo("Chuyển trang thử", f"Trang: {ten_trang}\nMã tour: {ma_tour}", parent=root)

    root = tk.Tk()
    root.title("TRAVEL TOUR - Kiểm thử đặt tour")
    root.geometry("1200x700")
    root.resizable(True, True)
    giao_dien = GiaoDienDatTour(root, ql_tour, ql_tk, chuyen_trang_mau, "ND01")
    giao_dien.pack(fill="both", expand=True)
    root.mainloop()
