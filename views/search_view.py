# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 22:00:18 2026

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

try:
    from tkcalendar import DateEntry
    CO_DATE_ENTRY = True
except ImportError:
    CO_DATE_ENTRY = False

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


class GiaoDienTimKiemTour(tk.Frame):
    def __init__(self, parent, ql: QuanLyTour):
        super().__init__(parent, bg="#f4f7fa")
        self.ql = ql
        self._tao_giao_dien()
        self.hien_thi_tat_ca()

    def _tao_giao_dien(self):
        tk.Label(
            self,
            text="TÌM KIẾM & LỌC TOUR",
            font=("Segoe UI", 18, "bold"),
            bg="#f4f7fa",
            fg="#1e3a5f",
        ).pack(anchor="w", padx=20, pady=(14, 8))

        khung_loc = tk.LabelFrame(
            self, text="Bộ lọc tìm kiếm (theo QuanLyTour.tim_kiem)", font=("Segoe UI", 11, "bold"), bg="white", padx=14, pady=10
        )
        khung_loc.pack(fill="x", padx=20, pady=6)

        tk.Label(khung_loc, text="Điểm đến:", bg="white", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w", padx=4, pady=4)
        self.ent_diem_den = tk.Entry(khung_loc, width=20, font=("Segoe UI", 10))
        self.ent_diem_den.grid(row=0, column=1, sticky="w", padx=6, pady=4)
        self.ent_diem_den.bind("<Return>", lambda e: self.tim_kiem())

        tk.Label(khung_loc, text="Giá tối đa (VNĐ):", bg="white", font=("Segoe UI", 10)).grid(row=0, column=2, sticky="w", padx=(10, 4), pady=4)
        self.ent_gia_toi_da = tk.Entry(khung_loc, width=16, font=("Segoe UI", 10))
        self.ent_gia_toi_da.grid(row=0, column=3, sticky="w", padx=6, pady=4)
        self.ent_gia_toi_da.bind("<Return>", lambda e: self.tim_kiem())

        self.var_loc_ngay = tk.BooleanVar(value=False)
        tk.Checkbutton(
            khung_loc,
            text="Lọc ngày KH:",
            variable=self.var_loc_ngay,
            bg="white",
            font=("Segoe UI", 10),
        ).grid(row=0, column=4, sticky="w", padx=(10, 2), pady=4)

        if CO_DATE_ENTRY:
            self.ent_ngay_kh = DateEntry(khung_loc, font=("Segoe UI", 10), date_pattern="dd/mm/yyyy", width=13)
        else:
            self.ent_ngay_kh = tk.Entry(khung_loc, width=15, font=("Segoe UI", 10))
        self.ent_ngay_kh.grid(row=0, column=5, sticky="w", padx=4, pady=4)

        tk.Button(khung_loc, text="Tìm kiếm", bg="#16425b", fg="white", font=("Segoe UI", 10, "bold"), padx=12, pady=4, command=self.tim_kiem).grid(row=0, column=6, padx=6)
        tk.Button(khung_loc, text="Tất cả", bg="#dce3ea", fg="#1e3a5f", font=("Segoe UI", 10, "bold"), padx=12, pady=4, command=self.hien_thi_tat_ca).grid(row=0, column=7, padx=4)

        self.lbl_ket_qua = tk.Label(self, text="", bg="#f4f7fa", fg="#1e3a5f", font=("Segoe UI", 10, "italic"))
        self.lbl_ket_qua.pack(anchor="w", padx=22, pady=(4, 2))

        cols = ("ma", "ten", "loai", "diem_den", "so_ngay", "ngay_kh", "gia_ve", "cho")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=14)
        for col_id, text, w in [
            ("ma", "Mã tour", 90),
            ("ten", "Tên tour", 260),
            ("loai", "Loại", 100),
            ("diem_den", "Điểm đến", 130),
            ("so_ngay", "Số ngày", 80),
            ("ngay_kh", "Ngày KH", 110),
            ("gia_ve", "Giá vé", 140),
            ("cho", "Chỗ", 90),
        ]:
            self.tree.heading(col_id, text=text)
            self.tree.column(col_id, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=20, pady=(4, 16))

    def _do_du_lieu(self, ds_tour):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for tour in ds_tour:
            is_qt = isinstance(tour, TourQuocTe)
            loai_chu = "Quốc tế" if is_qt else "Nội địa"
            self.tree.insert(
                "",
                "end",
                values=(
                    tour.ma_tour,
                    tour.ten_tour,
                    loai_chu,
                    tour.diem_den,
                    tour.so_ngay,
                    dinh_dang_ngay_hien_thi(tour.ngay_khoi_hanh),
                    f"{tour.tinh_gia_ve():,.0f} VNĐ",
                    f"{tour.so_cho_da_dat}/{tour.so_cho_toi_da}",
                ),
            )
        self.lbl_ket_qua.config(text=f"Tìm thấy {len(ds_tour)} tour phù hợp.")

    def tim_kiem(self):
        diem_den = self.ent_diem_den.get().strip() or None
        gia_str = self.ent_gia_toi_da.get().strip()

        ngay_kh = None
        if self.var_loc_ngay.get():
            if CO_DATE_ENTRY:
                ngay_kh = self.ent_ngay_kh.get_date().strftime("%Y-%m-%d")
            else:
                ngay_kh = self.ent_ngay_kh.get().strip() or None

        gia_toi_da = None
        if gia_str:
            try:
                gia_toi_da = float(gia_str)
            except ValueError:
                messagebox.showwarning("Cảnh báo", "Giá tối đa phải là số.")
                return

        if ngay_kh:
            try:
                self.ql.chuan_hoa_ngay(ngay_kh)
            except ValueError:
                messagebox.showwarning("Cảnh báo", "Ngày khởi hành không hợp lệ.")
                return

        ket_qua = self.ql.tim_kiem(diem_den=diem_den, gia_toi_da=gia_toi_da, ngay_khoi_hanh=ngay_kh)
        self._do_du_lieu(ket_qua)

    def hien_thi_tat_ca(self):
        self.ent_diem_den.delete(0, tk.END)
        self.ent_gia_toi_da.delete(0, tk.END)
        self.var_loc_ngay.set(False)
        self._do_du_lieu(self.ql.lay_danh_sach())


if __name__ == "__main__":
    root = tk.Tk()
    root.title("TRAVEL TOUR - Tìm kiếm tour")
    root.geometry("1200x700")

    duong_dan_test = os.path.join(ROOT_DIR, "data", "test_tour_view.json")
    ql = QuanLyTour(duong_dan_test)

    view = GiaoDienTimKiemTour(root, ql)
    view.pack(fill="both", expand=True)
    root.mainloop()