# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:03:55 2026

@author: baongan
"""

# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from PIL import Image, ImageTk, ImageOps, ImageEnhance

# Mau sac theo quy chuan nhom
MAU_NEN = "#F1F5F9"
MAU_CHU_DAO = "#12465B"
MAU_PHU = "#29667B"
MAU_CHU = "#334155"
MAU_TRANG = "#FFFFFF"
MAU_XOA = "#DC2626"
MAU_NHAP_LAI = "#E2E8F0"


class GiaoDienTaiKhoan(tk.Frame):

    def __init__(self, parent, quan_ly_tour,
                 quan_ly_tai_khoan, chuyen_trang):

        super().__init__(parent, bg=MAU_NEN)

        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan
        self.chuyen_trang = chuyen_trang

        self.tao_giao_dien()
        
    def tao_giao_dien(self):

        # Khung ben trai
        khung_trai = tk.Frame(
            self, bg=MAU_CHU_DAO, width=500
        )
        khung_trai.pack(side="left", fill="both")
        khung_trai.pack_propagate(False)

        # Tao Canvas hien thi anh va chu
        self.canvas_trai = tk.Canvas(
            khung_trai,
            bg=MAU_CHU_DAO,
            highlightthickness=0
        )
        self.canvas_trai.pack(fill="both", expand=True)

        # Xac dinh duong dan anh
        duong_dan_anh = (
            Path(__file__).resolve().parents[1]
            / "images" / "travel.jpg"
        )

        self.anh_goc = None

        try:
            with Image.open(duong_dan_anh) as anh:
                self.anh_goc = anh.convert("RGB")

        except (OSError, ValueError) as loi:
            print("Khong the tai anh:", loi)

        # Tu dong cap nhat kich thuoc anh
        self.canvas_trai.bind(
            "<Configure>", self.cap_nhat_anh_nen
        )

        # Khung ben phai
        self.khung_phai = tk.Frame(
            self, bg=MAU_NEN
        )

        self.khung_phai.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.hien_thi_dang_nhap()


    def cap_nhat_anh_nen(self, event):

        rong = event.width
        cao = event.height

        if rong < 2 or cao < 2:
            return

        self.canvas_trai.delete("all")

        # Xu ly anh nen
        if self.anh_goc is not None:

            anh = ImageOps.fit(
                self.anh_goc,
                (rong, cao),
                method=Image.Resampling.LANCZOS
            )

            # Lam toi anh de chu noi bat
            anh = ImageEnhance.Brightness(anh).enhance(0.55)

            self.anh_ben_trai = ImageTk.PhotoImage(
                anh, master=self
            )

            self.canvas_trai.create_image(
                0, 0,
                image=self.anh_ben_trai,
                anchor="nw"
            )

        # Tieu de chinh
        self.canvas_trai.create_text(
            rong / 2,
            cao * 0.38,
            text="TRAVEL TOUR",
            fill="white",
            font=("Arial", 24, "bold"),
            justify="center"
        )

        # Duong ke trang tri
        self.canvas_trai.create_line(
            rong / 2 - 50,
            cao * 0.45,
            rong / 2 + 50,
            cao * 0.45,
            fill="white",
            width=2
        )

        # Khau hieu du lich
        self.canvas_trai.create_text(
            rong / 2,
            cao * 0.52,
            text="Khám phá điểm đến\nTrải nghiệm hành trình",
            fill="white",
            font=("Arial", 16),
            justify="center"
        )

        # Thong tin nhom
        self.canvas_trai.create_text(
            rong / 2,
            cao * 0.90,
            text="NHÓM 06 - ĐỀ TÀI 19",
            fill="white",
            font=("Arial", 12),
            justify="center"
        )
    def hien_thi_dang_nhap(self):

        # Xoa noi dung cu trong khung phai
        for widget in self.khung_phai.winfo_children():
            widget.destroy()

        # Tao khung form dang nhap
        form = tk.Frame(self.khung_phai, bg=MAU_TRANG)
        form.place(relx=0.5, rely=0.5,
                   anchor="center", width=450)

        tk.Label(
            form, text="ĐĂNG NHẬP",
            font=("Arial", 24, "bold"),
            bg=MAU_TRANG, fg=MAU_CHU_DAO
        ).pack(pady=(30, 10))

        tk.Label(
            form, text="Chào mừng bạn trở lại!",
            font=("Arial", 12),
            bg=MAU_TRANG, fg=MAU_CHU
        ).pack(pady=(0, 20))

        # Ten dang nhap
        tk.Label(
            form, text="Tên đăng nhập",
            font=("Arial", 11),
            bg=MAU_TRANG, fg=MAU_CHU
        ).pack(anchor="w", padx=40)

        self.entry_ten_dang_nhap = tk.Entry(
            form, font=("Arial", 12)
        )
        self.entry_ten_dang_nhap.pack(
            fill="x", padx=40, pady=(5, 15), ipady=7
        )

        # Mat khau
        tk.Label(
            form, text="Mật khẩu",
            font=("Arial", 11),
            bg=MAU_TRANG, fg=MAU_CHU
        ).pack(anchor="w", padx=40)

        self.entry_mat_khau = tk.Entry(
            form, font=("Arial", 12), show="*"
        )
        self.entry_mat_khau.pack(
            fill="x", padx=40, pady=5, ipady=7
        )

        # Hien an mat khau
        self.hien_mat_khau = tk.BooleanVar(master=self,value=False)

        tk.Checkbutton(
            form, text="Hiện mật khẩu",
            variable=self.hien_mat_khau,
            onvalue=True,
            offvalue=False,
            command=self.doi_hien_mat_khau,
            font=("Arial", 11),
            bg=MAU_TRANG, fg=MAU_CHU
        ).pack(anchor="w", padx=35, pady=5)

        # Nut dang nhap
        tk.Button(
            form, text="Đăng nhập",
            font=("Arial", 12, "bold"),
            bg=MAU_CHU_DAO, fg=MAU_TRANG,
            relief="flat",
            command=self.xu_ly_dang_nhap
        ).pack(fill="x", padx=40, pady=10, ipady=6)

        # Nut nhap lai
        tk.Button(
            form, text="Nhập lại",
            font=("Arial", 11),
            bg=MAU_NHAP_LAI, fg=MAU_CHU,
            relief="flat",
            command=self.nhap_lai_dang_nhap
        ).pack(fill="x", padx=40, ipady=5)

        # Chuyen sang dang ky
        tk.Button(
            form, text="Chưa có tài khoản? Đăng ký",
            font=("Arial", 11, "underline"),
            bg=MAU_TRANG, fg=MAU_PHU,
            relief="flat", cursor="hand2",
            command=self.hien_thi_dang_ky
        ).pack(pady=10)
        
    def doi_hien_mat_khau(self):
        trang_thai = self.hien_mat_khau.get()

        self.entry_mat_khau.configure(
            show="" if trang_thai else "*"
        )

        
        
    def nhap_lai_dang_nhap(self):
        self.entry_ten_dang_nhap.delete(0, tk.END)
        self.entry_mat_khau.delete(0, tk.END)

        self.hien_mat_khau.set(False)
        self.entry_mat_khau.config(show="*")

        self.entry_ten_dang_nhap.focus_set()   
    
    def xu_ly_dang_nhap(self):

        ten_dang_nhap = self.entry_ten_dang_nhap.get().strip()
        mat_khau = self.entry_mat_khau.get()

    # Kiem tra thong tin bo trong
        if not ten_dang_nhap or not mat_khau.strip():
            messagebox.showwarning(
                "Cảnh báo",
                "Vui lòng nhập đầy đủ tên đăng nhập và mật khẩu."
            )
            return

        try:
            ket_qua = self.quan_ly_tai_khoan.dang_nhap(
                ten_dang_nhap,
                mat_khau
            )

            if ket_qua:
                messagebox.showinfo(
                    "Thông báo",
                    "Đăng nhập thành công!"
                )

            # Dieu huong theo quyen
                if self.quan_ly_tai_khoan.la_admin():
                    self.chuyen_trang("admin")
                else:
                    self.chuyen_trang("user")

            else:
                messagebox.showerror(
                    "Lỗi đăng nhập",
                    "Tên đăng nhập hoặc mật khẩu không chính xác."
                )

                self.entry_mat_khau.delete(0, tk.END)
                self.entry_mat_khau.focus_set()

        except Exception as loi:
            messagebox.showerror("Lỗi", str(loi))
            
    def hien_thi_dang_ky(self):

        # Xoa form dang nhap
        for widget in self.khung_phai.winfo_children():
            widget.destroy()

        # Tao form dang ky
        form = tk.Frame(self.khung_phai, bg=MAU_TRANG)
        form.place(
            relx=0.5, rely=0.5,
            anchor="center", width=450
        )

        tk.Label(
            form, text="ĐĂNG KÝ TÀI KHOẢN",
            font=("Arial", 22, "bold"),
            bg=MAU_TRANG, fg=MAU_CHU_DAO
        ).pack(pady=(15, 8))

        # Danh sach cac truong thong tin
        ten_truong = [
            "Họ và tên",
            "Số điện thoại",
            "Email",
            "Tên đăng nhập",
            "Mật khẩu",
            "Xác nhận mật khẩu"
        ]

        self.ds_entry_dang_ky = []

        for i in range(len(ten_truong)):

            tk.Label(
                form, text=ten_truong[i],
                font=("Arial", 11),
                bg=MAU_TRANG, fg=MAU_CHU
            ).pack(anchor="w", padx=40)

            entry = tk.Entry(
                form, font=("Arial", 12)
            )

            # An mat khau va xac nhan mat khau
            if i == 4 or i == 5:
                entry.config(show="*")

            entry.pack(
                fill="x", padx=40,
                pady=(2, 4), ipady=2
            )

            self.ds_entry_dang_ky.append(entry)

        # Hien an mat khau
        self.hien_mat_khau_dang_ky = tk.BooleanVar(value=False)

        tk.Checkbutton(
            form, text="Hiện mật khẩu",
            variable=self.hien_mat_khau_dang_ky,
            command=self.doi_hien_mat_khau_dang_ky,
            font=("Arial", 11),
            bg=MAU_TRANG, fg=MAU_CHU
        ).pack(anchor="w", padx=35)

        # Nut dang ky
        tk.Button(
            form, text="Đăng ký",
            font=("Arial", 12, "bold"),
            bg=MAU_CHU_DAO, fg=MAU_TRANG,
            relief="flat",
            command=self.xu_ly_dang_ky
        ).pack(fill="x", padx=40, pady=8, ipady=5)

        # Nut nhap lai
        tk.Button(
            form, text="Nhập lại",
            font=("Arial", 11),
            bg=MAU_NHAP_LAI, fg=MAU_CHU,
            relief="flat",
            command=self.nhap_lai_dang_ky
        ).pack(fill="x", padx=40, ipady=4)

        # Quay lai dang nhap
        tk.Button(
            form, text="Đã có tài khoản? Đăng nhập",
            font=("Arial", 11, "underline"),
            bg=MAU_TRANG, fg=MAU_PHU,
            relief="flat", cursor="hand2",
            command=self.hien_thi_dang_nhap
        ).pack(pady=8)
        
    def doi_hien_mat_khau_dang_ky(self):
        if self.hien_mat_khau_dang_ky.get():
            ky_tu = ""
        else:
            ky_tu = "*"

        self.ds_entry_dang_ky[4].config(show=ky_tu)
        self.ds_entry_dang_ky[5].config(show=ky_tu)
        
    def nhap_lai_dang_ky(self):
        for entry in self.ds_entry_dang_ky:
            entry.delete(0, tk.END)

        self.hien_mat_khau_dang_ky.set(False)

        self.ds_entry_dang_ky[4].config(show="*")
        self.ds_entry_dang_ky[5].config(show="*")

        self.ds_entry_dang_ky[0].focus_set()
        
    def xu_ly_dang_ky(self):

        # Lay thong tin tu form
        ho_ten = self.ds_entry_dang_ky[0].get().strip()
        sdt = self.ds_entry_dang_ky[1].get().strip()
        email = self.ds_entry_dang_ky[2].get().strip()
        ten_dang_nhap = self.ds_entry_dang_ky[3].get().strip()
        mat_khau = self.ds_entry_dang_ky[4].get()
        xac_nhan = self.ds_entry_dang_ky[5].get()

        # Kiem tra thong tin bo trong
        if not all([
            ho_ten, sdt, email, ten_dang_nhap,
            mat_khau.strip(), xac_nhan.strip()
        ]):
            messagebox.showwarning(
                "Cảnh báo",
                "Vui lòng nhập đầy đủ thông tin."
            )
            return

        # Kiem tra xac nhan mat khau
        if mat_khau != xac_nhan:
            messagebox.showwarning(
                "Cảnh báo",
                "Mật khẩu xác nhận không khớp."
            )
            return

        # Goi ham dang ky trong manager
        try:
            tai_khoan = self.quan_ly_tour.dang_ky_khach_hang(
                self.quan_ly_tai_khoan,
                ho_ten,
                sdt,
                email,
                ten_dang_nhap,
                mat_khau
            )

        except Exception as loi:
            messagebox.showerror(
                "Đăng ký thất bại",
                str(loi)
            )
            return

        messagebox.showinfo(
            "Thông báo",
            "Đăng ký tài khoản thành công!"
        )

        # Quay lai form dang nhap
        self.hien_thi_dang_nhap()

        self.entry_ten_dang_nhap.insert(
            0, tai_khoan.ten_dang_nhap
        )
if __name__ == "__main__":

    import sys
    import tempfile
    import json

    from pathlib import Path
    from unittest.mock import patch

    thu_muc_goc = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(thu_muc_goc))

    from controllers.tour_manager import QuanLyTour
    from models.user import QuanLyTaiKhoan
    import models.user as module_user

    with tempfile.TemporaryDirectory() as thu_muc_test:

        file_data = Path(thu_muc_test) / "data.json"
        file_users = Path(thu_muc_test) / "users.json"

        du_lieu_mau = {
            "tours": [],
            "customers": [],
            "services": [],
            "bookings": [],
            "destinations": []
        }

        file_data.write_text(
            json.dumps(du_lieu_mau),
            encoding="utf-8"
        )

        file_users.write_text("[]", encoding="utf-8")

        with patch.object(module_user, "USERS_FILE", str(file_users)):

            quan_ly_tour = QuanLyTour(str(file_data))
            quan_ly_tai_khoan = QuanLyTaiKhoan()
            quan_ly_tai_khoan.tao_admin_mau()
            
            root = tk.Tk()
            root.title("TRAVEL TOUR - Kiểm thử tài khoản")
            root.geometry("1200x700")
            root.configure(bg=MAU_NEN)

            def chuyen_trang_test(ten_trang, ma_tour=None):
                messagebox.showinfo(
                    "Kiểm thử điều hướng",
                    "Chuyển đến trang: " + ten_trang
                )

            giao_dien = GiaoDienTaiKhoan(
                root,
                quan_ly_tour,
                quan_ly_tai_khoan,
                chuyen_trang_test
            )

            giao_dien.pack(fill="both", expand=True)

            root.mainloop()