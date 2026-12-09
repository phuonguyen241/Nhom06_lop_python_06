# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:55:23 2026

@author: asus
"""

import tkinter as tk
from tkinter import messagebox

from controllers.tour_manager import QuanLyTour
from models.user import QuanLyTaiKhoan
from config import ROLE_ADMIN, ROLE_USER
from views.admin_view import GiaoDienAdmin
from views.user_view import GiaoDienUser


class UngDung:

    # Khoi tao chuong trinh
    def __init__(self, root):
        self.root = root

        self.root.title("TRAVEL TOUR - Hệ thống quản lý tour")
        self.root.geometry("1200x700")
        self.root.configure(bg="#F1F5F9")

        # Khoi tao doi tuong quan ly dung chung
        self.quan_ly_tour = QuanLyTour()
        self.quan_ly_tai_khoan = QuanLyTaiKhoan()

        self.giao_dien_hien_tai = None

        # Hien thi man hinh dau tien
        self.chuyen_trang("auth")

    # Xoa giao dien hien tai
    def xoa_giao_dien(self):
        if self.giao_dien_hien_tai is not None:
            self.giao_dien_hien_tai.destroy()
            self.giao_dien_hien_tai = None

    # Chuyen doi giao dien
    def chuyen_trang(self, ten_trang, ma_tour=None):

        self.xoa_giao_dien()

        if ten_trang == "auth":
            self.hien_thi_dang_nhap()

        elif ten_trang == "admin":
            self.giao_dien_hien_tai = GiaoDienAdmin(
                self.root,
                self.quan_ly_tour,
                self.quan_ly_tai_khoan,
                self.chuyen_trang,
                self.dang_xuat
            )

            self.giao_dien_hien_tai.pack(
                fill="both",
                expand=True
            )

        elif ten_trang == "user":

            self.giao_dien_hien_tai = GiaoDienUser(
                self.root,
                self.quan_ly_tour,
                self.quan_ly_tai_khoan,
                self.chuyen_trang,
                self.dang_xuat
            )

            self.giao_dien_hien_tai.pack(
                fill="both",
                expand=True
            )

        else:
            self.hien_thi_tam(ten_trang)

    # Giao dien dang nhap gia lap
    def hien_thi_dang_nhap(self):

        frame = tk.Frame(self.root, bg="#FFFFFF")
        frame.pack(fill="both", expand=True)

        self.giao_dien_hien_tai = frame

        tk.Label(
            frame,
            text="TRAVEL TOUR",
            font=("Arial", 30, "bold"),
            bg="#FFFFFF",
            fg="#12465B"
        ).pack(pady=(100, 15))

        tk.Label(
            frame,
            text="HỆ THỐNG QUẢN LÝ TOUR VÀ LỊCH TRÌNH DU LỊCH",
            font=("Arial", 14),
            bg="#FFFFFF",
            fg="#334155"
        ).pack(pady=10)

        tk.Label(
            frame,
            text="Giao diện kiểm thử điều hướng",
            font=("Arial", 12),
            bg="#FFFFFF",
            fg="#64748B"
        ).pack(pady=20)

        tk.Button(
            frame,
            text="Đăng nhập thử Admin",
            font=("Arial", 12, "bold"),
            bg="#12465B",
            fg="white",
            width=25,
            height=2,
            command=lambda: self.chuyen_trang("admin")
        ).pack(pady=10)

        tk.Button(
            frame,
            text="Đăng nhập thử User",
            font=("Arial", 12, "bold"),
            bg="#29667B",
            fg="white",
            width=25,
            height=2,
            command=lambda: self.chuyen_trang("user")
        ).pack(pady=10)

        tk.Button(
            frame,
            text="Thoát",
            font=("Arial", 12),
            bg="#E2E8F0",
            width=25,
            height=2,
            command=self.root.destroy
        ).pack(pady=10)

    # Hien thi man hinh tam khi chua co giao dien
    def hien_thi_tam(self, tieu_de):

        frame = tk.Frame(self.root, bg="#F1F5F9")
        frame.pack(fill="both", expand=True)

        self.giao_dien_hien_tai = frame

        tk.Label(
            frame,
            text=tieu_de,
            font=("Arial", 24, "bold"),
            bg="#F1F5F9",
            fg="#12465B"
        ).pack(pady=(100, 20))

        tk.Label(
            frame,
            text="Giao diện đang được xây dựng",
            font=("Arial", 12),
            bg="#F1F5F9",
            fg="#334155"
        ).pack(pady=15)

        tk.Button(
            frame,
            text="Đăng xuất",
            font=("Arial", 12),
            bg="#12465B",
            fg="white",
            width=20,
            height=2,
            command=self.dang_xuat
        ).pack(pady=20)

    # Dang xuat va quay lai man hinh dang nhap
    def dang_xuat(self):

        ket_qua = messagebox.askyesno(
            "Đăng xuất",
            "Bạn có muốn đăng xuất không?"
        )

        if ket_qua:
            self.quan_ly_tai_khoan.dang_xuat()
            self.chuyen_trang("auth")


# Khoi dong chuong trinh
if __name__ == "__main__":

    root = tk.Tk()

    try:
        ung_dung = UngDung(root)
    except Exception as loi:
        messagebox.showerror("Lỗi khởi động", str(loi))
        root.destroy()
    else:
        root.mainloop()
