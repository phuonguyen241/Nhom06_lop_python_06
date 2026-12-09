# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 15:20:57 2026

@author: asus
"""

import tkinter as tk


class GiaoDienUser(tk.Frame):

    # Khoi tao giao dien User
    def __init__(self, parent, quan_ly_tour,
                 quan_ly_tai_khoan, chuyen_trang, dang_xuat):

        super().__init__(parent, bg="#F1F5F9")

        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan
        self.chuyen_trang = chuyen_trang
        self.dang_xuat = dang_xuat

        self.giao_dien_con = None
        self.ds_nut_menu = {}

        self.tao_header()
        self.tao_menu()
        self.tao_khung_noi_dung()
        self.mo_trang_chu()

    # Tao header
    def tao_header(self):

        frame_header = tk.Frame(
            self,
            bg="#12465B"
        )

        frame_header.pack(fill="x")

        tk.Label(
            frame_header,
            text="TRAVEL TOUR",
            font=("Arial", 28, "bold"),
            bg="#12465B",
            fg="white"
        ).pack(pady=(15, 5))

        tk.Label(
            frame_header,
            text="Khám phá những hành trình mới",
            font=("Arial", 12),
            bg="#12465B",
            fg="#DCEAF0"
        ).pack(pady=(0, 15))

    # Tao thanh menu nam ngang
    def tao_menu(self):

        frame_menu = tk.Frame(
            self,
            bg="white"
        )

        frame_menu.pack(fill="x")

        # Khung chua cac nut menu o giua
        self.frame_nut = tk.Frame(
            frame_menu,
            bg="white"
        )

        self.frame_nut.pack(pady=8)

        self.tao_nut_menu(
            "Trang chủ",
            self.mo_trang_chu
        )

        self.tao_nut_menu(
            "Tìm kiếm tour",
            self.mo_tim_kiem
        )

        self.tao_nut_menu(
            "Khám phá điểm đến",
            self.mo_diem_den
        )

        self.tao_nut_menu(
            "Phiếu đặt của tôi",
            self.mo_phieu_dat
        )

        self.tao_nut_menu(
            "Tài khoản",
            self.mo_tai_khoan
        )

        tk.Button(
            self.frame_nut,
            text="Đăng xuất",
            font=("Arial", 11),
            bg="white",
            fg="#DC2626",
            relief="flat",
            padx=12,
            pady=8,
            command=self.dang_xuat
        ).pack(side="left", padx=5)

    # Tao nut menu dung chung
    def tao_nut_menu(self, ten, ham_xu_ly):

        nut = tk.Button(
            self.frame_nut,
            text=ten,
            font=("Arial", 11),
            bg="white",
            fg="#334155",
            activebackground="#29667B",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=8,
            command=ham_xu_ly
        )

        nut.pack(side="left", padx=5)

        self.ds_nut_menu[ten] = nut

    # Doi mau nut menu dang duoc chon
    def chon_menu(self, ten):

        for nut in self.ds_nut_menu.values():
            nut.config(
                bg="white",
                fg="#334155"
            )

        if ten in self.ds_nut_menu:
            self.ds_nut_menu[ten].config(
                bg="#12465B",
                fg="white"
            )

    # Tao khung noi dung
    def tao_khung_noi_dung(self):

        frame_tieu_de = tk.Frame(
            self,
            bg="#F1F5F9"
        )

        frame_tieu_de.pack(
            fill="x",
            padx=20,
            pady=(15, 5)
        )

        self.lbl_tieu_de = tk.Label(
            frame_tieu_de,
            text="TRANG CHỦ",
            font=("Arial", 20, "bold"),
            bg="#F1F5F9",
            fg="#12465B"
        )

        self.lbl_tieu_de.pack(side="left")

        # Lay ten tai khoan dang nhap
        ho_ten = "User"

        if self.quan_ly_tai_khoan is not None:

            tai_khoan = (
                self.quan_ly_tai_khoan.tai_khoan_hien_tai
            )

            if tai_khoan is not None:
                ho_ten = tai_khoan.ho_ten

        tk.Label(
            frame_tieu_de,
            text=f"Xin chào, {ho_ten}",
            font=("Arial", 11),
            bg="#F1F5F9",
            fg="#12465B"
        ).pack(side="right")

        self.frame_noi_dung = tk.Frame(
            self,
            bg="#F1F5F9"
        )

        self.frame_noi_dung.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(5, 20)
        )

    # Xoa giao dien cu
    def xoa_noi_dung(self):

        if self.giao_dien_con is not None:
            self.giao_dien_con.destroy()
            self.giao_dien_con = None

    # Hien thi giao dien tam
    def hien_thi_tam(self, tieu_de):

        self.xoa_noi_dung()

        self.chon_menu(tieu_de)

        self.lbl_tieu_de.config(
            text=tieu_de.upper()
        )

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
    def mo_trang_chu(self):
        self.hien_thi_tam("Trang chủ")

    def mo_tim_kiem(self):
        self.hien_thi_tam("Tìm kiếm tour")

    def mo_diem_den(self):
        self.hien_thi_tam("Khám phá điểm đến")

    def mo_phieu_dat(self):
        self.hien_thi_tam("Phiếu đặt của tôi")

    def mo_tai_khoan(self):
        self.hien_thi_tam("Tài khoản")


# Kiem thu giao dien doc lap
if __name__ == "__main__":

    root = tk.Tk()
    root.title("TRAVEL TOUR - Khách hàng")
    root.geometry("1200x700")

    giao_dien = GiaoDienUser(
        root,
        None,
        None,
        None,
        root.destroy
    )

    giao_dien.pack(fill="both", expand=True)

    root.mainloop()
