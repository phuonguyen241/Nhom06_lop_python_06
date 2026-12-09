# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 23:11:43 2026

@author: asus
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from utils.file_helper import (
    xuat_bao_cao_csv,
    xuat_lich_trinh_text
)


class GiaoDienBaoCao(tk.Frame):

    # Khoi tao giao dien bao cao
    def __init__(self, parent, quan_ly_tour):

        super().__init__(parent, bg="#F1F5F9")

        self.quan_ly_tour = quan_ly_tour
        self.ds_tour = []

        self.tao_giao_dien()
        self.lam_moi()

    # Tao giao dien xuat bao cao
    def tao_giao_dien(self):

        tk.Label(
            self,
            text="Xuất báo cáo và lịch trình",
            font=("Arial", 22, "bold"),
            bg="#F1F5F9",
            fg="#12465B"
        ).pack(anchor="w", pady=(5, 5))

        tk.Label(
            self,
            text="Lưu dữ liệu thống kê và lịch trình du lịch",
            font=("Arial", 12),
            bg="#F1F5F9",
            fg="#64748B"
        ).pack(anchor="w", pady=(0, 15))

        # Khung xuat bao cao CSV
        khung_csv = tk.Frame(
            self,
            bg="white"
        )

        khung_csv.pack(fill="x", pady=5)

        tk.Label(
            khung_csv,
            text="Báo cáo thống kê CSV",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(anchor="w", padx=20, pady=(15, 5))

        tk.Label(
            khung_csv,
            text="Xuất danh sách tour, giá vé, số chỗ, "
                 "tỷ lệ lấp đầy và doanh thu.",
            font=("Arial", 11),
            bg="white",
            fg="#64748B"
        ).pack(anchor="w", padx=20, pady=5)

        self.lbl_so_tour = tk.Label(
            khung_csv,
            text="Số tour hiện có: 0",
            font=("Arial", 12),
            bg="white",
            fg="#334155"
        )

        self.lbl_so_tour.pack(
            anchor="w",
            padx=20,
            pady=5
        )

        tk.Button(
            khung_csv,
            text="Xuất báo cáo CSV",
            font=("Arial", 11, "bold"),
            bg="#29667B",
            fg="white",
            relief="flat",
            width=22,
            height=2,
            command=self.xuat_csv
        ).pack(anchor="w", padx=20, pady=(10, 20))

        # Khung xuat lich trinh TXT
        khung_txt = tk.Frame(
            self,
            bg="white"
        )

        khung_txt.pack(fill="x", pady=10)

        tk.Label(
            khung_txt,
            text="Lịch trình du lịch TXT",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(anchor="w", padx=20, pady=(15, 5))

        tk.Label(
            khung_txt,
            text="Xuất thông tin tour và hoạt động "
                 "chi tiết theo từng ngày.",
            font=("Arial", 11),
            bg="white",
            fg="#64748B"
        ).pack(anchor="w", padx=20, pady=5)

        tk.Label(
            khung_txt,
            text="Chọn tour cần xuất",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w", padx=20, pady=(15, 5))

        self.cbo_tour = ttk.Combobox(
            khung_txt,
            font=("Arial", 12),
            state="readonly"
        )

        self.cbo_tour.pack(
            fill="x",
            padx=20,
            pady=5,
            ipady=5
        )

        khung_nut = tk.Frame(
            khung_txt,
            bg="white"
        )

        khung_nut.pack(
            fill="x",
            padx=20,
            pady=(15, 20)
        )

        tk.Button(
            khung_nut,
            text="Xuất lịch trình TXT",
            font=("Arial", 11, "bold"),
            bg="#29667B",
            fg="white",
            relief="flat",
            width=22,
            height=2,
            command=self.xuat_txt
        ).pack(side="left")

        tk.Button(
            khung_nut,
            text="Làm mới",
            font=("Arial", 11),
            bg="#E2E8F0",
            fg="#334155",
            relief="flat",
            width=15,
            height=2,
            command=self.lam_moi
        ).pack(side="left", padx=10)

    # Lam moi danh sach tour
    def lam_moi(self):

        self.ds_tour = self.quan_ly_tour.lay_danh_sach()

        ds_hien_thi = []

        for tour in self.ds_tour:
            ds_hien_thi.append(
                f"{tour.ma_tour} - {tour.ten_tour}"
            )

        self.lbl_so_tour.config(
            text=f"Số tour hiện có: {len(self.ds_tour)}"
        )

        self.cbo_tour["values"] = ds_hien_thi

        if len(ds_hien_thi) > 0:
            self.cbo_tour.current(0)
        else:
            self.cbo_tour.set("")

    # Xuat bao cao CSV
    def xuat_csv(self):

        ds_tour = self.quan_ly_tour.lay_danh_sach()

        if len(ds_tour) == 0:

            messagebox.showwarning(
                "Thông báo",
                "Chưa có dữ liệu tour để xuất báo cáo."
            )

            return

        ten_file = filedialog.asksaveasfilename(
            title="Lưu báo cáo thống kê",
            defaultextension=".csv",
            filetypes=[("File CSV", "*.csv")],
            initialfile="bao_cao_tours.csv"
        )

        if not ten_file:
            return

        ket_qua = xuat_bao_cao_csv(
            ds_tour,
            self.quan_ly_tour.lay_ds_phieu_dat(),
            ten_file
        )

        if ket_qua:

            messagebox.showinfo(
                "Thành công",
                f"Xuất báo cáo thành công!\n{ten_file}"
            )

        else:

            messagebox.showerror(
                "Lỗi",
                "Không thể xuất báo cáo CSV."
            )

    # Xuat lich trinh TXT
    def xuat_txt(self):

        vi_tri = self.cbo_tour.current()

        if vi_tri == -1:

            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn tour cần xuất lịch trình."
            )

            return

        ma_tour = self.cbo_tour.get().split(" - ", 1)[0]

        tour = self.quan_ly_tour.lay_tour_theo_ma(
            ma_tour
        )

        if tour is None:

            messagebox.showwarning(
                "Thông báo",
                "Tour không còn tồn tại. Vui lòng làm mới."
            )

            self.lam_moi()
            return

        ten_file = filedialog.asksaveasfilename(
            title="Lưu lịch trình du lịch",
            defaultextension=".txt",
            filetypes=[("File Text", "*.txt")],
            initialfile=f"lich_trinh_{tour.ma_tour}.txt"
        )

        if not ten_file:
            return

        ket_qua = xuat_lich_trinh_text(
            tour,
            ten_file
        )

        if ket_qua:

            messagebox.showinfo(
                "Thành công",
                f"Xuất lịch trình thành công!\n{ten_file}"
            )

        else:

            messagebox.showerror(
                "Lỗi",
                "Không thể xuất lịch trình TXT."
            )

# Kiem thu giao dien xuat bao cao
if __name__ == "__main__":

    import os
    from controllers.tour_manager import QuanLyTour
    from models.booking import LichTrinhNgay

    # Su dung du lieu kiem thu thong ke
    file_test = "test_thong_ke_giao_dien.json"

    if not os.path.isfile(file_test):
        print("Chưa có file dữ liệu kiểm thử thống kê!")

    else:
        ql = QuanLyTour(file_test)

        # Bo sung lich trinh mau
        if len(ql.lay_lich_trinh("ND01")) == 0:

            ngay1 = LichTrinhNgay(
                1,
                "Khám phá Đà Nẵng",
                "Đón khách tại sân bay",
                "Tham quan bán đảo Sơn Trà",
                "Dạo biển Mỹ Khê"
            )

            ngay2 = LichTrinhNgay(
                2,
                "Tham quan Hội An",
                "Khám phá phố cổ",
                "Thưởng thức đặc sản",
                "Ngắm đèn lồng"
            )

            ql.them_lich_trinh("ND01", ngay1)
            ql.them_lich_trinh("ND01", ngay2)

        # Hien thi giao dien kiem thu
        root = tk.Tk()
        root.title("KIỂM THỬ GIAO DIỆN XUẤT BÁO CÁO")
        root.geometry("1000x700")
        root.configure(bg="#F1F5F9")

        giao_dien = GiaoDienBaoCao(root, ql)

        giao_dien.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        root.mainloop()