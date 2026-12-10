# -*- coding: utf-8 -*-
# Đỗ Yến Nhi - Nhóm 06
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from config import ROLE_USER, STATUS_PENDING, STATUS_CONFIRMED, STATUS_CANCELLED

MAU_CHU_DAO = "#12465B"
MAU_PHU = "#29667B"
MAU_NEN = "#F1F5F9"
MAU_TRANG = "#FFFFFF"
MAU_CHU = "#334155"
MAU_HUY = "#DC2626"
MAU_LAM_MOI = "#E2E8F0"

class GiaoDienQuanLyPhieu(tk.Frame):
    def __init__(self, parent, quan_ly_tour, quan_ly_tai_khoan):
        super().__init__(parent, bg=MAU_NEN)
        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan

        tk.Label(self, text="QUẢN LÝ PHIẾU ĐẶT TOUR", font=("Arial", 22, "bold"),
                 bg=MAU_NEN, fg=MAU_CHU_DAO).pack(anchor="w", padx=20, pady=(16, 6))
        self.lbl_thong_tin = tk.Label(self, text="", font=("Arial", 11), bg=MAU_NEN,
                                      fg=MAU_CHU, anchor="w")
        self.lbl_thong_tin.pack(fill="x", padx=20, pady=(0, 10))
        # Lọc trạng thái phiếu, không thay đổi dữ liệu trong manager.
        khung_loc = tk.Frame(self, bg=MAU_NEN)
        khung_loc.pack(fill="x", padx=20, pady=(0, 10))
        tk.Label(khung_loc, text="Trạng thái:", bg=MAU_NEN, fg=MAU_CHU,
                 font=("Arial", 11)).pack(side="left")
        self.cbo_trang_thai = ttk.Combobox(khung_loc, state="readonly", width=20,
            font=("Arial", 11), values=["Tất cả", STATUS_PENDING, STATUS_CONFIRMED, STATUS_CANCELLED])
        self.cbo_trang_thai.current(0)
        self.cbo_trang_thai.pack(side="left", padx=8)
        self.cbo_trang_thai.bind("<<ComboboxSelected>>", self.lam_moi)
        # Treeview và thanh cuộn ngang/dọc.
        khung_bang = tk.Frame(self, bg=MAU_TRANG)
        khung_bang.pack(fill="both", expand=True, padx=20, pady=(0, 10))
        cot = ("ma", "khach", "tour", "ngay", "ve", "tien", "trang_thai")
        self.bang = ttk.Treeview(khung_bang, columns=cot, show="headings", selectmode="browse")
        tieu_de = ("Mã phiếu", "Khách hàng", "Tour", "Ngày đặt", "Số vé", "Tổng tiền (đ)", "Trạng thái")
        do_rong = (85, 125, 210, 100, 65, 125, 125)
        for i in range(len(cot)):
            self.bang.heading(cot[i], text=tieu_de[i])
            self.bang.column(cot[i], width=do_rong[i], minwidth=60, anchor="center")
        thanh_doc = ttk.Scrollbar(khung_bang, orient="vertical", command=self.bang.yview)
        thanh_ngang = ttk.Scrollbar(khung_bang, orient="horizontal", command=self.bang.xview)
        self.bang.configure(yscrollcommand=thanh_doc.set, xscrollcommand=thanh_ngang.set)
        khung_bang.rowconfigure(0, weight=1)
        khung_bang.columnconfigure(0, weight=1)
        self.bang.grid(row=0, column=0, sticky="nsew")
        thanh_doc.grid(row=0, column=1, sticky="ns")
        thanh_ngang.grid(row=1, column=0, sticky="ew")
        self.bang.bind("<Double-1>", self.xem_chi_tiet)
        self.bang.tag_configure("huy", foreground=MAU_HUY)
        self.bang.tag_configure("xac_nhan", foreground="#166534")

        khung_nut = tk.Frame(self, bg=MAU_NEN)
        khung_nut.pack(fill="x", padx=20, pady=(0, 15))
        self.tao_nut(khung_nut, "Xem chi tiết", MAU_PHU, self.xem_chi_tiet)
        self.tao_nut(khung_nut, "Xác nhận phiếu", MAU_CHU_DAO, self.xac_nhan_phieu)
        self.tao_nut(khung_nut, "Hủy phiếu", MAU_HUY, self.huy_phieu)
        self.tao_nut(khung_nut, "Làm mới", MAU_LAM_MOI, self.lam_moi, MAU_CHU)
        self.lam_moi()

    def tao_nut(self, parent, ten, mau, ham, mau_chu="white"):
        tk.Button(parent, text=ten, bg=mau, fg=mau_chu, relief="flat",
                  font=("Arial", 11, "bold"), width=15, pady=7,
                  command=ham).pack(side="left", padx=(0, 8))

    def dinh_dang_tien(self, tien):
        return f"{tien:,.0f}".replace(",", ".")

    def dinh_dang_ngay(self, ngay):
        try:
            return datetime.strptime(ngay, "%Y-%m-%d").strftime("%d/%m/%Y")
        except ValueError:
            return ngay

    # Kiểm tra quyền ở cả lúc hiển thị và lúc xử lý nút.
    def co_quyen(self):
        return self.quan_ly_tai_khoan.la_admin()

    def lam_moi(self, event=None):
        for dong in self.bang.get_children():
            self.bang.delete(dong)
        if not self.co_quyen():
            self.lbl_thong_tin.config(text="Bạn không có quyền truy cập màn hình này.")
            return
        ds_phieu = self.quan_ly_tour.lay_ds_phieu_dat()
        trang_thai = self.cbo_trang_thai.get()
        dem = 0
        for phieu in ds_phieu:
            if not self.quan_ly_tai_khoan.kiem_tra_quyen_phieu_dat(phieu):
                continue
            if trang_thai != "Tất cả" and phieu.trang_thai != trang_thai:
                continue
            try:
                tien = self.dinh_dang_tien(phieu.tinh_tong_tien())
                if phieu.tong_tien is None:
                    tien += " (*)"
            except ValueError:
                tien = "Không hợp lệ"
            tag = ""
            if phieu.trang_thai == STATUS_CANCELLED:
                tag = "huy"
            elif phieu.trang_thai == STATUS_CONFIRMED:
                tag = "xac_nhan"
            self.bang.insert("", "end", iid=phieu.ma_dat_cho, values=(
                phieu.ma_dat_cho, phieu.khach_hang.ho_ten,
                phieu.tour.ma_tour + " - " + phieu.tour.ten_tour,
                self.dinh_dang_ngay(phieu.ngay_dat), phieu.so_luong_ve,
                tien, phieu.trang_thai), tags=(tag,))
            dem += 1
        doanh_thu = self.dinh_dang_tien(self.quan_ly_tour.thong_ke_doanh_thu())
        ty_le = self.quan_ly_tour.thong_ke_ty_le_lap_day()
        self.lbl_thong_tin.config(text=f"Đang hiển thị: {dem} phiếu | Doanh thu toàn hệ thống: {doanh_thu} đ | Lấp đầy: {ty_le:.1f}%\n(*) Tiền dự kiến, chưa chốt.")

    def lay_phieu_dang_chon(self):
        if not self.co_quyen():
            messagebox.showwarning("Cảnh báo", "Bạn không có quyền thực hiện thao tác.", parent=self)
            return None
        dong = self.bang.selection()
        if not dong:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn một phiếu đặt.", parent=self)
            return None
        phieu = self.quan_ly_tour.tim_phieu_dat(dong[0])
        if phieu is None or not self.quan_ly_tai_khoan.kiem_tra_quyen_phieu_dat(phieu):
            messagebox.showwarning("Cảnh báo", "Không tìm thấy phiếu hoặc bạn không có quyền.", parent=self)
            self.lam_moi()
            return None
        return phieu

    def xem_chi_tiet(self, event=None):
        phieu = self.lay_phieu_dang_chon()
        if phieu is None:
            return
        try:
            tien = self.dinh_dang_tien(phieu.tinh_tong_tien())
        except ValueError as loi:
            messagebox.showerror("Lỗi", str(loi), parent=self)
            return
        ds_dv = []
        for dv in phieu.ds_dich_vu:
            ds_dv.append(dv.ten_dv)
        dich_vu = ", ".join(ds_dv) if ds_dv else "Không chọn dịch vụ"
        loai_tien = "Tổng tiền đã chốt" if phieu.tong_tien is not None else "Tổng tiền dự kiến"
        noi_dung = (f"Mã phiếu: {phieu.ma_dat_cho}\n"
                    f"Khách hàng: {phieu.khach_hang.ho_ten} ({phieu.khach_hang.ma_kh})\n"
                    f"Tour: {phieu.tour.ma_tour} - {phieu.tour.ten_tour}\n"
                    f"Ngày khởi hành: {self.dinh_dang_ngay(phieu.tour.ngay_khoi_hanh)}\n"
                    f"Ngày đặt: {self.dinh_dang_ngay(phieu.ngay_dat)}\n"
                    f"Số vé: {phieu.so_luong_ve}\n"
                    f"Dịch vụ: {dich_vu}\n"
                    f"{loai_tien}: {tien} đ\n"
                    f"Trạng thái: {phieu.trang_thai}")
        messagebox.showinfo("Chi tiết phiếu đặt", noi_dung, parent=self)

    def huy_phieu(self):
        phieu = self.lay_phieu_dang_chon()
        if phieu is None:
            return
        if phieu.trang_thai == STATUS_CANCELLED:
            messagebox.showwarning("Cảnh báo", "Phiếu này đã bị hủy.", parent=self)
            return
        if not messagebox.askyesno("Xác nhận hủy", f"Bạn có muốn hủy phiếu {phieu.ma_dat_cho}?", parent=self):
            return
        if not self.co_quyen() or not self.quan_ly_tai_khoan.kiem_tra_quyen_phieu_dat(phieu):
            messagebox.showwarning("Cảnh báo", "Bạn không có quyền hủy phiếu.", parent=self)
            return
        if self.quan_ly_tour.huy_phieu_dat(phieu.ma_dat_cho):
            self.lam_moi()
            messagebox.showinfo("Thành công", "Đã hủy phiếu đặt tour.", parent=self)
        else:
            messagebox.showerror("Lỗi", "Không thể hủy hoặc lưu phiếu đặt.", parent=self)

    def xac_nhan_phieu(self):
        phieu = self.lay_phieu_dang_chon()
        if phieu is None:
            return
        if phieu.trang_thai != STATUS_PENDING:
            messagebox.showwarning("Cảnh báo", "Chỉ xác nhận phiếu đang chờ xác nhận.", parent=self)
            return
        if not phieu.tour.kiem_tra_con_cho(phieu.so_luong_ve):
            messagebox.showwarning("Cảnh báo", "Tour không còn đủ chỗ.", parent=self)
            return
        if not messagebox.askyesno("Xác nhận phiếu", f"Xác nhận phiếu {phieu.ma_dat_cho}?", parent=self):
            return
        if not self.co_quyen():
            messagebox.showwarning("Cảnh báo", "Bạn không có quyền xác nhận.", parent=self)
            return
        # Manager tự kiểm tra số chỗ, chốt tiền và lưu JSON.
        if self.quan_ly_tour.xac_nhan_phieu_dat(phieu.ma_dat_cho):
            self.lam_moi()
            messagebox.showinfo("Thành công", "Đã xác nhận phiếu đặt tour.", parent=self)
        else:
            messagebox.showerror("Lỗi", "Không thể xác nhận hoặc lưu phiếu đặt.", parent=self)


