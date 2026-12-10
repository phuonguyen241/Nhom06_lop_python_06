# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 22:00:59 2026

@author: GBC
"""

from datetime import datetime
import os
import sys
import tkinter as tk
from tkinter import messagebox, ttk

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from controllers.tour_manager import QuanLyTour
from models.tour import TourQuocTe


def dinh_dang_ngay_hien_thi(ngay_val):
    if not ngay_val:
        return ""
    s = str(ngay_val).strip()
    for fmt_in in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, fmt_in).strftime("%d/%m/%Y")
        except ValueError:
            continue
    return s


class GiaoDienChiTietTour(tk.Frame):
    def __init__(self, parent, ql: QuanLyTour, chuyen_trang=None, ma_tour=None):
        super().__init__(parent, bg="#F1F5F9")
        self.ql = ql
        self.chuyen_trang = chuyen_trang
        self._map_tour = {}
        self._tao_giao_dien()
        self._nap_danh_sach_tour(ma_tour_mac_dinh=ma_tour)

    def _tao_giao_dien(self):
        khung_tieu_de = tk.Frame(self, bg="#F1F5F9")
        khung_tieu_de.pack(fill="x", padx=20, pady=(12, 6))

        tk.Label(
            khung_tieu_de,
            text="CHI TIẾT TOUR, TUYẾN ĐƯỜNG & LỊCH TRÌNH",
            font=("Arial", 20, "bold"),
            bg="#F1F5F9",
            fg="#12465B",
        ).pack(side="left")

        if callable(self.chuyen_trang):
            tk.Button(
                khung_tieu_de,
                text="Quay lại tìm kiếm",
                bg="#E2E8F0",
                fg="#334155",
                font=("Arial", 10, "bold"),
                relief="flat",
                padx=12,
                pady=5,
                command=lambda: self.chuyen_trang("tim_kiem_tour"),
            ).pack(side="right")

        khung_top = tk.Frame(self, bg="white", padx=14, pady=8)
        khung_top.pack(fill="x", padx=20, pady=4)

        tk.Label(khung_top, text="Chọn tour:", bg="white", fg="#334155", font=("Arial", 10, "bold")).pack(side="left", padx=(0, 8))
        self.cbo_tour = ttk.Combobox(khung_top, state="readonly", width=52, font=("Arial", 10))
        self.cbo_tour.pack(side="left", padx=4)
        self.cbo_tour.bind("<<ComboboxSelected>>", lambda e: self.hien_thi_chi_tiet())

        self.btn_dat_tour = tk.Button(
            khung_top,
            text="Đặt tour",
            bg="#12465B",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=16,
            pady=5,
            command=self.mo_dat_tour,
        )
        self.btn_dat_tour.pack(side="right", padx=4)

        self.khung_info = tk.LabelFrame(
            self, text="Thông tin tổng quan", font=("Arial", 11, "bold"), bg="white", fg="#12465B", padx=14, pady=8
        )
        self.khung_info.pack(fill="x", padx=20, pady=4)

        self.lbl_chi_tiet = tk.Label(
            self.khung_info,
            text="",
            justify="left",
            anchor="w",
            bg="white",
            fg="#334155",
            font=("Arial", 10),
        )
        self.lbl_chi_tiet.pack(fill="x")

        khung_canvas = tk.LabelFrame(
            self, text="Minh họa thứ tự hành trình (Canvas)", font=("Arial", 11, "bold"), bg="white", fg="#12465B", padx=10, pady=6
        )
        khung_canvas.pack(fill="x", padx=20, pady=4)

        self.canvas = tk.Canvas(khung_canvas, height=110, bg="#F8FAFC", highlightthickness=1, highlightbackground="#CBD5E1")
        self.canvas.pack(fill="x")

        tk.Label(
            self,
            text="Lịch trình chi tiết theo ngày",
            font=("Arial", 11, "bold"),
            bg="#F1F5F9",
            fg="#12465B",
        ).pack(anchor="w", padx=20, pady=(6, 2))

        cols = ("ngay", "tieu_de", "sang", "chieu", "toi")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=8)
        for col_id, text, w in [
            ("ngay", "Ngày", 70),
            ("tieu_de", "Tiêu đề", 230),
            ("sang", "Buổi sáng", 250),
            ("chieu", "Buổi chiều", 250),
            ("toi", "Buổi tối", 240),
        ]:
            self.tree.heading(col_id, text=text)
            self.tree.column(col_id, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=20, pady=(2, 14))

    def _nap_danh_sach_tour(self, ma_tour_mac_dinh=None):
        self._map_tour.clear()
        labels = []
        vi_tri_chon = 0
        for idx, t in enumerate(self.ql.lay_danh_sach()):
            label = f"{t.ma_tour} - {t.ten_tour}"
            labels.append(label)
            self._map_tour[label] = t.ma_tour
            if ma_tour_mac_dinh and t.ma_tour == ma_tour_mac_dinh:
                vi_tri_chon = idx
        self.cbo_tour["values"] = labels
        if labels:
            self.cbo_tour.current(vi_tri_chon)
            self.hien_thi_chi_tiet()

    def _ve_canvas_hanh_trinh(self, ds_lich_trinh):
        self.canvas.delete("all")
        if not ds_lich_trinh:
            self.canvas.create_text(20, 55, anchor="w", text="Tour chưa có lịch trình chi tiết để vẽ tuyến.", fill="#64748B", font=("Arial", 10, "italic"))
            return

        step_x = 210
        start_x = 85
        y_center = 48
        r = 18

        for idx, lt in enumerate(ds_lich_trinh):
            cx = start_x + idx * step_x
            if idx < len(ds_lich_trinh) - 1:
                nx = start_x + (idx + 1) * step_x
                self.canvas.create_line(cx + r, y_center, nx - r, y_center, fill="#29667B", width=3, arrow=tk.LAST)

            self.canvas.create_oval(cx - r, y_center - r, cx + r, y_center + r, fill="#12465B", outline="#0F2942", width=2)
            self.canvas.create_text(cx, y_center, text=f"N{lt.thu_tu_ngay}", fill="white", font=("Arial", 9, "bold"))

            nhan_ngan = lt.tieu_de if len(lt.tieu_de) <= 26 else lt.tieu_de[:24] + "..."
            self.canvas.create_text(cx, y_center + 32, text=nhan_ngan, fill="#334155", font=("Arial", 9))

        self.canvas.configure(scrollregion=(0, 0, max(900, start_x + len(ds_lich_trinh) * step_x + 40), 110))

    def hien_thi_chi_tiet(self):
        ma_tour = self._map_tour.get(self.cbo_tour.get())
        for item in self.tree.get_children():
            self.tree.delete(item)

        tour = self.ql.lay_tour_theo_ma(ma_tour) if ma_tour else None
        if not tour:
            self.lbl_chi_tiet.config(text="Không có dữ liệu tour.")
            self._ve_canvas_hanh_trinh([])
            return

        is_qt = isinstance(tour, TourQuocTe)
        loai_chu = "Quốc tế" if is_qt else "Nội địa"
        phu_thu_hoac_visa = tour.phi_visa if is_qt else tour.phu_thu
        so_cho_con_lai = tour.so_cho_toi_da - tour.so_cho_da_dat

        info_text = (
            f"Mã tour: {tour.ma_tour}   |   Tên tour: {tour.ten_tour}   |   Loại: {loai_chu}\n"
            f"Điểm đến: {tour.diem_den}   |   Số ngày: {tour.so_ngay}   |   "
            f"Ngày khởi hành: {dinh_dang_ngay_hien_thi(tour.ngay_khoi_hanh)}\n"
            f"Giá cơ bản: {tour.gia_co_ban:,.0f} VNĐ   |   "
            f"{'Phí visa' if is_qt else 'Phụ thu'}: {phu_thu_hoac_visa:,.0f} VNĐ   |   "
            f"Giá vé thực tế: {tour.tinh_gia_ve():,.0f} VNĐ   |   "
            f"Chỗ: {tour.so_cho_da_dat}/{tour.so_cho_toi_da} (Còn {so_cho_con_lai} chỗ)"
        )
        self.lbl_chi_tiet.config(text=info_text)
        self.btn_dat_tour.config(state="normal" if so_cho_con_lai > 0 else "disabled")

        ds_lt = self.ql.lay_lich_trinh(tour.ma_tour)
        self._ve_canvas_hanh_trinh(ds_lt)

        for lt in ds_lt:
            self.tree.insert(
                "",
                "end",
                values=(lt.thu_tu_ngay, lt.tieu_de, lt.buoi_sang, lt.buoi_chieu, lt.buoi_toi),
            )

    def mo_dat_tour(self):
        ma_tour = self._map_tour.get(self.cbo_tour.get())
        tour = self.ql.lay_tour_theo_ma(ma_tour) if ma_tour else None
        if not tour:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn tour trước khi đặt.")
            return

        if tour.so_cho_toi_da - tour.so_cho_da_dat <= 0:
            messagebox.showwarning("Hết chỗ", f"Tour {tour.ma_tour} hiện đã hết chỗ.")
            return

        # Đúng quy ước của Nhi: chuyen_trang("dat_tour", tour.ma_tour)
        if callable(self.chuyen_trang):
            self.chuyen_trang("dat_tour", tour.ma_tour)
            return

        # Chế độ chạy thử độc lập ngoài main.py
        from config import ROLE_USER
        from models.customer import KhachHang, DichVu
        from models.user import QuanLyTaiKhoan, TaiKhoan
        from views.booking_view import GiaoDienDatTour

        if self.ql.lay_khach_hang_theo_ma("KH01") is None:
            self.ql.them_khach_hang(KhachHang("KH01", "Nguyễn Văn An", "0901234567", "an@example.com"))
        if self.ql.lay_dich_vu_theo_ma("DV01") is None:
            self.ql.them_dich_vu(DichVu("DV01", "Ăn uống", 150000))

        ql_tk = QuanLyTaiKhoan()
        ql_tk.tai_khoan_hien_tai = TaiKhoan("TK_TEST", "user_test", "demo123", "Nguyễn Văn An", ROLE_USER, "KH01")

        win = tk.Toplevel(self)
        win.title(f"Đặt tour - {tour.ma_tour}")
        win.geometry("1150x700")

        def chuyen_trang_thu(ten_trang, ma=None):
            win.destroy()

        GiaoDienDatTour(win, self.ql, ql_tk, chuyen_trang_thu, tour.ma_tour).pack(fill="both", expand=True)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("TRAVEL TOUR - Chi tiết tour")
    root.geometry("1200x740")

    duong_dan_test = os.path.join(ROOT_DIR, "data", "test_tour_view.json")
    ql = QuanLyTour(duong_dan_test)

    view = GiaoDienChiTietTour(root, ql)
    view.pack(fill="both", expand=True)
    root.mainloop()