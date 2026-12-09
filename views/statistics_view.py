# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 22:57:12 2026

@author: asus
"""

import tkinter as tk
from config import STATUS_CONFIRMED


class GiaoDienThongKe(tk.Frame):

    # Khoi tao giao dien thong ke
    def __init__(self, parent, quan_ly_tour):

        super().__init__(parent, bg="#F1F5F9")

        self.quan_ly_tour = quan_ly_tour

        self.tao_giao_dien()
        self.lam_moi()

    # Tao giao dien thong ke
    def tao_giao_dien(self):

        khung_tieu_de = tk.Frame(
            self, bg="#F1F5F9"
        )

        khung_tieu_de.pack(fill="x", pady=(5, 15))

        tk.Label(
            khung_tieu_de,
            text="Thống kê hoạt động",
            font=("Arial", 22, "bold"),
            bg="#F1F5F9",
            fg="#12465B"
        ).pack(side="left")

        tk.Button(
            khung_tieu_de,
            text="Làm mới",
            font=("Arial", 11, "bold"),
            bg="#29667B",
            fg="white",
            relief="flat",
            width=12,
            height=2,
            command=self.lam_moi
        ).pack(side="right")

        # Khung hien thi so lieu
        khung_so_lieu = tk.Frame(
            self, bg="#F1F5F9"
        )

        khung_so_lieu.pack(fill="x", pady=(0, 10))

        khung_so_lieu.columnconfigure(0, weight=1)
        khung_so_lieu.columnconfigure(1, weight=1)

        self.lbl_doanh_thu = self.tao_o_thong_ke(
            khung_so_lieu,
            "Tổng doanh thu",
            0
        )

        self.lbl_ty_le = self.tao_o_thong_ke(
            khung_so_lieu,
            "Tỷ lệ lấp đầy",
            1
        )

        # Bieu do doanh thu
        khung_doanh_thu = tk.Frame(
            self, bg="white"
        )

        khung_doanh_thu.pack(
            fill="both",
            expand=True,
            pady=5
        )

        tk.Label(
            khung_doanh_thu,
            text="Doanh thu theo tour",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(anchor="w", padx=15, pady=10)

        self.canvas_doanh_thu = tk.Canvas(
            khung_doanh_thu,
            bg="white",
            height=200,
            highlightthickness=0
        )

        self.canvas_doanh_thu.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

        self.canvas_doanh_thu.bind(
            "<Configure>",
            self.ve_bieu_do_doanh_thu
        )

        # Bieu do ty le lap day
        khung_ty_le = tk.Frame(
            self, bg="white"
        )

        khung_ty_le.pack(fill="x", pady=5)

        tk.Label(
            khung_ty_le,
            text="Tỷ lệ lấp đầy toàn hệ thống",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(anchor="w", padx=15, pady=10)

        self.canvas_ty_le = tk.Canvas(
            khung_ty_le,
            bg="white",
            height=80,
            highlightthickness=0
        )

        self.canvas_ty_le.pack(
            fill="x",
            padx=10,
            pady=(0, 10)
        )

        self.canvas_ty_le.bind(
            "<Configure>",
            self.ve_bieu_do_ty_le
        )

    # Tao o hien thi thong ke
    def tao_o_thong_ke(self, parent, tieu_de, cot):

        frame = tk.Frame(
            parent,
            bg="white",
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

        frame.grid(
            row=0,
            column=cot,
            sticky="nsew",
            padx=5,
            pady=5
        )

        tk.Label(
            frame,
            text=tieu_de,
            font=("Arial", 12),
            bg="white",
            fg="#334155"
        ).pack(anchor="w", padx=20, pady=(15, 5))

        lbl_gia_tri = tk.Label(
            frame,
            text="0",
            font=("Arial", 26, "bold"),
            bg="white",
            fg="#12465B"
        )

        lbl_gia_tri.pack(
            anchor="w",
            padx=20,
            pady=(5, 15)
        )

        return lbl_gia_tri

    # Dinh dang tien Viet Nam
    def dinh_dang_tien(self, so_tien):

        return f"{so_tien:,.0f}".replace(",", ".") + " đ"

    # Tong hop doanh thu theo tung tour
    def lay_doanh_thu_theo_tour(self):

        doanh_thu = {}

        for tour in self.quan_ly_tour.ds_tour:
            doanh_thu[tour.ma_tour] = 0

        for phieu in self.quan_ly_tour.ds_phieu_dat:

            if phieu.trang_thai == STATUS_CONFIRMED:

                ma_tour = phieu.tour.ma_tour

                if ma_tour in doanh_thu:
                    doanh_thu[ma_tour] += phieu.tong_tien

        return doanh_thu

    # Ve bieu do cot doanh thu
    def ve_bieu_do_doanh_thu(self, event=None):

        canvas = self.canvas_doanh_thu
        canvas.delete("all")

        rong = canvas.winfo_width()
        cao = canvas.winfo_height()

        if rong < 150 or cao < 100:
            return

        doanh_thu = self.lay_doanh_thu_theo_tour()

        if not doanh_thu or max(doanh_thu.values()) == 0:

            canvas.create_text(
                rong / 2,
                cao / 2,
                text="Chưa có dữ liệu doanh thu",
                font=("Arial", 12),
                fill="#64748B"
            )

            return

        gia_tri_lon_nhat = max(doanh_thu.values())

        le_trai = 20
        le_phai = 20
        le_tren = 35
        le_duoi = 35

        chieu_cao = cao - le_tren - le_duoi

        # Ve truc ngang
        canvas.create_line(
            le_trai,
            cao - le_duoi,
            rong - le_phai,
            cao - le_duoi,
            fill="#94A3B8"
        )

        khoang_cot = max(
            110,
            (rong - le_trai - le_phai) / len(doanh_thu)
        )

        do_rong_cot = min(60, khoang_cot * 0.6)

        i = 0

        for ma_tour, gia_tri in doanh_thu.items():

            cao_cot = (
                gia_tri / gia_tri_lon_nhat
            ) * chieu_cao

            x = le_trai + i * khoang_cot + khoang_cot / 2

            y_duoi = cao - le_duoi
            y_tren = y_duoi - cao_cot

            canvas.create_rectangle(
                x - do_rong_cot / 2,
                y_tren,
                x + do_rong_cot / 2,
                y_duoi,
                fill="#29667B",
                outline=""
            )

            canvas.create_text(
                x,
                y_tren - 12,
                text=self.dinh_dang_tien(gia_tri),
                font=("Arial", 9),
                fill="#334155"
            )

            canvas.create_text(
                x,
                y_duoi + 15,
                text=ma_tour,
                font=("Arial", 10),
                fill="#334155"
            )

            i += 1

    # Ve bieu do ty le lap day
    def ve_bieu_do_ty_le(self, event=None):

        canvas = self.canvas_ty_le
        canvas.delete("all")

        rong = canvas.winfo_width()

        if rong < 100:
            return

        if not self.quan_ly_tour.ds_tour:

            canvas.create_text(
                rong / 2,
                35,
                text="Chưa có dữ liệu tour",
                font=("Arial", 12),
                fill="#64748B"
            )

            return

        ty_le = self.quan_ly_tour.thong_ke_ty_le_lap_day()

        x1 = 15
        x2 = rong - 15

        do_rong = x2 - x1

        # Phan cho con trong
        canvas.create_rectangle(
            x1, 10,
            x2, 38,
            fill="#E2E8F0",
            outline=""
        )

        # Phan cho da dat
        canvas.create_rectangle(
            x1, 10,
            x1 + do_rong * ty_le / 100,
            38,
            fill="#29667B",
            outline=""
        )

        # Chu thich bieu do
        canvas.create_text(
            x1,
            58,
            text=f"Đã đặt: {ty_le:.2f}%",
            font=("Arial", 11),
            fill="#29667B",
            anchor="w"
        )

        canvas.create_text(
            x2,
            58,
            text=f"Còn trống: {100 - ty_le:.2f}%",
            font=("Arial", 11),
            fill="#64748B",
            anchor="e"
        )

    # Lam moi so lieu thong ke
    def lam_moi(self):

        doanh_thu = (
            self.quan_ly_tour.thong_ke_doanh_thu()
        )

        ty_le = (
            self.quan_ly_tour.thong_ke_ty_le_lap_day()
        )

        self.lbl_doanh_thu.config(
            text=self.dinh_dang_tien(doanh_thu)
        )

        self.lbl_ty_le.config(
            text=f"{ty_le:.2f}%"
        )

        self.ve_bieu_do_doanh_thu()
        self.ve_bieu_do_ty_le()
        
# Kiem thu giao dien thong ke
if __name__ == "__main__":

    from controllers.tour_manager import QuanLyTour
    from models.tour import TourNoiDia, TourQuocTe
    from models.customer import KhachHang
    from models.booking import PhieuDatTour

    import os

    # Tao file kiem thu rieng
    file_test = "test_thong_ke_giao_dien.json"

    if os.path.exists(file_test):
        os.remove(file_test)

    ql = QuanLyTour(file_test)

    # Tao du lieu tour
    nd01 = TourNoiDia(
        "ND01", "Đà Nẵng - Hội An",
        "Đà Nẵng", 3, "2026-12-20",
        3000000, 20, 200000
    )

    nd02 = TourNoiDia(
        "ND02", "Khám phá Đà Lạt",
        "Đà Lạt", 3, "2026-12-22",
        2500000, 20, 100000
    )

    qt01 = TourQuocTe(
        "QT01", "Bangkok - Pattaya",
        "Thái Lan", 4, "2026-12-25",
        6500000, 20, 1500000
    )

    ql.them_tour(nd01)
    ql.them_tour(nd02)
    ql.them_tour(qt01)

    # Tao khach hang mau
    kh = KhachHang(
        "KH01",
        "Nguyen Van An",
        "0912345678",
        "an@example.com"
    )

    ql.them_khach_hang(kh)

    # Tao phieu dat mau
    p1 = PhieuDatTour("PD01", kh, nd01, 5)
    p2 = PhieuDatTour("PD02", kh, nd02, 10)
    p3 = PhieuDatTour("PD03", kh, qt01, 3)
    p4 = PhieuDatTour("PD04", kh, nd01, 2)
    p5 = PhieuDatTour("PD05", kh, qt01, 2)

    ql.them_phieu_dat(p1)
    ql.them_phieu_dat(p2)
    ql.them_phieu_dat(p3)
    ql.them_phieu_dat(p4)
    ql.them_phieu_dat(p5)

    # Xac nhan ba phieu dat
    ql.xac_nhan_phieu_dat("PD01")
    ql.xac_nhan_phieu_dat("PD02")
    ql.xac_nhan_phieu_dat("PD03")

    # Huy phieu dat thu nam
    ql.huy_phieu_dat("PD05")

    # Hien thi giao dien kiem thu
    root = tk.Tk()
    root.title("KIỂM THỬ GIAO DIỆN THỐNG KÊ")
    root.geometry("1000x700")
    root.configure(bg="#F1F5F9")

    giao_dien = GiaoDienThongKe(root, ql)

    giao_dien.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )

    # Kiem thu cap nhat so lieu sau xac nhan
    def test_xac_nhan():

        if ql.xac_nhan_phieu_dat("PD04"):
            giao_dien.lam_moi()

    # Kiem thu cap nhat so lieu sau huy phieu
    def test_huy():

        if ql.huy_phieu_dat("PD01"):
            giao_dien.lam_moi()

    # Nut phuc vu kiem thu
    khung_test = tk.Frame(root, bg="#F1F5F9")
    khung_test.pack(fill="x", pady=5)

    tk.Button(
        khung_test,
        text="Test xác nhận PD04",
        command=test_xac_nhan
    ).pack(side="left", padx=15)

    tk.Button(
        khung_test,
        text="Test hủy PD01",
        command=test_huy
    ).pack(side="left", padx=15)
    
    root.mainloop()