# Chỉ chạy khi kiểm thử độc lập, không chạy khi main.py import.
if __name__ == "__main__":
    from controllers.tour_manager import QuanLyTour
    from models.tour import TourNoiDia
    from models.customer import KhachHang, DichVu
    from models.booking import PhieuDatTour
    from models.user import QuanLyTaiKhoan, TaiKhoan
    from config import ROLE_ADMIN

    ql_tour = QuanLyTour("data/test_booking_manager_view.json")
    if ql_tour.lay_tour_theo_ma("ND01") is None:
        ql_tour.them_tour(TourNoiDia("ND01", "Đà Nẵng - Hội An", "Đà Nẵng", 3, "2026-12-20", 3200000, 5, 200000))
    if ql_tour.lay_khach_hang_theo_ma("KH01") is None:
        ql_tour.them_khach_hang(KhachHang("KH01", "Nguyễn Văn An", "0901234567", "an@example.com"))
    if ql_tour.lay_khach_hang_theo_ma("KH02") is None:
        ql_tour.them_khach_hang(KhachHang("KH02", "Trần Thị Bình", "0912345678", "binh@example.com"))
    if ql_tour.lay_dich_vu_theo_ma("DV01") is None:
        ql_tour.them_dich_vu(DichVu("DV01", "Ăn uống", 150000))
    tour = ql_tour.lay_tour_theo_ma("ND01")
    kh1 = ql_tour.lay_khach_hang_theo_ma("KH01")
    kh2 = ql_tour.lay_khach_hang_theo_ma("KH02")
    dv = ql_tour.lay_dich_vu_theo_ma("DV01")
    if ql_tour.tim_phieu_dat("PD01") is None:
        ql_tour.them_phieu_dat(PhieuDatTour("PD01", kh1, tour, 2, [dv]))
    if ql_tour.tim_phieu_dat("PD02") is None:
        if ql_tour.them_phieu_dat(PhieuDatTour("PD02", kh2, tour, 1, [])):
            ql_tour.xac_nhan_phieu_dat("PD02")
    if ql_tour.tim_phieu_dat("PD03") is None:
        if ql_tour.them_phieu_dat(PhieuDatTour("PD03", kh1, tour, 1, [])):
            ql_tour.huy_phieu_dat("PD03")
    if ql_tour.tim_phieu_dat("PD04") is None:
        ql_tour.them_phieu_dat(PhieuDatTour("PD04", kh1, tour, 1, []))
    if ql_tour.tim_phieu_dat("PD05") is None:
        if ql_tour.them_phieu_dat(PhieuDatTour("PD05", kh1, tour, 1, [])):
            ql_tour.xac_nhan_phieu_dat("PD05")
    if ql_tour.tim_phieu_dat("PD06") is None:
        ql_tour.them_phieu_dat(PhieuDatTour("PD06", kh2, tour, 5, []))

    ql_tk = QuanLyTaiKhoan()
    user1 = TaiKhoan("TK_TEST1", "test1", "demo123", kh1.ho_ten, ROLE_USER, "KH01")
    user2 = TaiKhoan("TK_TEST2", "test2", "demo123", kh2.ho_ten, ROLE_USER, "KH02")
    admin_mau = TaiKhoan("TK_TEST3", "admin_test", "demo123", "Admin thử", ROLE_ADMIN)
    ql_tk.tai_khoan_hien_tai = admin_mau
    root = tk.Tk()
    root.title("TRAVEL TOUR - Kiểm thử quản lý phiếu đặt tour")
    root.geometry("970x650")
    root.resizable(True, True)
    # Các nút đổi tài khoản chỉ dành cho kiểm thử, không thuộc giao diện chính.
    khung_test = tk.Frame(root, bg=MAU_LAM_MOI)
    khung_test.pack(fill="x")
    giao_dien = GiaoDienQuanLyPhieu(root, ql_tour, ql_tk)
    giao_dien.pack(fill="both", expand=True)

    def doi_tai_khoan(tai_khoan):
        ql_tk.tai_khoan_hien_tai = tai_khoan
        giao_dien.lam_moi()

    tk.Label(khung_test, text="Kiểm thử quyền:", bg=MAU_LAM_MOI).pack(side="left", padx=5)
    tk.Button(khung_test, text="KH01", command=lambda: doi_tai_khoan(user1)).pack(side="left", padx=3)
    tk.Button(khung_test, text="KH02", command=lambda: doi_tai_khoan(user2)).pack(side="left", padx=3)
    tk.Button(khung_test, text="Admin", command=lambda: doi_tai_khoan(admin_mau)).pack(side="left", padx=3)
    tk.Button(khung_test, text="Đăng xuất", command=lambda: doi_tai_khoan(None)).pack(side="left", padx=3)
    root.mainloop()
