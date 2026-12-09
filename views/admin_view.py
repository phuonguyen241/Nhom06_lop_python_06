# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:59:59 2026

@author: asus
"""

import tkinter as tk


class GiaoDienAdmin(tk.Frame):

    # Khoi tao giao dien Admin
    def __init__(self, parent, quan_ly_tour,
                 quan_ly_tai_khoan, chuyen_trang, dang_xuat):

        super().__init__(parent, bg="#F1F5F9")

        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan
        self.chuyen_trang = chuyen_trang
        self.dang_xuat = dang_xuat

        self.giao_dien_con = None

        self.tao_menu()
        self.tao_khung_noi_dung()
        self.mo_tong_quan()

    # Tao thanh menu ben trai
    def tao_menu(self):

        self.frame_menu = tk.Frame(
            self,
            bg="#12465B",
            width=230
        )

        self.frame_menu.pack(side="left", fill="y")
        self.frame_menu.pack_propagate(False)

        tk.Label(
            self.frame_menu,
            text="TRAVEL TOUR",
            font=("Arial", 20, "bold"),
            bg="#12465B",
            fg="white"
        ).pack(pady=(20, 5))

        tk.Label(
            self.frame_menu,
            text="QUẢN TRỊ VIÊN",
            font=("Arial", 11),
            bg="#12465B",
            fg="#DCEAF0"
        ).pack(pady=(0, 15))

        self.tao_nut_menu("Tổng quan", self.mo_tong_quan)

        self.tao_nut_menu("Quản lý tour", self.mo_quan_ly_tour)

        self.tao_nut_menu("Quản lý lịch trình", self.mo_lich_trinh)

        self.tao_nut_menu("Quản lý khách hàng", self.mo_khach_hang)

        self.tao_nut_menu("Quản lý dịch vụ", self.mo_dich_vu)

        self.tao_nut_menu("Quản lý phiếu đặt", self.mo_phieu_dat)

        self.tao_nut_menu("Tra cứu điểm đến", self.mo_diem_den)

        self.tao_nut_menu("Thống kê", self.mo_thong_ke)

        self.tao_nut_menu("Xuất báo cáo", self.mo_bao_cao)

        self.tao_nut_menu("Tài khoản", self.mo_tai_khoan)

        tk.Button(
            self.frame_menu,
            text="Đăng xuất",
            font=("Arial", 11, "bold"),
            bg="#29667B",
            fg="white",
            relief="flat",
            height=2,
            command=self.dang_xuat
        ).pack(side="bottom", fill="x", padx=15, pady=5)

    # Ham tao nut menu dung chung
    def tao_nut_menu(self, ten, ham_xu_ly):

        tk.Button(
            self.frame_menu,
            text=ten,
            font=("Arial", 11),
            bg="#12465B",
            fg="white",
            activebackground="#29667B",
            activeforeground="white",
            relief="flat",
            anchor="w",
            padx=15,
            height=2,
            command=ham_xu_ly
        ).pack(fill="x", padx=10, pady=1)

    # Tao khung noi dung ben phai
    def tao_khung_noi_dung(self):

        self.frame_phai = tk.Frame(
            self,
            bg="#F1F5F9"
        )

        self.frame_phai.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Khung tieu de
        frame_tieu_de = tk.Frame(
            self.frame_phai,
            bg="white",
            height=60
        )

        frame_tieu_de.pack(fill="x")
        frame_tieu_de.pack_propagate(False)

        self.lbl_tieu_de = tk.Label(
            frame_tieu_de,
            text="TỔNG QUAN",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#12465B"
        )

        self.lbl_tieu_de.pack(side="left", padx=20)

        tk.Label(
            frame_tieu_de,
            text="Xin chào, Admin",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(side="right", padx=20)

        # Vung chua cac giao dien chuc nang
        self.frame_noi_dung = tk.Frame(
            self.frame_phai,
            bg="#F1F5F9"
        )

        self.frame_noi_dung.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

    # Xoa giao dien cu trong vung noi dung
    def xoa_noi_dung(self):

        if self.giao_dien_con is not None:
            self.giao_dien_con.destroy()
            self.giao_dien_con = None

    # Hien thi giao dien tam
    def hien_thi_tam(self, tieu_de):

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(text=tieu_de.upper())

        frame = tk.Frame(
            self.frame_noi_dung,
            bg="white"
        )

        frame.pack(fill="both", expand=True)

        self.giao_dien_con = frame

        tk.Label(
            frame,
            text=tieu_de,
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(pady=(100, 15))

        tk.Label(
            frame,
            text="Giao diện đang được xây dựng",
            font=("Arial", 12),
            bg="white",
            fg="#64748B"
        ).pack(pady=10)

    # Cac ham mo giao dien chuc nang
    def mo_tong_quan(self):
        self.hien_thi_tam("Tổng quan")

    def mo_quan_ly_tour(self):
        self.hien_thi_tam("Quản lý tour")

    def mo_lich_trinh(self):
        self.hien_thi_tam("Quản lý lịch trình")

    def mo_khach_hang(self):
        self.hien_thi_tam("Quản lý khách hàng")

    def mo_dich_vu(self):
        self.hien_thi_tam("Quản lý dịch vụ")

    def mo_phieu_dat(self):
        self.hien_thi_tam("Quản lý phiếu đặt")

    def mo_diem_den(self):
        self.hien_thi_tam("Tra cứu điểm đến")

    def mo_thong_ke(self):
        self.hien_thi_tam("Thống kê")

    def mo_bao_cao(self):
        self.hien_thi_tam("Xuất báo cáo")

    def mo_tai_khoan(self):
        self.hien_thi_tam("Tài khoản")


# Kiem thu giao dien doc lap
if __name__ == "__main__":

    root = tk.Tk()
    root.title("TRAVEL TOUR - Quản trị viên")
    root.geometry("1200x700")

    giao_dien = GiaoDienAdmin(
        root,
        None,
        None,
        None,
        root.destroy
    )

    giao_dien.pack(fill="both", expand=True)

    root.mainloop()
