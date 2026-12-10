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
from widgets.tour_card import TourCard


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
    def __init__(self, parent, ql: QuanLyTour, chuyen_trang=None):
        super().__init__(parent, bg="#F1F5F9")
        self.ql = ql
        self.chuyen_trang = chuyen_trang
        self._tao_giao_dien()
        self.hien_thi_tat_ca()

    def _tao_giao_dien(self):
        tk.Label(
            self,
            text="TÌM KIẾM & KHÁM PHÁ TOUR",
            font=("Arial", 20, "bold"),
            bg="#F1F5F9",
            fg="#12465B",
        ).pack(anchor="w", padx=20, pady=(14, 6))

        khung_loc = tk.LabelFrame(
            self,
            text="Bộ lọc tìm kiếm",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#12465B",
            padx=14,
            pady=10,
        )
        khung_loc.pack(fill="x", padx=20, pady=6)

        tk.Label(khung_loc, text="Điểm đến:", bg="white", font=("Arial", 10)).grid(row=0, column=0, sticky="w", padx=4, pady=4)
        self.ent_diem_den = tk.Entry(khung_loc, width=20, font=("Arial", 10))
        self.ent_diem_den.grid(row=0, column=1, sticky="w", padx=6, pady=4)
        self.ent_diem_den.bind("<Return>", lambda e: self.tim_kiem())

        tk.Label(khung_loc, text="Giá tối đa (VNĐ):", bg="white", font=("Arial", 10)).grid(row=0, column=2, sticky="w", padx=(10, 4), pady=4)
        self.ent_gia_toi_da = tk.Entry(khung_loc, width=16, font=("Arial", 10))
        self.ent_gia_toi_da.grid(row=0, column=3, sticky="w", padx=6, pady=4)
        self.ent_gia_toi_da.bind("<Return>", lambda e: self.tim_kiem())

        self.var_loc_ngay = tk.BooleanVar(value=False)
        tk.Checkbutton(
            khung_loc,
            text="Lọc ngày KH:",
            variable=self.var_loc_ngay,
            bg="white",
            font=("Arial", 10),
        ).grid(row=0, column=4, sticky="w", padx=(10, 2), pady=4)

        if CO_DATE_ENTRY:
            self.ent_ngay_kh = DateEntry(khung_loc, font=("Arial", 10), date_pattern="dd/mm/yyyy", width=13)
        else:
            self.ent_ngay_kh = tk.Entry(khung_loc, width=15, font=("Arial", 10))
        self.ent_ngay_kh.grid(row=0, column=5, sticky="w", padx=4, pady=4)

        tk.Button(khung_loc, text="Tìm kiếm", bg="#12465B", fg="white", font=("Arial", 10, "bold"), relief="flat", padx=12, pady=5, command=self.tim_kiem).grid(row=0, column=6, padx=6)
        tk.Button(khung_loc, text="Tất cả", bg="#E2E8F0", fg="#334155", font=("Arial", 10, "bold"), relief="flat", padx=12, pady=5, command=self.hien_thi_tat_ca).grid(row=0, column=7, padx=4)

        self.lbl_ket_qua = tk.Label(self, text="", bg="#F1F5F9", fg="#29667B", font=("Arial", 10, "bold"))
        self.lbl_ket_qua.pack(anchor="w", padx=22, pady=(4, 2))

        # Khu vực hiển thị thẻ TourCard (cuộn dọc)
        khung_the_boc = tk.Frame(self, bg="#F1F5F9")
        khung_the_boc.pack(fill="both", expand=True, padx=20, pady=(4, 14))

        self.canvas_the = tk.Canvas(khung_the_boc, bg="#F1F5F9", highlightthickness=0)
        thanh_cuon = ttk.Scrollbar(khung_the_boc, orient="vertical", command=self.canvas_the.yview)
        self.canvas_the.configure(yscrollcommand=thanh_cuon.set)
        thanh_cuon.pack(side="right", fill="y")
        self.canvas_the.pack(side="left", fill="both", expand=True)

        self.khung_luoi_the = tk.Frame(self.canvas_the, bg="#F1F5F9")
        self._cua_so_the = self.canvas_the.create_window((0, 0), window=self.khung_luoi_the, anchor="nw")
        self.khung_luoi_the.bind("<Configure>", lambda e: self.canvas_the.configure(scrollregion=self.canvas_the.bbox("all")))
        self.canvas_the.bind("<Configure>", lambda e: self.canvas_the.itemconfigure(self._cua_so_the, width=e.width))

    def _xem_chi_tiet(self, ma_tour):
        if callable(self.chuyen_trang):
            self.chuyen_trang("chi_tiet_tour", ma_tour)
            return
        from views.tour_detail_view import GiaoDienChiTietTour
        win = tk.Toplevel(self)
        win.title(f"Chi tiết tour - {ma_tour}")
        win.geometry("1150x720")
        GiaoDienChiTietTour(win, self.ql, ma_tour=ma_tour).pack(fill="both", expand=True)

    def _do_du_lieu(self, ds_tour):
        for widget in self.khung_luoi_the.winfo_children():
            widget.destroy()

        self.lbl_ket_qua.config(text=f"Tìm thấy {len(ds_tour)} tour phù hợp.")
        if not ds_tour:
            tk.Label(
                self.khung_luoi_the,
                text="Không tìm thấy tour phù hợp với điều kiện lọc.",
                bg="#F1F5F9",
                fg="#334155",
                font=("Arial", 11, "italic"),
            ).pack(anchor="w", padx=6, pady=12)
            return

        so_cot = 3
        for c in range(so_cot):
            self.khung_luoi_the.columnconfigure(c, weight=1, uniform="tour_card")

        for idx, tour in enumerate(ds_tour):
            card = TourCard(self.khung_luoi_the, tour, self._xem_chi_tiet)
            card.grid(row=idx // so_cot, column=idx % so_cot, sticky="nsew", padx=8, pady=8)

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
    root.geometry("1200x720")

    duong_dan_test = os.path.join(ROOT_DIR, "data", "test_tour_view.json")
    ql = QuanLyTour(duong_dan_test)

    view = GiaoDienTimKiemTour(root, ql)
    view.pack(fill="both", expand=True)
    root.mainloop()