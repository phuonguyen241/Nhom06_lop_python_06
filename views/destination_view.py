# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 21:57:19 2026

@author: GBC
"""

import os
import random
import sys
import tkinter as tk
from tkinter import messagebox, ttk

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from controllers.tour_manager import QuanLyTour
from utils.api_helper import lay_du_lieu_diem_den
from utils.file_helper import doc_json, luu_json


class GiaoDienDiemDen(tk.Frame):
    def __init__(self, parent, ql: QuanLyTour):
        super().__init__(parent, bg="#f4f7fa")
        self.ql = ql
        self._tao_giao_dien()
        self.lam_moi_diem_den()

    def _tao_giao_dien(self):
        tk.Label(
            self,
            text="TRA CỨU, GỢI Ý & ĐỒNG BỘ ĐIỂM ĐẾN",
            font=("Segoe UI", 18, "bold"),
            bg="#f4f7fa",
            fg="#1e3a5f",
        ).pack(anchor="w", padx=20, pady=(14, 8))

        khung_form = tk.LabelFrame(
            self, text="Thông tin điểm đến", font=("Segoe UI", 11, "bold"), bg="white", padx=14, pady=10
        )
        khung_form.pack(fill="x", padx=20, pady=6)

        tk.Label(khung_form, text="Từ khóa:", bg="white", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w", padx=4, pady=4)
        self.ent_tu_khoa = tk.Entry(khung_form, width=28, font=("Segoe UI", 10))
        self.ent_tu_khoa.grid(row=0, column=1, sticky="w", padx=6, pady=4)
        self.ent_tu_khoa.bind("<Return>", lambda e: self.tra_cuu_api())

        tk.Label(khung_form, text="Tên địa điểm:", bg="white", font=("Segoe UI", 10)).grid(row=0, column=2, sticky="w", padx=(14, 4), pady=4)
        self.ent_ten = tk.Entry(khung_form, width=32, font=("Segoe UI", 10))
        self.ent_ten.grid(row=0, column=3, sticky="w", padx=6, pady=4)

        tk.Label(khung_form, text="Địa chỉ:", bg="white", font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w", padx=4, pady=4)
        self.ent_dia_chi = tk.Entry(khung_form, width=28, font=("Segoe UI", 10))
        self.ent_dia_chi.grid(row=1, column=1, sticky="w", padx=6, pady=4)

        tk.Label(khung_form, text="Tọa độ (lat, lon):", bg="white", font=("Segoe UI", 10)).grid(row=1, column=2, sticky="w", padx=(14, 4), pady=4)
        self.ent_toa_do = tk.Entry(khung_form, width=32, font=("Segoe UI", 10))
        self.ent_toa_do.grid(row=1, column=3, sticky="w", padx=6, pady=4)

        khung_btn = tk.Frame(self, bg="#f4f7fa")
        khung_btn.pack(fill="x", padx=20, pady=8)

        tk.Button(khung_btn, text="Tra cứu API", bg="#0f766e", fg="white", font=("Segoe UI", 10, "bold"), padx=12, pady=5, command=self.tra_cuu_api).pack(side="left", padx=4)
        tk.Button(khung_btn, text="Lưu điểm đến", bg="#16425b", fg="white", font=("Segoe UI", 10, "bold"), padx=12, pady=5, command=self.luu_diem_den).pack(side="left", padx=4)
        tk.Button(khung_btn, text="Gợi ý ngẫu nhiên", bg="#2f6690", fg="white", font=("Segoe UI", 10, "bold"), padx=12, pady=5, command=self.goi_y_ngau_nhien).pack(side="left", padx=4)
        tk.Button(khung_btn, text="Làm mới điểm đến", bg="#3a7ca5", fg="white", font=("Segoe UI", 10, "bold"), padx=12, pady=5, command=self.lam_moi_diem_den).pack(side="left", padx=4)
        tk.Button(khung_btn, text="Xóa trắng", bg="#dce3ea", fg="#1e3a5f", font=("Segoe UI", 10, "bold"), padx=12, pady=5, command=self.xoa_trang).pack(side="left", padx=4)

        self.lbl_goi_y = tk.Label(
            self,
            text="Gợi ý điểm đến: chưa chọn",
            bg="#f4f7fa",
            fg="#1e3a5f",
            font=("Segoe UI", 10, "italic"),
        )
        self.lbl_goi_y.pack(anchor="w", padx=22, pady=(2, 4))

        cols = ("tu_khoa", "ten", "dia_chi", "toa_do", "nguon")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        for col_id, text, w in [
            ("tu_khoa", "Từ khóa", 150),
            ("ten", "Tên địa điểm", 180),
            ("dia_chi", "Địa chỉ", 340),
            ("toa_do", "Tọa độ", 180),
            ("nguon", "Nguồn", 220),
        ]:
            self.tree.heading(col_id, text=text)
            self.tree.column(col_id, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=20, pady=(4, 16))
        self.tree.bind("<<TreeviewSelect>>", self._chon_dong)

    def tra_cuu_api(self):
        tu_khoa = self.ent_tu_khoa.get().strip()
        if not tu_khoa:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập từ khóa điểm đến trước khi tra cứu API.")
            return

        try:
            ket_qua = lay_du_lieu_diem_den(
                tu_khoa,
                limit=3,
                duong_dan_json=self.ql.file_path,
                timeout=10,
            )
        except ValueError as e:
            messagebox.showwarning("Cảnh báo", str(e))
            return
        except Exception as e:
            messagebox.showerror("Lỗi mạng / API", f"Không thể tra cứu điểm đến qua API: {e}")
            return

        if not ket_qua:
            messagebox.showwarning(
                "Không có kết quả",
                f"Không lấy được dữ liệu điểm đến cho '{tu_khoa}' (kiểm tra kết nối mạng hoặc thử từ khóa khác).",
            )
            return

        dau_tien = ket_qua[0]
        toa_do = dau_tien.get("toa_do") or {}
        lat = toa_do.get("lat", "") if isinstance(toa_do, dict) else ""
        lon = toa_do.get("lon", "") if isinstance(toa_do, dict) else ""

        self.ent_ten.delete(0, tk.END)
        self.ent_ten.insert(0, str(dau_tien.get("ten_dia_diem", tu_khoa)))
        self.ent_dia_chi.delete(0, tk.END)
        self.ent_dia_chi.insert(0, str(dau_tien.get("dia_chi", "")))
        self.ent_toa_do.delete(0, tk.END)
        if lat != "" and lon != "":
            self.ent_toa_do.insert(0, f"{lat}, {lon}")

        self.lam_moi_diem_den()
        messagebox.showinfo(
            "Thành công",
            f"Đã lấy {len(ket_qua)} kết quả từ {dau_tien.get('nguon', 'API')} và đồng bộ danh sách điểm đến.",
        )

    def goi_y_ngau_nhien(self):
        ds = self.ql.lay_ds_diem_den()
        if not ds:
            self.lbl_goi_y.config(text="Gợi ý điểm đến: Danh sách điểm đến hiện đang rỗng.")
            messagebox.showwarning("Danh sách rỗng", "Hiện chưa có điểm đến nào trong danh sách để gợi ý.")
            return

        dd = random.choice(ds)
        ten = dd.get("ten_dia_diem") or dd.get("tu_khoa") or "Không rõ tên"
        dia_chi = dd.get("dia_chi") or ""
        toa_do = dd.get("toa_do", {})
        td_str = f" ({toa_do.get('lat', '')}, {toa_do.get('lon', '')})" if isinstance(toa_do, dict) and toa_do else ""

        self.lbl_goi_y.config(text=f"Gợi ý hôm nay: {ten} — {dia_chi}{td_str}")
        self.ent_tu_khoa.delete(0, tk.END)
        self.ent_tu_khoa.insert(0, str(dd.get("tu_khoa", "")))
        self.ent_ten.delete(0, tk.END)
        self.ent_ten.insert(0, str(ten))
        self.ent_dia_chi.delete(0, tk.END)
        self.ent_dia_chi.insert(0, str(dia_chi))
        self.ent_toa_do.delete(0, tk.END)
        if isinstance(toa_do, dict) and toa_do:
            self.ent_toa_do.insert(0, f"{toa_do.get('lat', '')}, {toa_do.get('lon', '')}")

    def lam_moi_diem_den(self):
        self.ql.lam_moi_diem_den()
        for item in self.tree.get_children():
            self.tree.delete(item)

        ds = self.ql.lay_ds_diem_den()
        for dd in ds:
            toa_do = dd.get("toa_do", {})
            td_str = f"{toa_do.get('lat', '')}, {toa_do.get('lon', '')}" if isinstance(toa_do, dict) and toa_do else ""
            self.tree.insert(
                "",
                "end",
                values=(
                    dd.get("tu_khoa", ""),
                    dd.get("ten_dia_diem", ""),
                    dd.get("dia_chi", ""),
                    td_str,
                    dd.get("nguon", ""),
                ),
            )
        if not ds:
            self.lbl_goi_y.config(text="Gợi ý điểm đến: Danh sách điểm đến đang rỗng.")

    def _chon_dong(self, event=None):
        sel = self.tree.selection()
        if not sel:
            return
        vals = self.tree.item(sel[0], "values")
        for ent, val in zip((self.ent_tu_khoa, self.ent_ten, self.ent_dia_chi, self.ent_toa_do), vals[:4]):
            ent.delete(0, tk.END)
            ent.insert(0, val)

    def luu_diem_den(self):
        tu_khoa = self.ent_tu_khoa.get().strip()
        ten = self.ent_ten.get().strip() or tu_khoa
        dia_chi = self.ent_dia_chi.get().strip()
        td_raw = self.ent_toa_do.get().strip()

        if not tu_khoa or not dia_chi:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ Từ khóa và Địa chỉ.")
            return

        toa_do = {"lat": 0.0, "lon": 0.0}
        if td_raw:
            if "," not in td_raw:
                messagebox.showwarning("Cảnh báo", "Tọa độ phải có dạng: lat, lon (ví dụ 16.068, 108.212).")
                return
            parts = [p.strip() for p in td_raw.split(",", 1)]
            try:
                toa_do = {"lat": float(parts[0]), "lon": float(parts[1])}
            except ValueError:
                messagebox.showwarning("Cảnh báo", "Tọa độ lat, lon phải là số.")
                return

        item_moi = {
            "tu_khoa": tu_khoa,
            "ten_dia_diem": ten,
            "dia_chi": dia_chi,
            "toa_do": toa_do,
            "nguon": "Dữ liệu kiểm thử",
        }

        du_lieu_json = doc_json(
            self.ql.file_path,
            {"tours": [], "customers": [], "services": [], "bookings": [], "destinations": []},
        )
        ds_dd = du_lieu_json.get("destinations", [])
        cap_nhat = False
        for i, dd in enumerate(ds_dd):
            if str(dd.get("tu_khoa", "")).lower() == tu_khoa.lower():
                ds_dd[i] = item_moi
                cap_nhat = True
                break
        if not cap_nhat:
            ds_dd.append(item_moi)
        du_lieu_json["destinations"] = ds_dd

        if luu_json(self.ql.file_path, du_lieu_json):
            self.lam_moi_diem_den()
            messagebox.showinfo("Thành công", "Đã lưu điểm đến và đồng bộ qua QuanLyTour.")
        else:
            messagebox.showerror("Lỗi lưu file", "Không thể ghi file JSON.")

    def xoa_trang(self):
        for ent in (self.ent_tu_khoa, self.ent_ten, self.ent_dia_chi, self.ent_toa_do):
            ent.delete(0, tk.END)
        self.tree.selection_remove(self.tree.selection())


if __name__ == "__main__":
    root = tk.Tk()
    root.title("TRAVEL TOUR - Quản lý điểm đến")
    root.geometry("1200x720")

    duong_dan_test = os.path.join(ROOT_DIR, "data", "test_tour_view.json")
    ql = QuanLyTour(duong_dan_test)

    view = GiaoDienDiemDen(root, ql)
    view.pack(fill="both", expand=True)
    root.mainloop()