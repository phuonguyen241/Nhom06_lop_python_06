# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 21:56:24 2026

@author: GBC
"""

# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 21:56:24 2026

@author: GBC
"""

import os
import sys
import tkinter as tk
from tkinter import messagebox, ttk

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from controllers.tour_manager import QuanLyTour
from models.booking import LichTrinhNgay


class GiaoDienLichTrinh(tk.Frame):
    def __init__(self, parent, ql: QuanLyTour):
        super().__init__(parent, bg="#f4f7fa")
        self.ql = ql
        self._map_tour = {}
        self._tao_giao_dien()
        self._tai_danh_sach_tour()

    def _tao_giao_dien(self):
        tk.Label(
            self,
            text="QUẢN LÝ LỊCH TRÌNH TOUR",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f7fa",
            fg="#1e3a5f",
        ).pack(anchor="w", padx=16, pady=(8, 4))

        khung_chon = tk.LabelFrame(
            self,
            text="Chọn tour & Lịch trình theo ngày",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            padx=12,
            pady=6,
        )
        khung_chon.pack(fill="x", padx=16, pady=4)
        khung_chon.columnconfigure(1, weight=1)

        tk.Label(khung_chon, text="Tour:", bg="white", font=("Segoe UI", 10)).grid(
            row=0, column=0, sticky="w", padx=4, pady=3
        )
        self.cbo_tour = ttk.Combobox(khung_chon, state="readonly", width=42, font=("Segoe UI", 10))
        self.cbo_tour.grid(row=0, column=1, sticky="ew", padx=6, pady=3)
        self.cbo_tour.bind("<<ComboboxSelected>>", lambda e: self.tai_lich_trinh())

        tk.Label(khung_chon, text="Ngày thứ:", bg="white", font=("Segoe UI", 10)).grid(
            row=0, column=2, sticky="w", padx=(12, 4), pady=3
        )
        self.ent_ngay = tk.Entry(khung_chon, width=8, font=("Segoe UI", 10))
        self.ent_ngay.grid(row=0, column=3, sticky="w", padx=4, pady=3)

        tk.Label(khung_chon, text="Tiêu đề:", bg="white", font=("Segoe UI", 10)).grid(
            row=1, column=0, sticky="w", padx=4, pady=3
        )
        self.ent_tieu_de = tk.Entry(khung_chon, font=("Segoe UI", 10))
        self.ent_tieu_de.grid(row=1, column=1, columnspan=3, sticky="ew", padx=6, pady=3)

        tk.Label(khung_chon, text="Buổi sáng:", bg="white", font=("Segoe UI", 10)).grid(
            row=2, column=0, sticky="w", padx=4, pady=3
        )
        self.ent_sang = tk.Entry(khung_chon, font=("Segoe UI", 10))
        self.ent_sang.grid(row=2, column=1, columnspan=3, sticky="ew", padx=6, pady=3)

        tk.Label(khung_chon, text="Buổi chiều:", bg="white", font=("Segoe UI", 10)).grid(
            row=3, column=0, sticky="w", padx=4, pady=3
        )
        self.ent_chieu = tk.Entry(khung_chon, font=("Segoe UI", 10))
        self.ent_chieu.grid(row=3, column=1, columnspan=3, sticky="ew", padx=6, pady=3)

        tk.Label(khung_chon, text="Buổi tối:", bg="white", font=("Segoe UI", 10)).grid(
            row=4, column=0, sticky="w", padx=4, pady=3
        )
        self.ent_toi = tk.Entry(khung_chon, font=("Segoe UI", 10))
        self.ent_toi.grid(row=4, column=1, columnspan=3, sticky="ew", padx=6, pady=3)

        khung_btn = tk.Frame(self, bg="#f4f7fa")
        khung_btn.pack(fill="x", padx=16, pady=6)

        tk.Button(
            khung_btn,
            text="Thêm ngày",
            bg="#16425b",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=4,
            command=self.them_lich,
        ).pack(side="left", padx=4)
        tk.Button(
            khung_btn,
            text="Sửa ngày",
            bg="#2f6690",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=4,
            command=self.sua_lich,
        ).pack(side="left", padx=4)
        tk.Button(
            khung_btn,
            text="Xóa ngày",
            bg="#c1121f",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=4,
            command=self.xoa_lich,
        ).pack(side="left", padx=4)
        tk.Button(
            khung_btn,
            text="Làm mới",
            bg="#dce3ea",
            fg="#1e3a5f",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=4,
            command=self.lam_moi_form,
        ).pack(side="left", padx=4)

        khung_bang = tk.Frame(self, bg="white")
        khung_bang.pack(fill="both", expand=True, padx=16, pady=(2, 10))
        khung_bang.rowconfigure(0, weight=1)
        khung_bang.columnconfigure(0, weight=1)

        cols = ("ngay", "tieu_de", "sang", "chieu", "toi")
        self.tree = ttk.Treeview(khung_bang, columns=cols, show="headings", height=7)
        for col_id, text, w in [
            ("ngay", "Ngày", 48),
            ("tieu_de", "Tiêu đề", 150),
            ("sang", "Buổi sáng", 170),
            ("chieu", "Buổi chiều", 170),
            ("toi", "Buổi tối", 170),
        ]:
            self.tree.heading(col_id, text=text)
            self.tree.column(col_id, width=w, minwidth=48, anchor="w", stretch=True)

        sb_y = ttk.Scrollbar(khung_bang, orient="vertical", command=self.tree.yview)
        sb_x = ttk.Scrollbar(khung_bang, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=sb_y.set, xscrollcommand=sb_x.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        sb_y.grid(row=0, column=1, sticky="ns")
        sb_x.grid(row=1, column=0, sticky="ew")
        self.tree.bind("<<TreeviewSelect>>", self._chon_dong)

    def _tai_danh_sach_tour(self):
        self._map_tour.clear()
        labels = []
        for t in self.ql.lay_danh_sach():
            label = f"{t.ma_tour} - {t.ten_tour} (Tối đa {t.so_ngay} ngày)"
            labels.append(label)
            self._map_tour[label] = t.ma_tour
        self.cbo_tour["values"] = labels
        if labels:
            self.cbo_tour.current(0)
            self.tai_lich_trinh()

    def _ma_tour_hien_tai(self):
        return self._map_tour.get(self.cbo_tour.get())

    def tai_lich_trinh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        ma_tour = self._ma_tour_hien_tai()
        if not ma_tour:
            return
        for lt in self.ql.lay_lich_trinh(ma_tour):
            self.tree.insert(
                "",
                "end",
                values=(lt.thu_tu_ngay, lt.tieu_de, lt.buoi_sang, lt.buoi_chieu, lt.buoi_toi),
            )

    def _chon_dong(self, event=None):
        sel = self.tree.selection()
        if not sel:
            return
        vals = self.tree.item(sel[0], "values")
        for ent, val in zip(
            (self.ent_ngay, self.ent_tieu_de, self.ent_sang, self.ent_chieu, self.ent_toi),
            vals,
        ):
            ent.delete(0, tk.END)
            ent.insert(0, val)

    def _doc_form(self):
        ngay_str = self.ent_ngay.get().strip()
        if not ngay_str.isdigit() or int(ngay_str) <= 0:
            messagebox.showwarning("Cảnh báo", "Ngày thứ phải là số nguyên lớn hơn 0.")
            return None
        return (
            int(ngay_str),
            self.ent_tieu_de.get().strip(),
            self.ent_sang.get().strip(),
            self.ent_chieu.get().strip(),
            self.ent_toi.get().strip(),
        )

    def them_lich(self):
        ma_tour = self._ma_tour_hien_tai()
        du_lieu = self._doc_form()
        if not ma_tour or not du_lieu:
            return
        ngay, tieu_de, sang, chieu, toi = du_lieu
        try:
            lt_moi = LichTrinhNgay(ngay, tieu_de, sang, chieu, toi)
        except ValueError as e:
            messagebox.showwarning("Cảnh báo", str(e))
            return

        if self.ql.them_lich_trinh(ma_tour, lt_moi):
            self.tai_lich_trinh()
            messagebox.showinfo("Thành công", "Đã thêm lịch trình và lưu JSON.")
        else:
            messagebox.showwarning(
                "Cảnh báo",
                "Không thể thêm lịch trình (trùng ngày hoặc vượt quá số ngày của tour).",
            )

    def sua_lich(self):
        ma_tour = self._ma_tour_hien_tai()
        du_lieu = self._doc_form()
        if not ma_tour or not du_lieu:
            return
        ngay, tieu_de, sang, chieu, toi = du_lieu
        if self.ql.sua_lich_trinh(
            ma_tour,
            ngay,
            tieu_de=tieu_de,
            buoi_sang=sang,
            buoi_chieu=chieu,
            buoi_toi=toi,
        ):
            self.tai_lich_trinh()
            messagebox.showinfo("Thành công", "Đã cập nhật lịch trình và lưu JSON.")
        else:
            messagebox.showwarning(
                "Cảnh báo",
                "Không thể sửa lịch trình (ngày không tồn tại hoặc tiêu đề trống).",
            )

    def xoa_lich(self):
        ma_tour = self._ma_tour_hien_tai()
        ngay_str = self.ent_ngay.get().strip()
        if not ma_tour or not ngay_str.isdigit():
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn hoặc nhập ngày thứ cần xóa.")
            return
        ngay_num = int(ngay_str)
        if not messagebox.askyesno("Xác nhận", f"Xóa lịch trình ngày {ngay_num} của tour {ma_tour}?"):
            return
        if self.ql.xoa_lich_trinh(ma_tour, ngay_num):
            self.tai_lich_trinh()
            self.lam_moi_form()
            messagebox.showinfo("Thành công", "Đã xóa lịch trình và lưu JSON.")
        else:
            messagebox.showwarning("Cảnh báo", "Không tìm thấy ngày lịch trình cần xóa.")

    def lam_moi_form(self):
        for ent in (self.ent_ngay, self.ent_tieu_de, self.ent_sang, self.ent_chieu, self.ent_toi):
            ent.delete(0, tk.END)
        self.tree.selection_remove(self.tree.selection())


if __name__ == "__main__":
    root = tk.Tk()
    root.title("TRAVEL TOUR - Quản lý lịch trình")
    root.geometry("1200x700")

    duong_dan_test = os.path.join(ROOT_DIR, "data", "test_tour_view.json")
    ql = QuanLyTour(duong_dan_test)

    view = GiaoDienLichTrinh(root, ql)
    view.pack(fill="both", expand=True)
    root.mainloop()