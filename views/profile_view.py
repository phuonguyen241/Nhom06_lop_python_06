# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:05:52 2026

@author: baongan
"""


import tkinter as tk
from tkinter import ttk, messagebox


# Mau sac theo quy chuan nhom
MAU_NEN = "#F1F5F9"
MAU_CHU_DAO = "#12465B"
MAU_PHU = "#29667B"
MAU_CHU = "#334155"
MAU_TRANG = "#FFFFFF"
MAU_XOA = "#DC2626"
MAU_NHAP_LAI = "#E2E8F0"


class GiaoDienCaNhan(tk.Frame):

    def __init__(self, parent, quan_ly_tour,
                 quan_ly_tai_khoan):

        super().__init__(parent, bg=MAU_NEN)

        # Su dung manager dung chung
        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan

        # Kiem tra trang thai dang nhap
        if not self.kiem_tra_dang_nhap():

            tk.Label(
                self,
                text="Vui lòng đăng nhập để xem thông tin cá nhân.",
                font=("Arial", 16, "bold"),
                bg=MAU_NEN,
                fg=MAU_XOA
            ).pack(pady=100)

            return
        # Luu tai khoan tai thoi diem mo giao dien
        self.tai_khoan_ban_dau = (
            self.quan_ly_tai_khoan.tai_khoan_hien_tai
        )

        # Tao giao dien
        self.tao_giao_dien()

    def kiem_tra_dang_nhap(self):

        if not self.quan_ly_tai_khoan.da_dang_nhap():

            messagebox.showwarning(
                "Cảnh báo",
                "Bạn chưa đăng nhập."
            )

            return False

        return True
    
    def tao_giao_dien(self):
        
        # Tao khung cuon cho giao dien
        khung_cuon = tk.Frame(
            self,
            bg=MAU_NEN
        )
        
        khung_cuon.pack(
            fill="both",
            expand=True
        )
        
        self.canvas = tk.Canvas(
            khung_cuon,
            bg=MAU_NEN,
            highlightthickness=0
        )
        
        thanh_cuon = ttk.Scrollbar(
            khung_cuon,
            orient="vertical",
            command=self.canvas.yview
        )
        
        thanh_cuon.pack(
            side="right",
            fill="y"
        )
        
        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )
        
        self.canvas.configure(
            yscrollcommand=thanh_cuon.set
        )
        
        # Khung chua toan bo noi dung ca nhan
        noi_dung = tk.Frame(
            self.canvas,
            bg=MAU_NEN
        )
        
        cua_so_noi_dung = self.canvas.create_window(
            (0, 0),
            window=noi_dung,
            anchor="nw"
        )
        
        # Cap nhat vung cuon
        noi_dung.bind(
            "<Configure>",
            lambda event: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )
        
        # Tu dong dieu chinh chieu rong
        self.canvas.bind(
            "<Configure>",
            lambda event: self.canvas.itemconfigure(
                cua_so_noi_dung,
                width=event.width
            )
        )
        
       
        
        self.canvas.bind(
            "<MouseWheel>",
            self.cuon_chuot
        )
        
        thanh_cuon.bind(
            "<MouseWheel>",
            self.cuon_chuot
        )
        
        # Lay tai khoan dang dang nhap
        tai_khoan = (
            self.quan_ly_tai_khoan.tai_khoan_hien_tai
        )
    
        # Tieu de giao dien
        tk.Label(
            noi_dung,
            text="THÔNG TIN CÁ NHÂN",
            font=("Arial", 24, "bold"),
            bg=MAU_NEN,
            fg=MAU_CHU_DAO
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )
    
        tk.Label(
            noi_dung,
            text="Quản lý thông tin tài khoản và bảo mật",
            font=("Arial", 11),
            bg=MAU_NEN,
            fg=MAU_CHU
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )
    
        # Khung thong tin tai khoan
        khung_tai_khoan = tk.LabelFrame(
            noi_dung,
            text="Thông tin tài khoản",
            font=("Arial", 13, "bold"),
            bg=MAU_TRANG,
            fg=MAU_CHU_DAO,
            padx=15,
            pady=15
        )
    
        khung_tai_khoan.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )
    
        khung_tai_khoan.columnconfigure(1, weight=1)
        khung_tai_khoan.columnconfigure(3, weight=1)
    
        # Danh sach thong tin tai khoan
        thong_tin = [
            ("Mã tài khoản:", tai_khoan.ma_tai_khoan),
            ("Tên đăng nhập:", tai_khoan.ten_dang_nhap),
            ("Họ và tên:", tai_khoan.ho_ten),
            ("Vai trò:", tai_khoan.vai_tro)
        ]
    
        # Hien thi thong tin tai khoan
        for i, (tieu_de, gia_tri) in enumerate(thong_tin):
    
            hang = i // 2
            cot = (i % 2) * 2
    
            tk.Label(
                khung_tai_khoan,
                text=tieu_de,
                font=("Arial", 11),
                bg=MAU_TRANG,
                fg=MAU_CHU
            ).grid(
                row=hang,
                column=cot,
                sticky="w",
                pady=10
            )
    
            tk.Label(
                khung_tai_khoan,
                text=str(gia_tri),
                font=("Arial", 11, "bold"),
                bg=MAU_NEN,
                fg=MAU_CHU_DAO,
                anchor="w",
                padx=10,
                pady=8
            ).grid(
                row=hang,
                column=cot + 1,
                sticky="ew",
                padx=(10, 20)
            )
        # Khung thong tin khach hang
        khung_khach_hang = tk.LabelFrame(
            noi_dung,
            text="Thông tin khách hàng",
            font=("Arial", 13, "bold"),
            bg=MAU_TRANG,
            fg=MAU_CHU_DAO,
            padx=15,
            pady=15
        )
    
        khung_khach_hang.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )
    
        khung_khach_hang.columnconfigure(1, weight=1)
        khung_khach_hang.columnconfigure(3, weight=1)
    
        # Lay khach hang lien ket voi tai khoan
        khach_hang = None
    
        if tai_khoan.ma_khach_hang:
            khach_hang = (
                self.quan_ly_tai_khoan
                .lay_khach_hang_hien_tai(
                    self.quan_ly_tour
                )
            )
    
        # Truong hop khong co khach hang lien ket
        if khach_hang is None:
    
            if tai_khoan.ma_khach_hang:
                thong_bao = (
                    "Không tìm thấy thông tin khách hàng liên kết."
                )
            else:
                thong_bao = (
                    "Tài khoản này chưa có khách hàng liên kết."
                )
    
            tk.Label(
                khung_khach_hang,
                text=thong_bao,
                font=("Arial", 11, "italic"),
                bg=MAU_TRANG,
                fg=MAU_CHU
            ).grid(
                row=0,
                column=0,
                columnspan=4,
                sticky="w",
                pady=10
            )
    
        else:
    
            # Danh sach thong tin khach hang
            thong_tin_kh = [
                ("Mã khách hàng:", khach_hang.ma_kh),
                ("Họ và tên:", khach_hang.ho_ten),
                ("Số điện thoại:", khach_hang.sdt),
                ("Email:", khach_hang.email)
            ]
    
            # Hien thi thong tin khach hang
            for i, (tieu_de, gia_tri) in enumerate(
                thong_tin_kh
            ):
    
                hang = i // 2
                cot = (i % 2) * 2
    
                tk.Label(
                    khung_khach_hang,
                    text=tieu_de,
                    font=("Arial", 11),
                    bg=MAU_TRANG,
                    fg=MAU_CHU
                ).grid(
                    row=hang,
                    column=cot,
                    sticky="w",
                    pady=10
                )
    
                tk.Label(
                    khung_khach_hang,
                    text=str(gia_tri),
                    font=("Arial", 11, "bold"),
                    bg=MAU_NEN,
                    fg=MAU_CHU_DAO,
                    anchor="w",
                    padx=10,
                    pady=8
                ).grid(
                    row=hang,
                    column=cot + 1,
                    sticky="ew",
                    padx=(10, 20)
                )
                        
        # Khung doi mat khau
        khung_mat_khau = tk.LabelFrame(
            noi_dung,
            text="Đổi mật khẩu",
            font=("Arial", 13, "bold"),
            bg=MAU_TRANG,
            fg=MAU_CHU_DAO,
            padx=15,
            pady=10
        )

        khung_mat_khau.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

        khung_mat_khau.columnconfigure(1, weight=1)

        # Khai bao cac bien mat khau
        self.mat_khau_cu = tk.StringVar(master=self)
        self.mat_khau_moi = tk.StringVar(master=self)
        self.xac_nhan_mat_khau = tk.StringVar(master=self)

        # Mat khau hien tai
        tk.Label(
            khung_mat_khau,
            text="Mật khẩu hiện tại:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(
            row=0,
            column=0,
            sticky="w",
            pady=6
        )

        self.entry_mat_khau_cu = ttk.Entry(
            khung_mat_khau,
            textvariable=self.mat_khau_cu,
            font=("Arial", 11),
            show="*"
        )

        self.entry_mat_khau_cu.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=15,
            ipady=4
        )

        # Mat khau moi
        tk.Label(
            khung_mat_khau,
            text="Mật khẩu mới:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=6
        )

        self.entry_mat_khau_moi = ttk.Entry(
            khung_mat_khau,
            textvariable=self.mat_khau_moi,
            font=("Arial", 11),
            show="*"
        )

        self.entry_mat_khau_moi.grid(
            row=1,
            column=1,
            sticky="ew",
            padx=15,
            ipady=4
        )

        # Xac nhan mat khau moi
        tk.Label(
            khung_mat_khau,
            text="Xác nhận mật khẩu mới:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(
            row=2,
            column=0,
            sticky="w",
            pady=6
        )

        self.entry_xac_nhan = ttk.Entry(
            khung_mat_khau,
            textvariable=self.xac_nhan_mat_khau,
            font=("Arial", 11),
            show="*"
        )

        self.entry_xac_nhan.grid(
            row=2,
            column=1,
            sticky="ew",
            padx=15,
            ipady=4
        )
        
        # Bien trang thai hien mat khau
        self.hien_mat_khau = tk.BooleanVar(
            master=self,
            value=False
        )
        
        # Checkbox hien mat khau
        tk.Checkbutton(
            khung_mat_khau,
            text="Hiện mật khẩu",
            variable=self.hien_mat_khau,
            command=self.an_hien_mat_khau,
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU,
            activebackground=MAU_TRANG,
            cursor="hand2"
        ).grid(
            row=3,
            column=1,
            sticky="w",
            padx=15,
            pady=5
        )
            
        # Khung chua cac nut chuc nang
        khung_nut = tk.Frame(
            khung_mat_khau,
            bg=MAU_TRANG
        )
    
        khung_nut.grid(
            row=4,
            column=0,
            columnspan=2,
            pady=(10, 5)
        )
    
        # Nut doi mat khau
        tk.Button(
            khung_nut,
            text="Đổi mật khẩu",
            font=("Arial", 11, "bold"),
            bg=MAU_CHU_DAO,
            fg=MAU_TRANG,
            width=18,
            relief="flat",
            cursor="hand2",
            command=self.doi_mat_khau
        ).pack(
            side="left",
            padx=6,
            ipady=5
        )
    
        # Nut nhap lai
        tk.Button(
            khung_nut,
            text="Nhập lại",
            font=("Arial", 11, "bold"),
            bg=MAU_NHAP_LAI,
            fg=MAU_CHU,
            width=13,
            relief="flat",
            cursor="hand2",
            command=self.nhap_lai
        ).pack(
            side="left",
            padx=6,
            ipady=5
        )
        # Gan su kien cuon chuot
        self.gan_cuon_chuot(noi_dung)
    
    def cuon_chuot(self, event):

        self.canvas.yview_scroll(
            -int(event.delta / 120),
            "units"
        )

        return "break"

    def gan_cuon_chuot(self, widget):

        widget.bind(
            "<MouseWheel>",
            self.cuon_chuot,
            add="+"
        )

        for widget_con in widget.winfo_children():
            self.gan_cuon_chuot(widget_con)         
    
    def an_hien_mat_khau(self):

        # Xac dinh trang thai hien thi
        ky_tu = "" if self.hien_mat_khau.get() else "*"

        # Ap dung cho ca ba o mat khau
        self.entry_mat_khau_cu.config(
            show=ky_tu
        )

        self.entry_mat_khau_moi.config(
            show=ky_tu
        )

        self.entry_xac_nhan.config(
            show=ky_tu
        )
        
    def nhap_lai(self):

        # Xoa noi dung mat khau
        self.mat_khau_cu.set("")
        self.mat_khau_moi.set("")
        self.xac_nhan_mat_khau.set("")

        # Khoi phuc che do an mat khau
        self.hien_mat_khau.set(False)

        self.an_hien_mat_khau()

        # Dua con tro ve o mat khau hien tai
        self.entry_mat_khau_cu.focus_set()
        
    def doi_mat_khau(self):

        # Kiem tra trang thai dang nhap
        if not self.kiem_tra_dang_nhap():
            self.nhap_lai()
            return

        # Kiem tra phien dang nhap co thay doi khong
        if (
            self.quan_ly_tai_khoan.tai_khoan_hien_tai
            is not self.tai_khoan_ban_dau
        ):
            self.nhap_lai()

            messagebox.showwarning(
                "Cảnh báo",
                "Phiên đăng nhập đã thay đổi. "
                "Vui lòng mở lại trang thông tin cá nhân."
            )

            return

        # Lay du lieu tu form
        mat_khau_cu = self.mat_khau_cu.get()
        mat_khau_moi = self.mat_khau_moi.get()
        xac_nhan = self.xac_nhan_mat_khau.get()

        # Kiem tra du lieu bo trong
        if not all([
            mat_khau_cu.strip(),
            mat_khau_moi.strip(),
            xac_nhan.strip()
        ]):

            messagebox.showwarning(
                "Cảnh báo",
                "Vui lòng nhập đầy đủ thông tin mật khẩu."
            )

            return

        # Kiem tra xac nhan mat khau
        if mat_khau_moi != xac_nhan:

            messagebox.showwarning(
                "Cảnh báo",
                "Xác nhận mật khẩu mới không khớp."
            )

            return

        # Kiem tra mat khau moi trung mat khau cu
        if mat_khau_moi == mat_khau_cu:

            messagebox.showwarning(
                "Cảnh báo",
                "Mật khẩu mới phải khác mật khẩu hiện tại."
            )

            return

        try:

            # Doi mat khau thong qua manager
            self.quan_ly_tai_khoan.doi_mat_khau(
                mat_khau_cu,
                mat_khau_moi
            )

            # Xoa du lieu mat khau tren form
            self.nhap_lai()

            messagebox.showinfo(
                "Thông báo",
                "Đổi mật khẩu thành công!"
            )

        except ValueError as loi:

            messagebox.showwarning(
                "Đổi mật khẩu thất bại",
                str(loi)
            )

        except Exception:

            messagebox.showerror(
                "Lỗi",
                "Không thể đổi mật khẩu. "
                "Vui lòng thử lại."
            )
 
# Kiem thu giao dien doc lap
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
    from models.customer import KhachHang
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

        file_users.write_text(
            "[]",
            encoding="utf-8"
        )

        with patch.object(
            module_user,
            "USERS_FILE",
            str(file_users)
        ):

            quan_ly_tour = QuanLyTour(str(file_data))
            quan_ly_tai_khoan = QuanLyTaiKhoan()

            # Tao Admin mau
            quan_ly_tai_khoan.tao_admin_mau()

            # Tao khach hang mau
            khach_hang_mau = KhachHang(
                "KH001",
                "Nguyễn Văn An",
                "0901234567",
                "an@example.com"
            )

            if not quan_ly_tour.them_khach_hang(
                khach_hang_mau
            ):
                raise RuntimeError(
                    "Khong the tao khach hang mau"
                )

            # Tao tai khoan User mau
            quan_ly_tai_khoan.dang_ky(
                "TK001",
                "user_test",
                "Test123456",
                "Nguyễn Văn An",
                "KH001"
            )

            # Dang nhap tai khoan mau
            if not quan_ly_tai_khoan.dang_nhap(
                "user_test",
                "Test123456"
            ):
                raise RuntimeError(
                    "Dang nhap that bai"
                )

            # Chay giao dien doc lap
            root = tk.Tk()
            root.title("TRAVEL TOUR - Thông tin cá nhân")
            root.geometry("970x700")
            root.configure(bg=MAU_NEN)

            giao_dien = GiaoDienCaNhan(
                root,
                quan_ly_tour,
                quan_ly_tai_khoan
            )

            giao_dien.pack(
                fill="both",
                expand=True
            )

            root.mainloop()